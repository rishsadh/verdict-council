# Example 3: a research post (real, 22 Oct 2026)

Mode: Post. All seven seats. This is one of the author's own published LinkedIn posts, reviewed by a small model (Claude Haiku) from `prompt/council.md` on 10 Nov 2026. The reviewer was given the post text only, never its reach. The reply is shown as the model wrote it.

## Draft

```
Zomato shut the door on AI. Then left the checkout open.

On 7 October we read Zomato's robots.txt as part of a sweep of big sites. It tells nine named AI crawlers, ChatGPT's, Claude's and Perplexity's among them, to stay out of the whole website. Two files are the exception: /llms.txt and /mcp-tools.md.

The first one is a set of instructions for an AI that wants to order food for you. Find restaurants, read a menu, calculate the cart, place the order, and ask you to confirm before it does.

eBay's robots.txt, read the same day, says the opposite. "Checkouts are strictly for human users." Buy-for-me agents are "strictly prohibited", with "legal action" for unauthorized agents in checkout.

Two big marketplaces, in writing, with opposite rules for the same new kind of customer.

I don't know why Zomato chose this and I won't guess. What I take from it is that "should AI read my site?" isn't the first question anymore. The first question is what you want an AI to be able to do once it's there, and whether your site says so anywhere.

Our own site does a third thing. On 7 October we asked for our home page six times: once as a browser, and once each as GPTBot, OAI-SearchBot, ChatGPT-User, ClaudeBot and PerplexityBot. All six got the same page, 4,109 characters of text, and our robots.txt lets every crawler in.

To be clear, none of this shows any AI obeys these files. It's what each company publishes, not what the bots do with it.

If your site takes orders or bookings, which of the three would you pick?
```

## Council reply

**The Buyer.** Objection: The post never says what a site owner should do after reading it, and the closing question asks them to choose without stated options or stakes. Evidence: "If your site takes orders or bookings, which of the three would you pick?" Fix: Name the three options in one line each and add one sentence on what each means for a site that takes orders. Severity 2.

**The Competitor.** Objection: The post gives away the full method and findings for free, so a rival could repeat the sweep from the text alone. Evidence: "On 7 October we read Zomato's robots.txt as part of a sweep of big sites." Fix: Keep the finding and cut the file-by-file method, or offer the full sweep as a paid report. Severity 1.

**The Editor.** Objection: The point is clear in the opening line, but the contrast between the two marketplaces is made twice and the hedge about intent does no work. Evidence: "I don't know why Zomato chose this and I won't guess." Fix: Cut the repeated contrast sentence and reduce the intent paragraph to one line. Severity 2.

**The Numbers Person.** Objection: The "nine named AI crawlers", "4,109 characters" and "six" requests rest on one day's fetch with no method, saved copy or link, so the reader cannot check them. Evidence: "All six got the same page, 4,109 characters of text" Fix: Add the fetch method, a link or hash of the saved results, and state that the sample is one day. Severity 3.

**The Operator.** Objection: A small team cannot act on this because the post names no check to run on their own robots.txt or llms.txt and no step for a site that takes bookings. Evidence: "If your site takes orders or bookings, which of the three would you pick?" Fix: Give the reader one concrete check they can run today on their own site before the closing question. Severity 2.

**The Outsider.** Objection: Terms such as robots.txt, llms.txt, mcp-tools.md and crawler are never explained, so the second paragraph does not make sense to a reader who skims. Evidence: "Two files are the exception: /llms.txt and /mcp-tools.md." Fix: Explain robots.txt and each file in a few words where it first appears. Severity 2.

**The Risk Officer.** Objection: The headline says Zomato "left the checkout open", a claim the quoted file does not prove, and eBay's legal threat is quoted about a named company without context. Evidence: "Then left the checkout open." Fix: Rewrite the headline to state only what the two published files say, and quote each company's exact text with its source and date. Severity 3.

**The Chair.**

VERDICT: Fix. The headline and the unsourced figures would not survive a skeptical read, though the core finding is usable once they are labelled and sourced.

TOP 3 OBJECTIONS
1. The figures (nine crawlers, 4,109 characters, six requests) have no method, saved evidence or sample size in the post. Severity 3. Raised by The Numbers Person.
2. The headline "left the checkout open" goes beyond the file quoted, and eBay's legal threat is quoted without context. Severity 3. Raised by The Risk Officer.
3. The closing question gives no options and no next step for a site owner. Severity 2. Raised by The Buyer, The Operator.

ONE CHANGE
Rewrite the headline to claim only what the two published files say, and put the fetch method and date directly under the figures.

DISAGREEMENTS
- The Competitor vs The Numbers Person: The Competitor wants the method kept out of the post to protect the finding, while The Numbers Person needs it in the post to back the figures.
- The Buyer vs The Editor: The Buyer wants a stated next step added, while The Editor wants the closing question cut.

## What to notice

- A post that already went out still gets a Fix. A verdict is a list of things to look at, not a score of the post.
- Each seat quotes the draft, so you can check the objection yourself.
- This is one run on one post by one small model. It shows the format, not that the verdict is right.
