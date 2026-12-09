"""Read-only inventory of simple Markdown links at a pinned Git revision."""
import argparse
import json
import posixpath
import re
import subprocess
from urllib.parse import unquote, urlsplit

def git(*args):
    return subprocess.check_output(["git", *args])

def audit(revision):
    sha = git("rev-parse", "--verify", revision + "^{commit}").decode().strip()
    paths = set(git("ls-tree", "-r", "--name-only", "-z", sha).decode().split("\0")) - {""}
    dirs = {""}
    for path in paths:
        parts = path.split("/")
        dirs.update("/".join(parts[:i]) for i in range(1, len(parts)))
    docs = sorted(p for p in paths if p.lower().endswith(".md"))
    findings = []
    checked = external = fragments = 0
    for path in docs:
        body = git("show", sha + ":" + path).decode("utf-8")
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
            for match in re.finditer(r"\]\((?:<([^>]+)>|([^()\s]+))(?=\s|\))", line):
                target = match[1] or match[2]
                parsed = urlsplit(target)
                if parsed.scheme or parsed.netloc:
                    external += 1
                    continue
                if parsed.fragment:
                    fragments += 1
                raw = unquote(parsed.path)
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
                fragments_unchecked=fragments, findings=findings)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("revision", nargs="?", default="HEAD")
    parser.add_argument("--strict", action="store_true")
    args = parser.parse_args()
    result = audit(args.revision)
    print(json.dumps(result, indent=2, ensure_ascii=False))
    raise SystemExit(int(args.strict and any(f["category"] == "active" for f in result["findings"])))
