# Contributing

The most useful contribution is a new seat or a new mode.

## Add a seat

1. Copy any file in `seats/` and change it. Keep the five sections: Lens, Looks for, Ignores, Output and Never.
2. The Lens is one sentence. Looks for has 3 to 5 bullets. Ignores has 2 to 3 bullets.
3. Never must say no real people.
4. Add a weight (1 to 3) for the new seat to every file in `modes/`.
5. Run `python tools/validate.py`, `python tools/build_prompt.py` and `python tools/build_site.py`.
6. Run the tests: `python -m unittest discover -s tests` and `node --test tests/card.test.js`.

## Rules

- No real people and no real companies in seats or examples.
- No em dashes. Short sentences.
- No dependencies. Python standard library and plain browser JavaScript only.

## Reporting a bug

Say which mode and which AI you used, and paste the reply if it did not parse into a card.
