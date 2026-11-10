# verdict-council v0.1.0

Paste a draft. Seven named reviewers and a Chair tell you what is wrong with it, then give one verdict: Ship, Fix or Kill. Free, MIT, no API key, no account, no server.

## What is in this release

- Seven seats: Buyer, Operator, Editor, Numbers Person, Competitor, Outsider, Risk Officer. Each seat is one file in `seats/`.
- Six modes that re-weight the seats: Post, Pricing and offer, Landing page, Design, Decision, Proposal. Each is one file in `modes/`.
- A single copy-paste prompt, `prompt/council.md`, that works in any chat AI.
- A Claude skill, `SKILL.md`, for Claude Code.
- A browser page in `docs/` that builds the prompt and turns the reply into a shareable verdict card. It makes no network calls and has no analytics.
- Build and check scripts in `tools/`: `validate.py`, `build_prompt.py`, `build_site.py`, `check_release.py`. Standard library only.
- Six real or fictional examples in `examples/`: two fictional, four reviews of the author's own published posts.
- A back-test in `backtest/` and a forward test log in `forward-test/`.

## What the tests show

- Back-test, n = 10, one account: all ten posts got Fix. There was no Ship or Kill, so it cannot say whether verdicts predict reach. See `backtest/RESULT.md`.
- Forward test: in progress, n = 2. Not a result.
- Unit tests: JavaScript tests for the verdict card and Python tests for the validator. Run them before you change a seat.

## Limits

- The seats are an AI playing roles. They are not real buyers and not real people. A Ship does not mean it will work.
- Different AIs review the same draft differently. Run it twice if the stakes are high.
- It cannot check facts outside the draft you paste.
- Your draft is treated as data, but no prompt is a guarantee against a draft that contains instructions.
- The reviews in `examples/` came from one small model (Claude Haiku), one run each.

## Install

- In the browser: open the page, pick a mode, paste your draft, press Copy prompt, paste it into any AI chat, then paste the reply back to get a card.
- In Claude Code: copy this folder into your skills folder and ask it to run the council on your draft.
- In any chat AI: paste `prompt/council.md`, set MODE, paste the draft.

## Add your own seat

Add `seats/<name>.md`, add a weight for it to every mode, then run `python tools/validate.py`, `python tools/build_prompt.py` and `python tools/build_site.py`.

Licence: MIT.
