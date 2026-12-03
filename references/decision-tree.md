# Decision Tree — BUILD / EARN / DEFEND / SKIP

This is the heart of the skill. Run it on every query **cluster** (not every
query — clusters are formed in Phase 2). The output is exactly one route plus a
one-line reason, recorded in the tracking ledger.

The mindset: you are looking for reasons **not** to publish. A page is expensive
(to build, to maintain, and — since March 2026 — to your whole domain's standing
if it's thin). It has to survive four gates to earn a BUILD.

## The four questions, in order

### Q1. Whose intent is this, and what does the SERP actually reward?

Look at who wins the current SERP, not who *could* win it. Use the whose-intent
tag from Phase 2.

| Whose-intent | Family | Who tends to win the SERP | Default route |
|---|---|---|---|
| `competitor` | alternatives | Third-party listicles, G2/Capterra, competitors' own comparison pages. Median winner has few backlinks (~3) and is **off** the named brand's domain (~84%). | **EARN** first; BUILD a targeted page only if the SERP shows on-domain challengers winning |
| `own` (you) vs a rival | vs | **Density-dependent** (see next section). In low-affiliate categories one of the two named brands usually wins (~71%) and you're one of them; in affiliate-dense categories intermediaries can lock the whole SERP. | **BUILD** if brands win the live SERP; **BUILD + EARN** if it's intermediary-locked |
| `competitor` vs `competitor` (neither is you) | vs | The two named brands + neutral roundups; sometimes 3-way "A vs B vs you" pages | **SKIP** — not your decision; a marginal **EARN** if a 3-way roundup can include you |
| any | pricing / cost | The vendor's own pricing page usually wins its own name, but third-party "what it really costs" pages crowd in — worst when pricing is quote-only | **BUILD** one pricing asset (consolidate cost/how-much) |
| any | reviews | Third-party review platforms win ~2/3 of the time | **EARN** (review velocity) + light on-site proof hub |
| `own` (you) | alternatives | Listicles and review sites, rarely your own domain | **DEFEND** (low priority) |
| `category` | "best X tools" | **Density-dependent** (see next section). Locked by high-DA horizontal publishers in some categories; won by vendors' own inclusive listicles in others. | **EARN** if publisher-locked; **BUILD + EARN** (an honest inclusive listicle) if vendors rank their own |
| any | trial / demo | Conversion-built vendor landing pages | **BUILD** as a CRO asset (above-fold CTA — see note) |
| any | discount / coupon | Coupon/affiliate aggregators; often junk intent | usually **SKIP** unless you run a real program |

Note on trial/demo CTA placement: putting the CTA above the fold is a
**conversion** rule, not a ranking signal. Winners have it there because they're
conversion-optimized, not because Google ranks above-fold CTAs higher. Apply it,
but don't treat it as SEO leverage.

If Q1's default is EARN/DEFEND/SKIP and nothing below overrides it, route there.
If Q1 points to BUILD, it still has to pass Q2–Q4.

#### Category SERP density — apply to `vs` and `best-X` clusters only

Before trusting the family default for a **vs** or **best-X (category)** cluster,
read how the category as a whole splits between brand-owned and intermediary-owned
pages. This one factor can flip the route, and it is **family-specific** — it
governs the contested-commercial families and nothing else.

- **Low-affiliate-density categories** (considered/enterprise purchases with a thin
  affiliate economy — e.g. FP&A): brands win their own commercial SERPs. "[You] vs
  [rival]" is typically won by the two brands' own pages; "best [category]" is won
  by vendors' own inclusive listicles. → **BUILD is viable and often easy.**
- **Affiliate-dense categories** (high-volume SMB spaces with a thick
  affiliate/comparison economy — e.g. home-services field software): intermediaries
  colonize the commercial SERPs and shut brands out. "[Brand A] vs [Brand B]" can be
  100% third-party; "best [category]" is locked by high-DA publishers. → **the
  on-domain page is hard to rank; pair BUILD with EARN, or lead with EARN.**

**Read density in one pass:** look at the live SERP for one representative **vs**
term in the category. If the two named brands own the top slots, it's low-density —
trust the brand-win defaults across vs/best-X. If neither brand appears and it's all
comparison sites, it's affiliate-dense — discount the brand-win defaults and weight
EARN.

**Apply this only to `vs` and `best-X`.** The other families are governed by forces
that don't care about category density (confirmed across two contrasting categories):
- **pricing** → third-party pricing-intel pages crowd the SERP regardless, and worst
  when pricing is quote-only: the vacuum gets filled by "what it really costs" and
  "hidden fees" pages that define your cost narrative for you. Still **BUILD** your
  own (publish the real TCO / pricing model to reclaim the narrative), but expect
  company.
- **reviews** → review platforms own it regardless. **EARN**.
- **own-alternatives** → off-domain regardless (Google rarely ranks your page for
  your own "alternatives"). **DEFEND**, low priority.

*Evidence:* tested on field-service SaaS (affiliate-dense: a "[brand] vs [brand]"
term returned zero brand-owned results in the top 10) against FP&A (low-density: a
"[brand] vs [rival]" term returned both brands' own pages at #1 and #2). The
family splits above held in both categories.

### Q2. Can an on-domain page realistically win here?

Look at the current top 5 results and ask honestly:
- Are they mostly the user's-class of site (vendor pages, real product content),
  or are they third-party-locked (G2, affiliate listicles, Reddit)?
- What's the backlink reality? For `alternatives` and `vs`, winners often have
  very few backlinks (median ~2–3), which means authority isn't the barrier —
  **relevance and evidence are**. That's good news: you don't need a huge domain,
  you need the right page. But if the SERP is third-party-locked, no on-domain
  page wins regardless of quality → **EARN**.
- For **vs** and **best-X** clusters, this "is it third-party-locked?" question is
  answered by the category-density read above: affiliate-dense ⇒ treat as locked
  (BUILD + EARN); low-density ⇒ an on-domain page can win (BUILD).

### Q3. Does this duplicate something we already have? (Dedup gate)

Search the site (and the ledger) for an existing page targeting the same intent.
If one exists:
- Improve/consolidate the existing page instead of publishing a new one.
- Publishing a second page for the same intent splits signals AND adds to your
  scaled-content surface area. → **SKIP** (fold into existing).

This gate is why pricing + cost + "how much" collapse to one page.

### Q4. Do we have honest evidence — and is the honest answer flattering enough to bother?

- If building the asset honestly would require prices you can't verify, a
  screenshot you don't have, or a claim you can't substantiate → **SKIP** until
  you can, or **EARN** instead. Never fabricate to fill the template.
- If the honest comparison shows a competitor is genuinely better for this exact
  segment, don't publish a page that pretends otherwise. Either **SKIP** this
  segment, or build the page and **win on the segment where you're actually
  better** (reframe the cluster). Honesty here is not just ethics — a comparison
  that admits where you lose is the one buyers and LLMs trust.

## Route definitions

**BUILD [asset type]** — proceed to Phase 4. Record: asset type, target cluster,
whose-intent, why it can win.

**EARN** — no page. Produce an *earn plan* instead:
- Identify the specific third-party pages already ranking for the cluster
  (listicles, roundups, review platforms).
- For listicles: outreach angle to be included/updated, with the honest,
  evidence-backed pitch (real differentiator + real limitation).
- For reviews: a review-velocity plan (which platform, how to ask, cadence) — not
  fake reviews, ever.
- For AI recommendation: because AI inclusion tracks citation frequency across
  sources, the earn plan doubles as GEO work. Log it in the ledger as an EARN row
  with the target sources.

**DEFEND** — a low-priority own-brand page (e.g. "[your brand] alternatives")
whose job is narrative control for people already leaving: acknowledge the
alternatives honestly, then make the strongest fair case to stay, and route the
still-leaving to your best-fit use case. Don't over-invest; you often won't rank
on your own domain anyway.

**SKIP** — record the reason. SKIPs are data: a cluster full of SKIPs for one
competitor might mean you're not a real alternative to them yet, which is a
product/positioning signal, not just an SEO one.

## Worked mini-examples

- `"[direct competitor] alternatives"`, SERP is 4 listicles + G2 → **EARN** (get
  into the 4 listicles; drive G2 velocity). Not a page.
- `"[your brand] vs [direct competitor]"`, SERP shows both brands' own pages
  (low-density category) → **BUILD** comparison, lead with the segment where you
  genuinely win, admit the segment where they do.
- `"[your brand] vs [direct competitor]"`, SERP is all third-party comparison
  sites and neither brand appears (affiliate-dense category) → **BUILD + EARN**:
  own the branded intent, but the ranking win comes from getting into the
  comparison sites that actually rank.
- `"[your brand] pricing"` and `"[your brand] cost"` and `"how much is [your
  brand]"` → one **BUILD** (pricing), real current prices, cited.
- `"[your brand] pricing"` where you **publish no price** → third parties already
  define your cost ("from $X/year", "hidden fees") → **BUILD** a real TCO /
  pricing-model page to reclaim the narrative.
- `"best [category]"`, SERP is vendors' own inclusive listicles (low-density) →
  **BUILD** an honest inclusive listicle that includes you fairly, **+ EARN** into
  the others. If instead it's locked by high-DA publishers (affiliate-dense) →
  **EARN** only.
- `"[competitor A] vs [competitor B]"`, you're neither → **SKIP** (or EARN a
  mention if a 3-way "A vs B vs you" roundup can include you).
- `"[your brand] alternatives"` → **DEFEND**, low priority.
- `"[your brand] coupon"`, no discount program exists → **SKIP**.
