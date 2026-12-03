# Evidence & Honesty

This is the quality bar that separates a page that ranks and gets recommended
from scaled content that gets penalized. Since Google evaluates usefulness
regardless of how content was produced, and since AI engines cite corroborated,
specific sources, evidence and honesty are not ethics add-ons — they are the
ranking and recommendation strategy.

## The evidence rules (non-negotiable on BUILD routes)

1. **Real, current prices.** Pull the actual numbers. Cite the source and the
   date observed. Prices change — a dated, sourced number is trustworthy; an
   invented or stale one destroys the page's credibility and yours. If you can't
   verify a price, write "not published" and link the pricing page rather than
   guessing.

2. **Specifics, not adjectives.** Every claim should be verifiable. Replace
   "seamless integration" with the named integration and what it does. Replace
   "great support" with the actual support channels and hours. If a claim can't be
   made specific, it's probably not true enough to publish.

3. **Screenshots / concrete artifacts** where they carry the argument (UI, a real
   report output, an actual settings screen). Use real ones; never mock up a
   screenshot to imply a capability.

4. **Honest limitations.** State where the product loses and who it's not for.
   This is counterintuitive but it's the highest-trust move on the page:
   - Buyers trust a comparison that admits weaknesses and screenshot/share it.
   - LLMs preferentially cite balanced, specific sources over one-sided marketing.
   - Google's rater guidelines reward demonstrable, first-hand, balanced
     expertise (E-E-A-T).

5. **Attribution.** Every external stat, quote, or claim gets a real source. No
   source → cut the claim. Never attribute a fabricated quote to a real person or
   company.

## The honesty gate (a hard stop)

If building the asset as specified would require you to **fabricate** anything — a
price, a stat, a review, a capability, a screenshot, a quote — **stop**. Do not
substitute a smaller or hedged version of the false claim. Route the cluster to
SKIP or EARN and tell the user exactly what evidence is missing. A page built on a
fabrication is worse than no page: it's a trust and (for pricing/claims) potential
legal liability, and it's exactly the low-value pattern Google's scaled-content
enforcement targets.

If the honest comparison shows a competitor is genuinely better for the segment,
don't paper over it. Either reframe to the segment where you actually win, or SKIP
the segment. Never publish a page that lies about who's better.

## Why this doubles as GEO (getting recommended by AI)

AI engines synthesize recommendations from many sources and favor content that is:
- **Specific and factual** (nameable prices, features, integrations) — easy to
  extract and cite.
- **Corroborated** — the same facts appearing across your page, review platforms,
  and third-party listicles. This is why EARN routes (placements, review velocity)
  feed AI recommendation as much as any on-domain page.
- **Balanced** — pages that state trade-offs read as trustworthy sources, not ads.

So the evidence standard here isn't a separate GEO tactic — building honest,
specific, well-sourced assets *is* the GEO tactic. Track the payoff with the
prompt panel in `references/ai-visibility.md`.

## Post-2026 scaled-content self-check

Before publishing any BUILD, confirm all of the following. A "no" on any line is a
signal to consolidate, improve, or SKIP — not to publish and hope:
- [ ] This page targets one intent cluster and doesn't duplicate an existing page.
- [ ] It contains information a searcher can't get from a generic "top 5 blended"
      article — real prices, real limitations, first-hand specifics.
- [ ] Every factual claim is sourced or directly verifiable.
- [ ] It admits at least one honest trade-off or "not for you" case.
- [ ] It exists to help a buyer decide, not to occupy a keyword.
