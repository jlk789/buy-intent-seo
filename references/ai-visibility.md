# AI Visibility — Does AI Recommend You?

Two separate measurement systems, because they cover different surfaces and give
different data. Use both.

## System 1 — Google's AI surfaces (GSC Generative AI performance report)

Since June 3, 2026, Google Search Console has a dedicated **Generative AI
performance report** separating impressions in AI Overviews, AI Mode, and Discover
AI features from classic organic.

- **What it gives**: impressions, broken down by page, country, device, and date
  (hourly to monthly). It shows which of *your* URLs surface in Google's AI
  answers.
- **What it doesn't**: no clicks, no CTR, no query-level data yet; Google surfaces
  only. Rolling out region by region, so a property may not have it yet. There's
  also a settings toggle to opt content out of AI features — don't flip it unless
  the user has a deliberate reason.
- **How to use it (Phase 6)**: for each BUILD you shipped, check whether it starts
  appearing in AI impressions and trend it over time. Rising AI impressions on a
  buy-intent page is early evidence the asset is being used to answer purchase
  questions.

This report tells you nothing about ChatGPT, Perplexity, Claude, or Gemini. For
those, use System 2.

## System 2 — The prompt panel (everything non-Google)

There is no native analytics for ChatGPT/Perplexity/Claude/Gemini, and GA4 misses
roughly 80% of AI mentions (only ~20% include a clickable citation link). The
reliable method is to **run the prompts yourself and log what the engines say.**
Claude can run this panel directly; paid GEO tools (Otterly, Peec, Ahrefs Brand
Radar, Semrush AIO, etc.) automate the same idea at higher volume if the user
wants it.

### Build the panel

Use a fixed set of buy-intent prompts derived from the business profile — the
questions a real buyer would ask an assistant. Store them in
`assets/... /ai-panel-prompts` (or inline in the ledger). Cover:
- Category: "What are the best [category] tools for [ICP]?"
- Alternatives (offense): "What are the best alternatives to [competitor]?"
- Head-to-head: "Is [your brand] or [competitor] better for [use case]?"
- Fit: "Is [your brand] good for [ICP/use case]?"
- Objection: "What are the downsides of [your brand]?"

### Run it

- Run **each prompt at least twice per engine** — responses are non-deterministic,
  so a single run is noise. For a stable read, more runs are better; a small panel
  run repeatedly over time beats a huge one run once.
- Run across the engines the user cares about (at minimum ChatGPT and Perplexity;
  add Claude/Gemini as relevant).

### Log, per prompt × engine × run

- **Mentioned?** yes/no.
- **Position/prominence**: recommended first, listed among several, mentioned in
  passing, or absent.
- **Framing**: what it says about you — accurate? flattering? a caveat attached?
- **Sources cited**: capture the URLs, and tag each **owned** (your site),
  **earned** (third-party listicle, review platform, press), or **competitor**.
  This tells you *why* the engine says what it says, which is what you can act on.

### Score

A simple share-of-voice style read is enough to trend:
```
visibility = (# engine-runs where you're mentioned) / (total engine-runs)
prominence = weighted by first-choice > listed > passing
```
Track visibility and prominence per cluster over time in the ledger.

## Closing the loop (this is the actionable part)

The source tags are the lever. If an engine recommends a competitor and cites a
listicle or review platform:
- That's an **EARN** target — get accurately represented in that exact source.
- Because AI inclusion tracks citation frequency across corroborating sources,
  EARN work (placements, review velocity, consistent honest facts everywhere) is
  the primary way to move AI recommendations — more than any single on-domain
  page.

So the prompt panel doesn't just measure; it generates the next EARN backlog. Feed
those targets back into Phase 3 as EARN rows.
