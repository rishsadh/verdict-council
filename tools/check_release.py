#!/usr/bin/env python3
"""Stop a release while anything unconfirmed or unfinished is still in the public files.

Fails when README.md, docs/ or examples/ contain a [[CONFIRM: ...]] marker, a TODO, an em dash or an en dash.
Usage: python tools/check_release.py
Exit codes: 0 clean, 1 problems found.
Standard library only.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TARGETS = [ROOT / "README.md", ROOT / "docs", ROOT / "examples", ROOT / "CONTRIBUTING.md"]
BAD = [("[[CONFIRM", "unconfirmed marker"), ("TODO", "TODO"), ("—", "em dash"), ("–", "en dash")]
SUFFIXES = {".md", ".html", ".js", ".txt"}


def files():
    for t in TARGETS:
        if t.is_file():
            yield t
        elif t.is_dir():
            for p in sorted(t.rglob("*")):
                if p.is_file() and p.suffix in SUFFIXES and p.name != "index.template.html":
                    yield p


def main():
    problems = 0
    for p in files():
        text = p.read_text(encoding="utf-8")
        for needle, label in BAD:
            if needle in text:
                line = next(i for i, ln in enumerate(text.splitlines(), 1) if needle in ln)
                print(f"{p.relative_to(ROOT)}:{line}: {label}")
                problems += 1
    print(f"{problems} problems")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
