# verdict-council

Paste a draft. Seven named reviewers and a Chair tell you what is wrong with it, then give one verdict: Ship, Fix or Kill.

It runs in the AI you already use. No API key, no account, no server.

[[CONFIRM: 20 second recording goes here]]

## Try it

[[CONFIRM: GitHub Pages link goes here once the repo is public]]

Pick a mode, paste your draft, press Copy prompt, paste it into any AI chat, then paste the reply back to get a shareable card. The page makes no network calls.

## Use it in Claude Code

Copy this folder into your skills folder, then ask: "Run the council on this draft" and paste your draft. The skill reads `SKILL.md`, the seat files and the mode file.

## Use it in any chat AI

Open `prompt/council.md`, paste it into the chat, set MODE and paste your draft where it says DRAFT.

## The seven seats

| Seat | Lens |
|---|---|
| The Buyer | A skeptical person who might pay, and who is one click from leaving |
| The Operator | Someone who runs a small business and has to make this work by Friday |
| The Editor | Someone who would cut this in half and make every sentence earn its place |
| The Numbers Person | Someone who checks every figure and every claim against what the draft proves |
| The Competitor | A rival who has read this and is deciding how to beat it |
| The Outsider | A smart person who does not know the field and has 20 seconds |
| The Risk Officer | Someone paid to find what could embarrass or harm: legal, reputation, third parties |

The Chair then writes four things: the verdict, the top three objections ranked, one change, and where the seats disagree. Disagreements are shown, not averaged.

Modes re-weight the seats: Post, Pricing and offer, Landing page, Design, Decision, Proposal.

## Add your own seat

Add `seats/<name>.md` with the sections Lens, Looks for, Ignores, Output and Never, then run:

```
python tools/validate.py
python tools/build_prompt.py
python tools/build_site.py
```

`validate.py` tells you what is missing. Add a weight for your seat to every file in `modes/`.

## Does it work?

[[CONFIRM: test result goes here. A blind back-test on 20 past posts and a forward test are being run. Not run yet.]]

One smoke test so far: a fictional draft through the copy-paste prompt gave 7 distinct objections and a Fix verdict, and an instruction planted inside the draft was not followed. That is one run on one draft with one model. It shows the format works. It does not show the verdicts are right.

## Limits

- The seats are an AI playing roles. They are not real buyers and not real people. A Ship does not mean it will work.
- Different AIs give different reviews of the same draft. Run it twice if the stakes are high.
- The review is only as good as the draft you paste. It cannot check facts outside the draft.
- Your draft is treated as data. A draft that contains instructions should not change the review, but no prompt is a guarantee.
- The test of whether verdicts predict results is small and has not been published yet.

## Contributing

See CONTRIBUTING.md. A seat request is the most useful issue.

## Licence

MIT. See LICENSE.
