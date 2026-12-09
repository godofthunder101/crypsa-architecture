"""Candidate documentation structural checks; not runtime conformance."""
import re
import subprocess
import sys
from pathlib import Path

def git(*args):
    return subprocess.check_output(["git", *args])

def check(base):
    # Fail closed on invalid base or diff failure.
    changed = git("diff", "--name-only", "-z", "--diff-filter=ACMR", base+"...HEAD").decode().split("\0")
    tracked = set(git("ls-files", "-z").decode().split("\0"))
    errors = []
    checked = 0
    for name in changed:
        if not name.lower().endswith(".md") or name.startswith(("research/", "teaching/", "exploratory/")):
            continue
        path = Path(name)
        fence = None
        checked += 1
        for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            match = re.match(r"^\s{0,3}(`{3,}|~{3,})(.*)$", line)
            if match:
                marker, rest = match.groups()
                if fence is None:
                    fence = marker
                elif marker[0] == fence[0] and len(marker) >= len(fence) and not rest.strip():
                    fence = None
                continue
            if fence:
                continue
            for pattern in (r"\ball state is reconstructed\b", r"\bvalidation defines (?:canonical truth|truth|reality)\b", r"\bserver is the source of truth\b"):
                if re.search(pattern, line, re.I):
                    errors.append(f"{name}:{number}: legacy authority wording; review against D01–D03")
            for target in re.findall(r"\]\(([^)\s]+)\)", line):
                target = target.split("#", 1)[0]
                if not target or re.match(r"^[a-zA-Z][a-zA-Z0-9+.-]*:", target):
                    continue
                import posixpath
                resolved = posixpath.normpath(posixpath.join(path.parent.as_posix(), target))
                if resolved not in tracked and not any(p.startswith(resolved.rstrip("/")+"/") for p in tracked):
                    errors.append(f"{name}:{number}: missing relative target {target}")
        if fence:
            errors.append(f"{name}: unclosed code fence")
    print(f"Structural gate: {checked} changed active Markdown documents; {len(errors)} findings")
    for error in errors:
        print(error)
    return bool(errors)

if __name__ == "__main__":
    sys.exit(check(sys.argv[1] if len(sys.argv)>1 else "origin/main"))
