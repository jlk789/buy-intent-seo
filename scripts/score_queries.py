#!/usr/bin/env python3
"""
score_queries.py — turn a Google Search Console query export into a ranked,
tagged, de-duplicated list of buy-intent clusters for the buy-intent-seo skill.

Dependency-free (Python 3.8+, standard library only) so it runs anywhere.

Usage:
    python score_queries.py QUERIES.csv \
        --brand "YourBrand" \
        --competitors "CompA,CompB,CompC" \
        [--out clusters.csv]

Input: a GSC Performance export "Queries" CSV. Common headers handled:
    Query / Top queries , Clicks , Impressions , CTR , Position
Only Query is strictly required; missing metrics default to 0.

Output: a CSV of clusters (representative query, family, whose-intent, combined
impressions, best position, opportunity score, and the member queries), sorted by
score. Score is a PRIORITIZER, not a decider — every cluster still goes through
the Phase 3 decision gate.
"""

import argparse
import csv
import math
import re
import sys
from difflib import SequenceMatcher

# --- Buy-intent families (order matters: first match wins) --------------------
# Patterns are matched against the lowercased query.
FAMILY_PATTERNS = [
    ("pricing",    [r"\bpricing\b", r"\bprice\b", r"\bcost\b", r"how much",
                    r"\bplans?\b", r"\bquote\b"]),
    ("vs",         [r"\bvs\b", r"\bversus\b", r"\bor\b(?=.+\b(better|vs)\b)",
                    r"\bcompare(d)?\b", r"\bcomparison\b"]),
    ("alternatives", [r"\balternatives?\b", r"alternative to", r"\bcompetitors?\b",
                      r"\bsimilar to\b", r"\blike\b(?=.*\btool)"]),
    ("trial_demo", [r"free trial", r"\btrial\b", r"\bdemo\b", r"\btry\b",
                    r"\bsign ?up\b", r"get started"]),
    ("discount",   [r"\bdiscount\b", r"\bcoupon\b", r"promo ?code", r"\bdeal\b",
                    r"\boffer\b", r"\bpromo\b"]),
    ("reviews",    [r"\breviews?\b", r"\brating\b", r"is .+ (good|worth|legit)",
                    r"\btestimonials?\b", r"\bopinions?\b"]),
    ("category",   [r"\bbest\b", r"\btop\b \d", r"\btop\b", r"software for",
                    r"tools? for", r"platforms? for"]),
]

# Intent weight: closeness to the money. Tune to taste.
INTENT_WEIGHT = {
    "pricing": 1.0,
    "vs": 1.0,
    "trial_demo": 0.95,
    "alternatives": 0.85,
    "reviews": 0.7,
    "discount": 0.6,
    "category": 0.55,
    "other": 0.3,
}

SIMILARITY_THRESHOLD = 0.82  # for clustering near-duplicate queries


def classify_family(q):
    ql = q.lower()
    for family, patterns in FAMILY_PATTERNS:
        for pat in patterns:
            if re.search(pat, ql):
                return family
    return "other"


def classify_whose_intent(q, brand, competitors):
    ql = q.lower()
    brand_hit = brand and brand.lower() in ql
    comp_hit = [c for c in competitors if c and c.lower() in ql]
    if brand_hit and comp_hit:
        return "own+competitor"
    if brand_hit:
        return "own"
    if comp_hit:
        return "competitor"
    # category roundups with neither brand named
    if classify_family(q) == "category":
        return "category"
    return "neutral"


def brand_signature(q, brand, competitors):
    """Sorted tuple of brand/competitor names present in the query (lowercased).
    Two pricing queries about the same brand share a signature and cluster; a
    'you vs A' and 'you vs B' query do NOT (different competitor in signature)."""
    ql = q.lower()
    names = [n.lower() for n in ([brand] + list(competitors)) if n]
    found = tuple(sorted({n for n in names if n in ql}))
    return found


def position_factor(pos):
    """Highest upside in the 'almost ranking' band (4-15)."""
    if pos <= 0:
        return 0.4
    if pos <= 3:
        return 0.5          # already won; less upside
    if pos <= 15:
        return 1.0          # sweet spot
    if pos <= 30:
        return 0.6
    return 0.35             # far off; needs SERP-winnability check


def opportunity(intent_w, pos, impressions):
    return round(intent_w * position_factor(pos) * math.log1p(max(impressions, 0)), 3)


def norm_header(h):
    return (h or "").strip().lower().replace("\ufeff", "")


def read_gsc(path):
    """Yield dict rows with query/clicks/impressions/ctr/position."""
    with open(path, newline="", encoding="utf-8-sig") as f:
        reader = csv.reader(f)
        rows = list(reader)
    if not rows:
        return []
    header = [norm_header(h) for h in rows[0]]

    def col(*names):
        for n in names:
            if n in header:
                return header.index(n)
        return None

    qi = col("query", "top queries", "queries", "search query")
    ci = col("clicks")
    ii = col("impressions")
    pi = col("position", "avg. position", "average position")
    if qi is None:
        sys.exit("Could not find a Query column. Headers seen: %s" % header)

    out = []
    for r in rows[1:]:
        if not r or len(r) <= qi or not r[qi].strip():
            continue
        def num(idx):
            if idx is None or idx >= len(r):
                return 0.0
            v = re.sub(r"[^0-9.\-]", "", r[idx] or "")
            try:
                return float(v) if v not in ("", "-", ".") else 0.0
            except ValueError:
                return 0.0
        out.append({
            "query": r[qi].strip(),
            "clicks": num(ci),
            "impressions": num(ii),
            "position": num(pi),
        })
    return out


def _add_member(cl, row):
    cl["members"].append(row)
    cl["impressions"] += row["impressions"]
    cl["clicks"] += row["clicks"]
    positions = [p for p in [cl["best_position"], row["position"]] if p > 0]
    cl["best_position"] = min(positions) if positions else 0


def _new_cluster(row):
    return {
        "rep": row["query"], "family": row["family"], "whose": row["whose"],
        "members": [row], "impressions": row["impressions"],
        "clicks": row["clicks"], "best_position": row["position"],
    }


def cluster(rows):
    """Cluster by (family, brand-signature). Queries about the same brand in the
    same family collapse to one asset (e.g. pricing/cost/how-much). Queries naming
    different competitors stay separate. Category/neutral queries with no brand
    named fall back to string-similarity clustering to avoid over-merging."""
    keyed = {}          # (family, signature) -> cluster, for branded queries
    unbranded = []      # similarity-clustered
    for row in sorted(rows, key=lambda x: -x["impressions"]):
        sig = row.get("signature", ())
        if sig:
            key = (row["family"], sig)
            if key in keyed:
                _add_member(keyed[key], row)
            else:
                keyed[key] = _new_cluster(row)
        else:
            placed = False
            for cl in unbranded:
                if cl["family"] != row["family"]:
                    continue
                if SequenceMatcher(None, cl["rep"].lower(),
                                   row["query"].lower()).ratio() >= SIMILARITY_THRESHOLD:
                    _add_member(cl, row)
                    placed = True
                    break
            if not placed:
                unbranded.append(_new_cluster(row))
    return list(keyed.values()) + unbranded


def main():
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("csv", help="GSC Queries export (CSV)")
    ap.add_argument("--brand", default="", help="Your brand name")
    ap.add_argument("--competitors", default="",
                    help="Comma-separated competitor names")
    ap.add_argument("--out", default="", help="Output CSV path (default: stdout)")
    args = ap.parse_args()

    competitors = [c.strip() for c in args.competitors.split(",") if c.strip()]
    rows = read_gsc(args.csv)
    if not rows:
        sys.exit("No rows parsed from %s" % args.csv)

    for row in rows:
        row["family"] = classify_family(row["query"])
        row["whose"] = classify_whose_intent(row["query"], args.brand, competitors)
        row["signature"] = brand_signature(row["query"], args.brand, competitors)

    clusters = cluster(rows)
    for cl in clusters:
        iw = INTENT_WEIGHT.get(cl["family"], 0.3)
        cl["score"] = opportunity(iw, cl["best_position"], cl["impressions"])
    clusters.sort(key=lambda c: -c["score"])

    out_rows = [[
        "score", "family", "whose_intent", "rep_query",
        "combined_impressions", "combined_clicks", "best_position",
        "member_count", "members",
    ]]
    for cl in clusters:
        out_rows.append([
            cl["score"], cl["family"], cl["whose"], cl["rep"],
            int(cl["impressions"]), int(cl["clicks"]),
            round(cl["best_position"], 1), len(cl["members"]),
            " | ".join(m["query"] for m in cl["members"]),
        ])

    if args.out:
        with open(args.out, "w", newline="", encoding="utf-8") as f:
            csv.writer(f).writerows(out_rows)
        print("Wrote %d clusters to %s" % (len(clusters), args.out))
    else:
        csv.writer(sys.stdout).writerows(out_rows)

    # Quick console summary
    from collections import Counter
    fam = Counter(c["family"] for c in clusters)
    who = Counter(c["whose"] for c in clusters)
    sys.stderr.write("\n--- summary ---\n")
    sys.stderr.write("clusters: %d  (from %d queries)\n" % (len(clusters), len(rows)))
    sys.stderr.write("by family:  %s\n" % dict(fam))
    sys.stderr.write("by intent:  %s\n" % dict(who))
    sys.stderr.write("Top 5 by score:\n")
    for cl in clusters[:5]:
        sys.stderr.write("  %5.2f  %-12s %-14s %s\n" %
                         (cl["score"], cl["family"], cl["whose"], cl["rep"]))


if __name__ == "__main__":
    main()
