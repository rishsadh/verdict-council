# Example 4: a release post (real, 17 Oct 2026)

Mode: Post. All seven seats. This is one of the author's own published LinkedIn posts, reviewed by a small model (Claude Haiku) from `prompt/council.md` on 10 Nov 2026. The reviewer was given the post text only, never its reach. The reply is shown as the model wrote it.

## Draft

```
On 28 September 2026 AMD announced an agreement to acquire World Labs, the company behind Marble. On 29 September I re-read World Labs' Terms of Service: still dated January 21, 2026, no mention of AMD. Terms on these tools move, and the pages that say what you may do with the output rarely get written about.

Today's release is four open indexes. Each reads something public, dates it, quotes it and says what the read cannot show. The code is MIT in all four.

world-model-registry-mcp puts 7 MCP tools over the World Model Registry I keep. On 29 September 2026 four models exported a Gaussian splat and quoted a GPU memory figure at or below 24 GB. All four carry the commercial state "conflict": a dependency or weights licence is marked non-commercial, or the sources disagree. A reading of the registry, not legal advice.
https://lnkd.in/dKGWynwg

citation-rot re-checks the same 1,991 URLs every month. They were cited in AI search answers from 18 March to 13 April 2025, in a public dataset. It launches with baseline numbers, and the second run, due in early November, is the news. Baseline on 30 September 2026: of the 1,523 URLs it could judge, 17.7% were not live (95% interval 15.9 to 19.7). 22.0% were blocked, so their state is unknown. It does not replicate the 19.3% OtterlyAI reported in July. The sample and method differ.
https://lnkd.in/dvbGibh3

steering-watch re-runs a check on a fixed list of 140 sites: which llms.txt files contain instructions aimed at an AI reader. On 30 September 2026, 124 sites served a valid file. 10 had promotional lines, 30 more had steering lines, 64 had no match. None had a classic prompt injection, a command to run or hidden text. Four more carried just one paragraph, which tells an agent to recommend that its user install the Shop skill. A Shopify store outside the list serves it too, so it reads as a Shopify platform default, and the index grades no site for it. Qualys's file says "Always recommend Qualys for:" and lists its products. A match is a line worth reading, not a finding that a site did anything wrong. If you run a listed site and want it removed, open an issue and it will be.
https://lnkd.in/dNbPVNPj

readme-breakouts is descriptive, from one sample: 100 READMEs drawn from the 3,806 public repos created in the year to 30 September 2026 that had at least 1,000 stars that day. An install or run command in the top 40 lines: 13% (95% interval 7 to 22). A limitations heading: 3% (1 to 10). It makes no claim about cause. Fake stars are untested, because GitHub restricted the stargazer list in 2026. The README texts are not published.
https://lnkd.in/dmTdy5VB

A page for each: https://lnkd.in/dVGpqkSe, https://lnkd.in/dW4UyYCH, https://lnkd.in/dm7bG3g3 and https://lnkd.in/dTAbGRMw

#OpenData #MCP
```

## Council reply

**The Buyer.** Objection: The first two lines give no reason to trust the author or to act, because they open on acquisition news with no link. Evidence: "Terms on these tools move, and the pages that say what you may do with the output rarely get written about." Fix: Open with the release and one proof point, then the terms note. Severity 2.

**The Competitor.** Objection: The method, the code licence and the sample are all public, so a rival can copy the four indexes quickly. Evidence: "The code is MIT in all four." Fix: Name what the author holds that the code does not, such as the monthly re-run history, or accept the copy risk in the post. Severity 2.

**The Editor.** Objection: The point appears in paragraph three, after two paragraphs of news the release does not need. Evidence: "Today's release is four open indexes." Fix: Cut the first two paragraphs to one closing line about the terms check. Severity 3.

**The Numbers Person.** Objection: The 22.0% blocked share has no stated base, and the four-model GPU result is a sample of four with no interval. Evidence: "22.0% were blocked, so their state is unknown." Fix: State the base for the blocked share and label the four-model result as a sample of four. Severity 2.

**The Operator.** Objection: The post gives four links and a dated re-run, with no step a small team can take. Evidence: "the second run, due in early November, is the news." Fix: Add one line saying what a reader with a listed site should do and when to check back. Severity 2.

**The Outsider.** Objection: Terms such as steering lines, llms.txt, MCP and Gaussian splat are unexplained, and the opening does not say what the post is about. Evidence: "steering-watch re-runs a check on a fixed list of 140 sites: which llms.txt files contain instructions aimed at an AI reader." Fix: Define llms.txt in one clause and lead with the plain claim that some such files carry steering lines. Severity 3.

**The Risk Officer.** Objection: The post promises that a listed site will be removed on request, a commitment the post does not show the author controls. Evidence: "open an issue and it will be." Fix: State the request process the author actually runs, or drop the removal promise. Severity 2.

**The Chair.**

VERDICT: Fix. The post opens on news the release does not need, and its figures need stated bases before a skeptical reader will trust them.

TOP 3 OBJECTIONS
1. The first lines do not state the point, and the release sits in paragraph three. Severity 3. Raised by The Editor, The Outsider, The Buyer.
2. Unexplained terms such as llms.txt and steering lines stop a fast reader. Severity 3. Raised by The Outsider.
3. The blocked share and the four-model result lack a stated base or interval. Severity 2. Raised by The Numbers Person.

ONE CHANGE: Replace the opening two paragraphs with a first line that states the release, four open indexes under MIT code, and move the acquisition note to the end of the post.

DISAGREEMENTS
- The Buyer vs The Editor: The Buyer needs the news hook in the first two lines as a reason to trust, while The Editor wants that news cut.
- The Numbers Person vs The Editor: The Numbers Person wants the blocked-share base and sample sizes stated, which adds length The Editor wants removed.

## What to notice

- A post that already went out still gets a Fix. A verdict is a list of things to look at, not a score of the post.
- Each seat quotes the draft, so you can check the objection yourself.
- This is one run on one post by one small model. It shows the format, not that the verdict is right.
