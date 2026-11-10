# Back-test result

Read on 10 Nov 2026. n = 10. One account.

## What was run

- The 10 oldest posts visible on one LinkedIn Activity page (shown as 3 weeks to 1 month old on 10 Nov 2026). The Activity page stopped loading older posts after 20.
- Each post was scored once, in Post mode, by a separate small Claude Haiku agent. The agent was given `prompt/council.md` and the text of that one post. It never saw impressions, reactions, comments or the other posts.
- The verdicts were committed (`verdicts.jsonl`) before the impression counts were read.
- The author had already seen impression counts for some of these posts in an earlier session. That is why the scorer was isolated.

## Result

| Verdict | Posts | Median impressions |
|---|---|---|
| Ship | 0 | none |
| Fix | 10 | 38 |
| Kill | 0 | none |

Impressions ranged from 12 to 91.

All ten posts got Fix. A test of "do Ship posts reach more people than Kill posts" needs both groups, and there are none. **This back-test cannot say whether the verdicts predict reach.** It does show something else: on this scorer and this mode, the council did not separate good posts from bad ones. It found something to fix in every post, mostly unexplained terms and claims without a link.

## Caveats

- n = 10, one account, about 940 followers. No significance claim.
- Impressions depend on timing, topic and the feed, and are not a measure of quality.
- One run per post by one small model. A larger model, or a second run, could give different verdicts.
- The posts were chosen by age, not at random.
- The post mode asks for sources inside the post. These posts put sources on linked pages, so the Numbers and Risk seats flagged them. That is a fair finding about the posts and also a built-in lean towards Fix.

## Files

- `posts.jsonl`: the 10 post texts.
- `verdicts.jsonl`: the verdict and top three objections for each.
- Per-post impression counts are not published.
