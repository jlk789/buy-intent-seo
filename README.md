# buy-intent-seo

**A Claude skill that plans and builds bottom-of-funnel SEO around buying decisions — and decides when *not* to publish.**

Most "programmatic SEO" is a volume play: pick a high-traffic keyword, generate ~2,000 words, publish, repeat until the calendar looks busy. Since Google's March 2026 core and spam updates, that pattern isn't just low-converting — it's a liability. Scaled, thin content now drags down the domains that produce it.

This skill does the opposite. It targets the handful of searches closest to a purchase, builds **one strong, evidence-backed asset per decision**, and treats *"publish nothing — earn a placement instead"* as a first-class outcome.

---

## The thesis

The money isn't in high-volume informational keywords. It's in the queries a buyer runs when they're deciding:

- `[product] alternatives`
- `[product] vs [competitor]`
- `[product] pricing`
- `[product] reviews`
- `[product] free trial`

…and the long-tail variants of each. The job isn't to cover every keyword. It's to put the **right asset on the right decision** — and to recognize the decisions where the right move is not a page at all.

## The research behind it

The routing logic is grounded in an analysis of **1,000 buy-intent queries**, looking at what actually ranks:

- On **alternatives** queries, ~84% of winners rank *outside* the named brand's own domain — often on a median of ~3 backlinks.
- On **"X vs Y"**, ~71% of winners are one of the two named brands (authority isn't the barrier; the right page is).
- **Pricing** and **cost** queries rank the same page ~92% of the time — build one strong page, not three weak ones.
- Two-thirds of winning **review** pages aren't on the product's own site — you need outside proof.
- On **free-trial** pages, ~89% of winners put the primary CTA above the fold (a conversion rule, not a ranking signal).

The through-line: you don't need a huge domain. You need the right page for each decision — and the judgment to know when a page can't win.

## How it works — six phases

1. **Learn** — load a per-site business profile: ICP, real prices, competitors, and honest weaknesses.
2. **Harvest** — pull Search Console (or generate a buy-intent query matrix), tag every query by *family* and *whose-intent*, and cluster.
3. **Decide** — route each cluster to **BUILD / EARN / DEFEND / SKIP**.
4. **Build** — produce the asset on real evidence only — prices, screenshots, honest limitations. Never fabricate.
5. **Register** — publish or emit CMS-ready MDX, and log it in a tracking ledger.
6. **Measure** — Google's AI surfaces via the GSC Generative AI report; everything else (ChatGPT, Perplexity, etc.) via a Claude-run prompt panel.

## The decision engine

The core of the skill is a decision tree that weighs *whose intent* a query serves against *what the live SERP actually rewards*, and routes every cluster to one of four outcomes:

| Route | Meaning |
|---|---|
| **BUILD** | An on-domain page can win. Build it, on real evidence. |
| **EARN** | The SERP is owned by third parties — get into the listicles and review platforms that rank, instead of publishing. |
| **DEFEND** | Low-priority own-brand page for narrative control (e.g. "[your brand] alternatives"). |
| **SKIP** | Publish nothing — unwinnable, already covered, or no honest evidence. |

### Validated across two categories

The decision logic was pressure-tested by reading **live SERPs** across two deliberately contrasting categories, and it surfaced a refinement now built into the tree: **category SERP density.**

- In a **low-affiliate-density** category (enterprise FP&A software), brands win their own commercial SERPs — a "[brand] vs [rival]" query returned *both* brands' own pages at #1 and #2.
- In an **affiliate-dense** category (home-services field software), intermediaries lock the SERP — the same shape of query returned *zero* brand-owned results in the top 10.

Same query family, opposite outcome, explained entirely by category density. The refinement is **family-specific**: it governs the contested-commercial families (`vs`, `best-X`), while `pricing`, `reviews`, and own-`alternatives` are driven by forces that hold regardless of category. That distinction — tested, not asserted — is what keeps the tree from misrouting a confident BUILD into a SERP no brand can rank in.

## What's inside

```
buy-intent-seo/
├── SKILL.md                      # entry point + pipeline
├── references/
│   ├── decision-tree.md          # BUILD / EARN / DEFEND / SKIP + category density
│   ├── query-harvesting.md       # sourcing, scoring, clustering
│   ├── asset-playbooks.md        # how to build each asset type well
│   ├── evidence-and-honesty.md   # evidence standards + the honesty gate
│   └── ai-visibility.md          # GSC gen-AI report + the prompt-panel method
├── assets/
│   ├── business-profile.template.md
│   ├── tracking-ledger.template.md
│   ├── page-templates.md         # MDX-friendly skeletons per asset type
│   └── ai-panel-prompts.md
└── scripts/
    └── score_queries.py          # tag / score / cluster a GSC export (stdlib only)
```

## Install

Drop the folder into your Claude skills directory, or install the packaged `.skill` file. Then copy `assets/business-profile.template.md` into your project and fill it in once per site — everything downstream reads from that profile, which is what makes the skill portable across businesses.

## Use

Point the skill at a buy-intent question ("should we build a `[competitor] alternatives` page?") or a Search Console export, and it runs the pipeline. The scoring helper tags, scores, and clusters a GSC Queries CSV with no third-party dependencies:

```bash
python scripts/score_queries.py queries.csv \
  --brand "YourBrand" \
  --competitors "CompA,CompB,CompC" \
  --out clusters.csv
```

---

## Author

Built by **James Kupka** — B2B SaaS web strategy, positioning, and technical SEO.
[linkedin.com/in/jameskupka](https://www.linkedin.com/in/jameskupka)

The skill encodes a method; the judgment behind each routing call, the live-SERP validation, and done-for-you execution are where it earns its keep in practice.
