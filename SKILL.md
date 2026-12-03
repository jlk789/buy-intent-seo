---
name: buy-intent-seo
description: >-
  Plan and produce bottom-of-funnel, buy-intent SEO assets for a website —
  comparison pages, pricing pages, alternatives listicles, and review briefs —
  built on real evidence, and decide when NOT to publish at all. Use this skill
  whenever the user is doing SEO, content planning, keyword work, competitor
  comparison pages, "alternatives" or "vs" pages, pricing pages, review strategy,
  Search Console analysis, or AI/LLM visibility ("does ChatGPT recommend us"),
  and any time they mention programmatic SEO, money keywords, commercial-intent
  or bottom-of-funnel content, or ranking for a product/competitor term — even if
  they don't name the asset type. Prefer this skill over generic "write an
  article" behavior for any commercial query; its entire job is to avoid
  publishing thin, scaled content that Google now penalizes.
---

# Buy-Intent SEO

Most SEO content fails the same way: pick a high-volume keyword, generate ~2,000
words, publish, repeat until the calendar looks busy. Since Google's March 2026
core/spam updates, that pattern isn't just low-converting — it's an active
liability. Google explicitly targets **scaled content abuse** (large volumes of
low-value pages regardless of how they were made), and sites doing this at scale
lost 50–80% of organic traffic, often dragging their good pages down with the
domain. As of May 2026, attempting to manipulate AI answers in Search is also
treated as spam.

This skill does the opposite. It targets the searches **closest to a buying
decision**, builds one strong asset per decision on **real evidence**, and — the
part that matters most — **decides when to publish nothing at all** and earn an
off-domain placement instead.

The single most important rule: **volume is the enemy, not the goal.** A "no
publish" outcome is a success, not a failure. Never generate a page to fill a
calendar. Every asset must earn its place against the decision gate below.

## The skill is business-agnostic

All site specifics live in a **business profile**, so the same skill works across
different sites and different accounts. Before doing anything else:

1. Look for a filled-in business profile (usually `business-profile.md` in the
   project, or ask the user where it is).
2. If none exists, copy `assets/business-profile.template.md`, walk the user
   through it, and save it. Do not proceed to query work without it — every
   decision downstream depends on knowing the ICP, the real prices, the
   competitor set, and the **honest weaknesses**.

## Phase pipeline

Run these in order. Each phase can terminate in "don't publish."

### Phase 1 — Learn

Load the business profile. Confirm: ICP and the one buying decision each ICP
segment is trying to make; the real product, real prices, and real limitations;
the competitor set (direct + the tools your ICP is currently stuck in); and the
review platforms that matter in this category (G2, Capterra, TrustRadius, etc.).

If the profile is thin on **honest weaknesses**, stop and get them. A comparison
or alternatives asset with no admitted trade-off is not credible to buyers, is
not citation-worthy to LLMs, and reads as marketing to Google's raters.

### Phase 2 — Harvest queries

Goal: a list of buy-intent queries, each tagged two ways.

**Source the queries** (in priority order):
- Search Console export (best — real demand you already touch). See
  `references/query-harvesting.md` for how to pull and read it, including the new
  Generative AI performance report.
- The buy-intent matrix: for each competitor and the user's own brand, generate
  `alternatives`, `vs`, `pricing`/`cost`, `reviews`, `free trial`/`demo`,
  `discount`/`coupon`, plus long-tail spins (by ICP, use case, integration,
  industry, company size).

**Tag every query on two axes** (this is the core move most SEO skips):
- **Family**: alternatives · vs · pricing · reviews · trial/demo · discount ·
  other.
- **Whose-intent**: `own` (your brand named) · `competitor` (a rival named) ·
  `category` (neither, e.g. "best X tools") · `neutral`.

Then **cluster** near-identical queries — pricing + cost + "how much does X cost"
almost always rank the same page (~92% of the time), so they are ONE asset, not
three. The `scripts/score_queries.py` helper tags family, scores buy-intent, and
clusters a GSC export automatically.

### Phase 3 — Decide (the gate)

For each **cluster**, run the decision tree in `references/decision-tree.md`. It
routes every cluster to exactly one of:

- **BUILD [asset type]** — publish an on-domain page. Only when an on-domain page
  can realistically win the SERP AND you have real evidence AND it doesn't
  duplicate an existing page.
- **EARN** — do NOT publish a page; earn an off-domain placement instead (get
  into the listicles that already rank, drive review velocity, seed corroborating
  mentions). This is the right answer for most `alternatives` and `reviews`
  clusters, where the winners are off-domain — and it is also what makes AI
  engines recommend you.
- **DEFEND** — own-brand defensive page (e.g. "[your brand] alternatives"),
  low-priority, only to control the narrative for people already trying to leave.
- **SKIP** — publish nothing. Reasons: SERP is unwinnable and not worth earning;
  intent already served by an existing page (cannibalization); no honest
  evidence available; volume/conversion not worth the maintenance cost; or the
  honest answer is that a competitor is genuinely better for this segment.

Record the route and the reason for every cluster in the tracking ledger, even
the SKIPs — the "why not" is as valuable as the "what."

### Phase 4 — Build (BUILD routes only)

Read the relevant section of `references/asset-playbooks.md` for the asset type,
and follow `references/evidence-and-honesty.md` without exception. Non-negotiable
evidence rules:
- Use **real, current prices** — pull them, cite the source and date, never
  invent or round for convenience.
- Include **screenshots or specific, verifiable product facts**, not vague
  adjectives.
- State **honest limitations** — where you lose, who you're not for. This is the
  moat: it builds buyer trust, earns LLM citations, and satisfies E-E-A-T.
- Never fabricate a stat, quote, review, or capability. If you can't substantiate
  it, cut it. A fabrication is an automatic SKIP, not a smaller claim.

Page skeletons are in `assets/page-templates.md` (MDX-friendly, CMS-agnostic).

### Phase 5 — Register

Publish to the CMS if a connector/repo is available, or emit CMS-ready MDX/
markdown for the user to commit. Either way, add a row to the tracking ledger
(`assets/tracking-ledger.template.md`): URL, target cluster, asset type,
whose-intent, publish date, evidence sources, and the measurement baseline.

Sending/publishing anything public, or committing to a repo, is an action the
user must approve first — draft it, show it, wait for the go-ahead.

### Phase 6 — Measure

Two separate systems (see `references/ai-visibility.md`):
- **Google, classic + AI surfaces**: GSC Performance report for rank/impressions,
  and the GSC Generative AI performance report for AI Overview / AI Mode
  visibility (impressions only, Google surfaces only).
- **Other AI engines** (ChatGPT, Perplexity, Claude, Gemini): a **prompt panel**
  Claude runs directly — a fixed set of buy-intent prompts, run at least twice
  per engine (responses are non-deterministic), logging whether you're mentioned,
  in what position, with what framing, and which sources are cited (owned /
  earned / competitor). GA4 can't see ~80% of AI mentions, so the panel is the
  only reliable read.

On a cadence (monthly is a sane default), re-measure and **prune**: pages that
haven't ranked or converted after a fair window are candidates for consolidation
or removal, not more pages layered on top.

## When the user just wants one page

If the user points at a single, already-chosen asset ("write our Asana-vs-us
page"), you can enter at Phase 4 — but still run the Phase 3 gate on it first in
one pass. If the honest answer is EARN or SKIP, say so and explain why before
building. Talking a user out of a page that will fail is the highest-value thing
this skill does.

## Reference map

- `references/decision-tree.md` — the full BUILD/EARN/DEFEND/SKIP logic and the
  whose-intent × SERP-ownership matrix.
- `references/query-harvesting.md` — sourcing queries, GSC pull, buy-intent
  scoring, clustering.
- `references/asset-playbooks.md` — how to build each asset type well.
- `references/evidence-and-honesty.md` — evidence standards, E-E-A-T,
  citation-worthiness, the honesty gate.
- `references/ai-visibility.md` — GSC gen-AI report + the prompt-panel method.
- `assets/business-profile.template.md` — fill once per site.
- `assets/tracking-ledger.template.md` — the page + measurement registry.
- `assets/page-templates.md` — MDX skeletons per asset type.
- `scripts/score_queries.py` — parse a GSC export, tag/score/cluster buy-intent.
