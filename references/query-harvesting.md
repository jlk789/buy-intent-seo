# Query Harvesting

Goal of Phase 2: a de-duplicated list of buy-intent **clusters**, each tagged by
family and whose-intent, ranked by opportunity. Prefer real demand (Search
Console) over invented keyword lists.

## Sourcing, in priority order

### 1. Search Console (best signal)

GSC shows queries you *already* touch — real demand, real positions. Two ways in:

- **Export**: In GSC → Performance → Search results → export (CSV/Excel). The
  Queries sheet has columns roughly: Query, Clicks, Impressions, CTR, Position.
  Have the user paste it or drop the file, then run `scripts/score_queries.py` on
  it.
- **API / connector**: if a Search Console connector or the Search Analytics API
  is available in this account, pull the last 3–6 months of query-level data
  filtered to positions 4–20 (the "almost ranking" band where buy-intent pages
  have the most upside).

**Generative AI performance report (new, June 2026)**: GSC now has a dedicated
Generative AI report separating AI Overview / AI Mode / Discover impressions from
classic organic. It's impressions-only (no clicks, CTR, or query yet) and Google
surfaces only, still rolling out region by region. Use it in Phase 6 to see which
of your pages already surface in Google's AI answers — it does **not** cover
ChatGPT/Perplexity/etc. (that's the prompt panel).

What to look for in the export:
- Queries in positions **4–20** with real impressions = fastest wins.
- Queries that already match a buy-intent family = prioritize.
- High-impression queries with position >20 and buy-intent = candidates, but
  check the SERP is winnable (decision tree Q2) before committing.

### 2. The buy-intent matrix (generate to fill gaps GSC doesn't show)

For **each competitor** in the business profile, and for the **user's own brand**,
generate:

| Family | Pattern | Typical whose-intent |
|---|---|---|
| alternatives | `[brand] alternatives`, `alternatives to [brand]`, `[brand] competitors` | own or competitor |
| vs | `[brand A] vs [brand B]`, `[brand A] or [brand B]` | mixed |
| pricing | `[brand] pricing`, `[brand] cost`, `how much is [brand]`, `[brand] price` | any |
| reviews | `[brand] reviews`, `is [brand] good`, `[brand] review [year]` | any |
| trial/demo | `[brand] free trial`, `[brand] demo`, `try [brand]` | any |
| discount | `[brand] discount`, `[brand] coupon`, `[brand] promo code` | any |
| category | `best [category] tools`, `best [category] for [ICP]` | category |

**Long-tail spins** (this is where buy-intent + winnability compound): append
qualifiers from the profile — ICP segment, use case, integration, industry,
company size, region. E.g. `best [category] for [ICP]`, `[brand] vs [brand] for
[use case]`, `[brand] pricing for [company size]`. Long-tail buy-intent queries
have lower volume but far higher conversion and are usually more winnable.

## Tagging

Every query gets:
- **family** (from the matrix above)
- **whose-intent**: `own` if the user's brand is named; `competitor` if a rival is
  named; `category` if neither but it's a category roundup; `neutral` otherwise.

`scripts/score_queries.py` does this automatically from the profile's brand and
competitor names.

## Scoring

Rank clusters by a simple, transparent score (the script computes this; tune
weights to taste):

```
opportunity = intent_weight × position_factor × log(1 + impressions)
```

- `intent_weight`: pricing/vs/trial (closest to money) > alternatives/reviews >
  category > other.
- `position_factor`: highest for positions 4–15 (winnable upside), lower for
  1–3 (already won) and >30 (far off).
- `impressions`: real demand; log-scaled so a few huge queries don't dominate.

Score is a **prioritizer, not a decider** — a high score still has to pass the
Phase 3 gate. A high-scoring `alternatives` cluster that's third-party-locked is
still an EARN, not a BUILD.

## Clustering

Collapse queries that share SERP intent into one cluster so you build one asset,
not several competing ones:
- Obvious morphology: pricing / cost / price / "how much".
- Near-duplicate phrasings (the script uses string similarity; confirm by
  spot-checking the actual SERPs — if two queries return substantially the same
  top results, they're one cluster).
- One cluster → at most one asset. That's the anti-cannibalization rule from the
  decision tree, applied at harvest time.

Output of Phase 2: a ranked table of clusters, each with family, whose-intent,
representative query, combined impressions, best position, and score — ready for
the decision gate.
