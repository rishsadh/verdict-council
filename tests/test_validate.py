import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))
import validate  # noqa: E402

GOOD_SEAT = """# The Tester

## Lens

Someone who tests things.

## Looks for

- a
- b
- c

## Ignores

- x
- y

## Output

Objection (one sentence). Evidence from the draft (a short quote). Fix (one sentence). Severity (1 to 3).

## Never

No real people and no real companies named as examples.
"""

GOOD_MODE = """# Test mode

## Seat weights

- tester: 2

## Extra questions

- one?
- two?

## Verdict bar

Ship means fine.
"""


class SeatTests(unittest.TestCase):
    def check(self, text):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "s.md"
            p.write_text(text, encoding="utf-8")
            return validate.check_seat(p)

    def test_good_seat_passes(self):
        self.assertEqual(self.check(GOOD_SEAT), [])

    def test_missing_never_fails(self):
        bad = GOOD_SEAT.split("## Never")[0]
        self.assertTrue(any("Never" in m for m in self.check(bad)))

    def test_two_sentence_lens_fails(self):
        bad = GOOD_SEAT.replace("Someone who tests things.", "One. Two.")
        self.assertTrue(any("one sentence" in m for m in self.check(bad)))

    def test_too_few_looks_for_fails(self):
        bad = GOOD_SEAT.replace("- c\n", "")
        self.assertTrue(any("3 to 5" in m for m in self.check(bad)))

    def test_output_must_name_fields(self):
        bad = GOOD_SEAT.replace("Severity (1 to 3).", "")
        self.assertTrue(any("Severity" in m for m in self.check(bad)))


class ModeTests(unittest.TestCase):
    def check(self, text, slugs):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "m.md"
            p.write_text(text, encoding="utf-8")
            return validate.check_mode(p, slugs)

    def test_good_mode_passes(self):
        self.assertEqual(self.check(GOOD_MODE, {"tester"}), [])

    def test_unknown_seat_fails(self):
        self.assertTrue(any("unknown seat" in m for m in self.check(GOOD_MODE, {"other"})))

    def test_missing_weight_fails(self):
        self.assertTrue(any("no weight" in m for m in self.check(GOOD_MODE, {"tester", "extra"})))

    def test_weight_out_of_range_fails(self):
        bad = GOOD_MODE.replace("tester: 2", "tester: 5")
        self.assertTrue(any("bad weight" in m for m in self.check(bad, {"tester"})))


if __name__ == "__main__":
    unittest.main()
