#!/usr/bin/env python3
"""Build docs/index.html from docs/index.template.html and the seat and mode files.

The seat and mode files are the source of truth. Run after editing them.
Usage: python tools/build_site.py
Standard library only.
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MARKER = "/*__DATA__*/null"


def sections(text):
    found, current = {}, None
    for line in text.splitlines():
        m = re.match(r"^##\s+(.+?)\s*$", line)
        if m:
            current = m.group(1)
            found[current] = []
        elif current is not None:
            found[current].append(line)
    return {k: "\n".join(v).strip() for k, v in found.items()}


def bullets(body):
    return [ln[2:].strip() for ln in body.splitlines() if ln.startswith("- ")]


def load():
    seats = []
    for p in sorted((ROOT / "seats").glob("*.md")):
        t = p.read_text(encoding="utf-8")
        s = sections(t)
        seats.append({
            "slug": p.stem,
            "name": t.splitlines()[0].lstrip("# ").strip(),
            "lens": s["Lens"],
            "looks": bullets(s["Looks for"]),
            "ignores": bullets(s["Ignores"]),
        })
    modes = []
    for p in sorted((ROOT / "modes").glob("*.md")):
        t = p.read_text(encoding="utf-8")
        s = sections(t)
        weights = {}
        for b in bullets(s["Seat weights"]):
            k, v = b.split(":")
            weights[k.strip()] = int(v)
        modes.append({
            "slug": p.stem,
            "name": t.splitlines()[0].lstrip("# ").strip(),
            "weights": weights,
            "questions": bullets(s["Extra questions"]),
            "bar": s["Verdict bar"],
        })
    return {"seats": seats, "modes": modes}


def main():
    template = (ROOT / "docs" / "index.template.html").read_text(encoding="utf-8")
    if MARKER not in template:
        print("marker not found in template")
        return 1
    data = json.dumps(load(), ensure_ascii=False).replace("</", "<\\/")
    (ROOT / "docs" / "index.html").write_text(template.replace(MARKER, data), encoding="utf-8")
    print("wrote docs/index.html")
    return 0


if __name__ == "__main__":
    sys.exit(main())
