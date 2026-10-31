#!/usr/bin/env python3
"""Check that every seat and mode file has its required sections.

Usage: python tools/validate.py [root]
Exit codes: 0 all files valid, 1 at least one problem, 2 bad usage.
Standard library only.
"""
import re
import sys
from pathlib import Path

SEAT_SECTIONS = ["Lens", "Looks for", "Ignores", "Output", "Never"]
MODE_SECTIONS = ["Seat weights", "Extra questions", "Verdict bar"]
OUTPUT_FIELDS = ["Objection", "Evidence from the draft", "Fix", "Severity"]
NEVER_PHRASE = "no real people"


def sections(text):
    found = {}
    current = None
    for line in text.splitlines():
        m = re.match(r"^##\s+(.+?)\s*$", line)
        if m:
            current = m.group(1)
            found[current] = []
        elif current is not None:
            found[current].append(line)
    return {k: "\n".join(v).strip() for k, v in found.items()}


def bullets(body):
    return [ln for ln in body.splitlines() if ln.strip().startswith("- ")]


def check_seat(path):
    problems = []
    text = path.read_text(encoding="utf-8")
    if not text.lstrip().startswith("# "):
        problems.append("missing title line")
    secs = sections(text)
    for name in SEAT_SECTIONS:
        if name not in secs or not secs[name]:
            problems.append(f"missing or empty section: {name}")
    if "Lens" in secs and secs["Lens"].count(".") > 1:
        problems.append("Lens must be one sentence")
    if "Looks for" in secs and not 3 <= len(bullets(secs["Looks for"])) <= 5:
        problems.append("Looks for needs 3 to 5 bullets")
    if "Ignores" in secs and not 2 <= len(bullets(secs["Ignores"])) <= 3:
        problems.append("Ignores needs 2 to 3 bullets")
    if "Output" in secs:
        for field in OUTPUT_FIELDS:
            if field not in secs["Output"]:
                problems.append(f"Output must name: {field}")
    if "Never" in secs and NEVER_PHRASE not in secs["Never"].lower():
        problems.append("Never must include: no real people")
    return problems


def check_mode(path, seat_slugs):
    problems = []
    text = path.read_text(encoding="utf-8")
    if not text.lstrip().startswith("# "):
        problems.append("missing title line")
    secs = sections(text)
    for name in MODE_SECTIONS:
        if name not in secs or not secs[name]:
            problems.append(f"missing or empty section: {name}")
    if "Seat weights" in secs:
        seen = set()
        for ln in bullets(secs["Seat weights"]):
            m = re.match(r"^- (\w+): ([123])\s*$", ln.strip())
            if not m:
                problems.append(f"bad weight line: {ln.strip()}")
                continue
            if m.group(1) not in seat_slugs:
                problems.append(f"unknown seat: {m.group(1)}")
            seen.add(m.group(1))
        missing = seat_slugs - seen
        if missing:
            problems.append("no weight for: " + ", ".join(sorted(missing)))
    if "Extra questions" in secs and not 2 <= len(bullets(secs["Extra questions"])) <= 4:
        problems.append("Extra questions needs 2 to 4 bullets")
    return problems


def main(argv):
    if len(argv) > 2:
        print(__doc__)
        return 2
    root = Path(argv[1]) if len(argv) == 2 else Path(__file__).resolve().parent.parent
    seat_files = sorted((root / "seats").glob("*.md"))
    mode_files = sorted((root / "modes").glob("*.md"))
    if not seat_files or not mode_files:
        print("no seats or modes found under", root)
        return 1
    slugs = {p.stem for p in seat_files}
    bad = 0
    for p in seat_files:
        for msg in check_seat(p):
            print(f"seats/{p.name}: {msg}")
            bad += 1
    for p in mode_files:
        for msg in check_mode(p, slugs):
            print(f"modes/{p.name}: {msg}")
            bad += 1
    print(f"{len(seat_files)} seats, {len(mode_files)} modes, {bad} problems")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
