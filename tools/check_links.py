#!/usr/bin/env python3
"""Landing-path link integrity: every local markdown link in the
stranger-facing docs resolves, and every GitHub issue-template link
names a template file that exists. Offline and deterministic; external
URLs are listed, not fetched. Run before any recruiting pulse — a
broken build-report link silently zeroes the metric it feeds.

Usage: python3 tools/check_links.py [file.md ...]
Defaults: README.md, examples/README.md, CONTRIBUTING.md
"""
import pathlib, re, sys, urllib.parse

ROOT = pathlib.Path(__file__).resolve().parent.parent
DEFAULTS = ["README.md", "examples/README.md", "CONTRIBUTING.md"]
LINK = re.compile(r"\[[^\]]*\]\(([^)]+)\)")
TEMPLATE = re.compile(r"[?&]template=([^&\s)]+)")


def check(path):
    text = path.read_text()
    broken, external = [], []
    for link in LINK.findall(text):
        link = link.strip().strip("<>")
        if link.startswith(("http://", "https://", "mailto:")):
            external.append(link)
            for name in TEMPLATE.findall(link):
                if not (ROOT / ".github" / "ISSUE_TEMPLATE" / name).is_file():
                    broken.append(f"{link} (no such issue template: {name})")
        elif link.startswith("#"):
            continue
        else:
            target = urllib.parse.unquote(link.split("#")[0].split("?")[0])
            if target and not (path.parent / target).exists():
                broken.append(link)
    return broken, external


def main(argv):
    files = [pathlib.Path(a) for a in argv] or [ROOT / d for d in DEFAULTS]
    bad = 0
    for f in files:
        broken, external = check(f)
        label = f.relative_to(ROOT) if f.is_relative_to(ROOT) else f
        for link in broken:
            print(f"FAIL {label}: broken link {link}")
            bad += 1
        if not broken:
            print(f"OK {label}: local links resolve, "
                  f"{len(external)} external link(s) listed not fetched")
    if bad:
        print(f"FAIL link check: {bad} broken")
        return 1
    print("PASS link check")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
