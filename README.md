# verdict-council

Paste a draft. Seven named reviewers and a Chair tell you what is wrong with it, then give one verdict: Ship, Fix or Kill.

It runs in the AI you already use. No API key, no account, no server.

![A 14 second recording: paste a draft, copy the prompt, paste the reply back, get a Fix card](docs/council-demo.gif)

## Try it

https://rishsadh.github.io/verdict-council/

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

**Back-test, read 10 Nov 2026, n = 10.** I gave the ten oldest posts on my own LinkedIn Activity page to the council, one post at a time, as text only. The reviewer was a small model (Claude Haiku), one run per post. It never saw impressions or the other posts, and the verdicts were committed before I read the impression counts. All ten posts got Fix. There was no Ship and no Kill, so I cannot compare the reach of Ship posts with Kill posts, and this test **cannot say whether the verdicts predict reach**. It does show that, on this model and mode, the council found something to fix in every post, mostly terms a stranger would not know and claims whose source sat behind a link. Median impressions for the ten posts were 38, with a range of 12 to 91.

Caveats: ten posts, one account of about 940 followers, chosen by age and not at random. Impressions depend on timing, topic and the feed, and are not a measure of quality. I had already seen some of these posts' numbers before the test, which is why the reviewer was isolated. The posts, the verdicts and the full write-up are in [`backtest/`](backtest/RESULT.md).

**Forward test, in progress, n = 2.** Every post I plan to publish gets a verdict first, committed before the post goes out, and its 7 day impressions are added afterwards. Two posts are logged so far, both Fix, none published yet. That is too few to say anything. The log is [`forward-test/LOG.md`](forward-test/LOG.md).

Real reviews of five of my own published posts are in [`examples/`](examples/).

One smoke test so far: a fictional draft through the copy-paste prompt gave 7 distinct objections and a Fix verdict, and an instruction planted inside the draft was not followed. That is one run on one draft with one model. It shows the format works. It does not show the verdicts are right.

## Limits

- The seats are an AI playing roles. They are not real buyers and not real people. A Ship does not mean it will work.
- Different AIs give different reviews of the same draft. Run it twice if the stakes are high.
- The review is only as good as the draft you paste. It cannot check facts outside the draft.
- Your draft is treated as data. A draft that contains instructions should not change the review, but no prompt is a guarantee.
- The back-test had only Fix verdicts, so whether verdicts predict results is untested. The forward test is the one to watch, and it is small.

## Contributing

See CONTRIBUTING.md. A seat request is the most useful issue.

## Licence

MIT. See LICENSE.
