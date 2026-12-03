# Page Templates (MDX-friendly, CMS-agnostic)

Skeletons only — fill with real evidence per `references/evidence-and-honesty.md`.
Frontmatter is generic; adapt keys to the site's CMS/Astro/Next config. Nothing
here should ship with a placeholder still in it.

---

## Comparison page — `[you] vs [competitor]`

```mdx
---
title: "[You] vs [Competitor]: an honest comparison [year]"
description: "Which is right for you? Real prices, real trade-offs, updated [date]."
canonical: "/vs/[competitor]"
updated: "[YYYY-MM-DD]"
---

# [You] vs [Competitor]

**Short version:** [You] is the better choice if [specific ICP/job].
[Competitor] is the better choice if [the segment where they genuinely win].

## At a glance
| | [You] | [Competitor] |
|---|---|---|
| Best for | [ICP] | [their ICP] |
| Starting price | [$X, dated, sourced] | [$Y, dated, sourced] |
| [Decision attribute 1] | [real value] | [real value] |
| [Decision attribute 2] | [real value] | [real value] |

## Where [Competitor] is the better choice
[A real, specific section. This is the trust anchor — do not skip or tokenize.]

## Where [You] win
[Tied to specific ICP jobs, with evidence/screenshots.]

## Pricing reality
[Real current numbers for both, or a sourced link if they change often.]

## Bottom line
[Restate who each is for.]
[Primary CTA: trial/demo]  ·  [Secondary: "still deciding? here's who each is for"]
```

---

## Pricing page — consolidates pricing / cost / "how much"

```mdx
---
title: "[Product] pricing: real costs by plan [year]"
description: "Actual prices, what's in each tier, and what drives your total cost."
canonical: "/pricing"
updated: "[YYYY-MM-DD]"
---

# [Product] pricing

[One line: how it's priced — per seat / usage / flat, and the honest starting point.]

## Plans
| Plan | Price [dated] | Best for | Key inclusions | Notable limits |
|---|---|---|---|---|
| [Tier] | [$X] | [who] | [real] | [real] |

## What drives your cost
[Seats, usage, add-ons — so the reader can estimate their real number.]

## Which plan is actually right for you
[Honest guidance, including where a cheaper tier is genuinely enough.]

[Primary CTA matched to how it's bought]
```

---

## Alternatives listicle — `[competitor] alternatives` (only if BUILD, not EARN)

```mdx
---
title: "[N] best [Competitor] alternatives [year]"
description: "Honest picks by use case, including real limitations."
canonical: "/[competitor]-alternatives"
updated: "[YYYY-MM-DD]"
---

# Best [Competitor] alternatives

## How to choose
[A genuine framework for this decision — not "pick us."]

## The alternatives
### [Tool] — best for [use case]
[Real strengths, real limitation, real price. Include yourself fairly and label it.]

### [Your product] — best for [your genuine niche]
[Same honest treatment. No special pleading.]

## Bottom line
[Who should pick what.]
```

---

## Trial / demo landing — CRO asset

```mdx
---
title: "Start your [Product] free trial"
description: "[What happens on click. Time to value.]"
canonical: "/trial"
---

# [Outcome-led headline]
[One line matching the query's intent — self-serve trial vs sales demo.]

[PRIMARY CTA — above the fold]

- What happens next: [exact steps]
- Required: [card / no card]
- Time to first value: [real]
```
