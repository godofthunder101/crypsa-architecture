"""Read-only inventory of simple Markdown links at a pinned Git revision."""
import argparse
import json
import posixpath
import re
import subprocess
import unicodedata
from urllib.parse import unquote, urlsplit

def git(*args):
    return subprocess.check_output(["git", *args])

def visible_lines(body):
    fence = None
    for number, line in enumerate(body.splitlines(), 1):
        marker = re.match(r"^ {0,3}(\x60{3,}|~{3,})(.*)$", line)
        if fence:
            if marker and marker[1][0] == fence[0] and len(marker[1]) >= len(fence) and not marker[2].strip():
                fence = None
            continue
        if marker:
            fence = marker[1]
            continue
        yield number, line

def anchors(body):
    result = set()
    used = set()
    previous = ""
    for _, line in visible_lines(body):
        result.update(re.findall(r'<a\s+(?:name|id)=["\x27]([^"\x27]+)["\x27]', line, re.I))
        heading = re.match(r"^ {0,3}#{1,6}\s+(.+?)\s*#*\s*$", line)
        title = heading[1] if heading else previous if re.match(r"^ {0,3}(?:=+|-+)\s*$", line) else ""
        if title:
            title = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", title).lower()
            slug = "".join(ch for ch in title if ch in "-_ " or unicodedata.category(ch)[0] in "LMN").replace(" ", "-")
            candidate = slug
            i = 1
            while candidate in used:
                candidate = slug + "-" + str(i)
                i += 1
            used.add(candidate)
            result.add(candidate)
        previous = line.strip()
    return result

def audit(revision):
    sha = git("rev-parse", "--verify", revision + "^{commit}").decode().strip()
    paths = set(git("ls-tree", "-r", "--name-only", "-z", sha).decode().split("\0")) - {""}
    dirs = {""}
    for path in paths:
        parts = path.split("/")
        dirs.update("/".join(parts[:i]) for i in range(1, len(parts)))
    docs = sorted(p for p in paths if p.lower().endswith(".md"))
    bodies = {p: git("show", sha + ":" + p).decode("utf-8") for p in docs}
    anchor_index = {p: anchors(body) for p, body in bodies.items()}
    findings = []
    advisory = []
    anchor_checked = definitions = 0
    checked = external = fragments = 0
    for path in docs:
        for number, line in visible_lines(bodies[path]):
            targets = [m[1] or m[2] for m in re.finditer(r"\]\((?:<([^>]+)>|([^()\s]+))(?=\s|\))", line)]
            definition = re.match(r"^ {0,3}\[[^\]]+\]:\s*(?:<([^>]+)>|(\S+))", line)
            if definition:
                definitions += 1
                targets.append(definition[1] or definition[2])
            for name in re.findall(r"\x60([A-Za-z0-9_./-]+\.md)\x60", line):
                relative = posixpath.normpath(posixpath.join(posixpath.dirname(path), name))
                explicit = name.startswith(("./", "../", "/"))
                if name.startswith("/"):
                    relative = posixpath.normpath(name.lstrip("/"))
                exists = relative in paths or (not explicit and name in paths)
                if not exists and not explicit and "/" not in name:
                    exists = any(p.endswith("/" + name) for p in paths)
                if not exists:
                    advisory.append(dict(file=path, line=number, target=name, reason="informal_filename_unresolved"))
            for target in targets:
                parsed = urlsplit(target)
                if parsed.scheme or parsed.netloc:
                    external += 1
                    continue
                raw = unquote(parsed.path)
                if parsed.fragment:
                    anchor_target = posixpath.normpath(raw.lstrip('/') if raw.startswith('/') else posixpath.join(posixpath.dirname(path), raw)) if raw else path
                    if anchor_target in anchor_index:
                        anchor_checked += 1
                        if unquote(parsed.fragment) not in anchor_index[anchor_target]:
                            advisory.append(dict(file=path, line=number, target=target, reason='approximate_anchor_unresolved'))
                    else:
                        fragments += 1
                if not raw:
                    continue
                checked += 1
                resolved = posixpath.normpath(raw.lstrip("/") if raw.startswith("/") else posixpath.join(posixpath.dirname(path), raw))
                if resolved == ".":
                    resolved = ""
                if resolved not in paths and resolved not in dirs:
                    findings.append(dict(file=path, line=number, target=target, resolved=resolved,
                        category="historical" if path.startswith(("research/", "teaching/", "exploratory/")) else "active"))
    return dict(revision=sha, documents=len(docs), checked=checked, external_unchecked=external,
                fragments_unchecked=fragments, anchor_checked=anchor_checked, reference_definitions=definitions, advisory=advisory, findings=findings)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("revision", nargs="?", default="HEAD")
    parser.add_argument("--strict", action="store_true")
    args = parser.parse_args()
    result = audit(args.revision)
    print(json.dumps(result, indent=2, ensure_ascii=False))
    raise SystemExit(int(args.strict and any(f["category"] == "active" for f in result["findings"])))
