# Example 2: a pricing offer, run through the Claude Code skill (fictional)

Mode: Pricing and offer. Run from `SKILL.md` by a small model (Claude Haiku) on 1 Nov 2026. The company and the price are made up. Only the Chair's output is shown here. The model opened SKILL.md, modes/pricing.md and all seven seat files.

## Draft

```
Northwind Fitting Co. Our new Complete Wardrobe Package is 49,999 rupees. It includes everything: styling, tailoring, a lifetime of alterations and priority support. Our competitors charge far more. Book this week, only 3 slots left.
```

## Chair output

VERDICT: Fix. The price is stated (49,999 rupees), but scope and result are not, and the rival and slot claims do not survive a skeptical read.

TOP 3 OBJECTIONS
1. The scope of "everything" and the lifetime promise are undefined, so the buyer cannot tell what the price covers. Raised by the Buyer, the Operator and the Risk Officer.
2. The rival price claim has no baseline or source, and the "3 slots left" count has no source or date. Raised by the Numbers Person.
3. Nothing in the draft separates this bundle from a rival's, so a rival can copy it. Raised by the Competitor.

ONE CHANGE
Replace "It includes everything" with each named inclusion and the stated limit on lifetime alterations.

DISAGREEMENTS
- The Editor wants "It includes everything:" cut for brevity. The Outsider wants a plain sentence added saying what a wardrobe package is.
- The Numbers Person wants a sourced rival price. The Competitor sees a named rival price as a benchmark a rival can undercut.

## What to notice

- The Chair weights objections by the mode: in Pricing, the Buyer, the Numbers Person and the Competitor count most.
- One run, one draft, one model. It shows the skill path works. It does not show the verdict is right.
