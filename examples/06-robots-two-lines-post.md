# Example 6: a short explainer post (real, 9 Oct 2026)

Mode: Post. All seven seats. This is one of the author's own published LinkedIn posts, reviewed by a small model (Claude Haiku) from `prompt/council.md` on 10 Nov 2026. The reviewer was given the post text only, never its reach. The reply is shown as the model wrote it.

## Draft

```
Two lines in your robots.txt. Only one has a reader on record.

The old one, User-agent and Disallow, is what crawlers document. OpenAI tells you to allow OAI-SearchBot in it. Google takes a Disallow for Google-Extended as a training opt-out.

The new one is a "content-signal" line. Google Search Advocate John Mueller, in a Reddit comment in July: "AFAIK none of the crawlers / llms use the "content-signal" robots.txt directives." His words, hedge included.

Even the old line has edges. OpenAI's own page: "Because these actions are initiated by a user, robots.txt rules may not apply." That is one user agent, and it says "may not".

And Bing doesn't read a robots.txt "no training" preference yet. Cloudflare says Microsoft is building it, "targeted for early 2027".

Open the robots.txt file on your own domain. Look for a content-signal line, and for any Disallow under a crawler you want to be found by.

Every quote and source:
https://lnkd.in/eB3ju5sg
```

## Council reply

**The Buyer.** Objection: The post makes a clear claim but gives the reader no reason to act on it and no next step beyond a check they may not know how to run. Evidence: "Open the robots.txt file on your own domain." Fix: End with one concrete action and what the reader gains from it. Severity 2.

**The Competitor.** Objection: The post hands out the full check for free, so a rival can copy the checklist and wrap it in a paid scan or audit. Evidence: "Look for a content-signal line, and for any Disallow under a crawler you want to be found by." Fix: Keep the checklist short and add a proof point only your own work can give, such as a scan of real domains. Severity 2.

**The Editor.** Objection: The point sits in line one, but the middle repeats the "only one has a reader" idea and the hedges pile up, so the post slows before its last line. Evidence: "Even the old line has edges." Fix: Merge the two caveats into one sentence and cut the repeated framing. Severity 2.

**The Numbers Person.** Objection: "Only one has a reader on record" is a count with no source for the count, and the 2027 date is a stated target presented as a settled fact. Evidence: "targeted for early 2027" Fix: Name where the count comes from and label the date as the company's stated target with the date it was stated. Severity 2.

**The Operator.** Objection: A small team reading this cannot tell what to change if they find a Disallow line or a content-signal line, so the post ends at diagnosis. Evidence: "Look for a content-signal line, and for any Disallow under a crawler you want to be found by." Fix: Say which line to keep, which to remove, and who on the team edits the file and how. Severity 2.

**The Outsider.** Objection: Terms such as robots.txt, User-agent, Disallow, crawler and content-signal go unexplained, and the first line assumes the reader knows what the file is. Evidence: "Two lines in your robots.txt." Fix: Add one plain sentence after line one saying robots.txt is the file that tells automated bots what they may read on a site. Severity 3.

**The Risk Officer.** Objection: The post attributes quotes and a forecast to named companies and an individual, and the sourcing depends on a link that could change or be read out of context. Evidence: "His words, hedge included." Fix: Check each quote against its live source before posting, date each one, and keep the hedges exactly as the source wrote them. Severity 2.

**The Chair.**

VERDICT: Fix. The claims are sourced and the reasoning is clear, but an outsider cannot follow the terms and the reader has no step they can take today.

TOP 3 OBJECTIONS
1. Robots.txt and its terms are unexplained for a newcomer. Severity 3. Raised by The Outsider.
2. Quotes and a forecast are presented without dates or labels. Severity 2. Raised by The Numbers Person, The Risk Officer.
3. The post ends without a step a small team can take. Severity 2. Raised by The Operator, The Buyer.

ONE CHANGE
Add one plain sentence after line one that explains robots.txt, then state the exact check the reader should run and what result means action.

DISAGREEMENTS
- Competitor vs Buyer: The Competitor wants the checklist kept short and partly withheld to protect the offer, while The Buyer needs the full check to act on it.
- Editor vs Numbers Person: The Editor wants the hedges cut to tighten the post, while The Numbers Person wants the hedges kept so the forecast and quotes stay accurate.

## What to notice

- A post that already went out still gets a Fix. A verdict is a list of things to look at, not a score of the post.
- Each seat quotes the draft, so you can check the objection yourself.
- This is one run on one post by one small model. It shows the format, not that the verdict is right.
