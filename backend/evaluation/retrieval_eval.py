"""Retrieval hit-rate check: does a correct manual section land in the top 3?

Run:  docker compose run --rm backend python -m evaluation.retrieval_eval

A case with an empty "acceptable" list has no correct section. It is printed for
inspection and left out of the hit rate. Errors are counted separately from misses.
"""
import json
import os
import sys
from pathlib import Path

import psycopg2

from tools.search_manual import search_manual

CASES_FILE = Path(__file__).parent / "retrieval_cases.json"


def load_catalog():
    """Return {product name: (product_id, set of indexed headings)}."""
    conn = psycopg2.connect(os.getenv("DATABASE_URL"))
    try:
        with conn.cursor() as cur:
            cur.execute(
                "SELECT p.name, p.product_id, m.heading "
                "FROM products p LEFT JOIN manual_sections m USING (product_id)"
            )
            rows = cur.fetchall()
    finally:
        conn.close()
    catalog = {}
    for name, product_id, heading in rows:
        _, headings = catalog.setdefault(name, (product_id, set()))
        if heading:
            headings.add(heading)
    return catalog


def main():
    cases = json.loads(CASES_FILE.read_text(encoding="utf-8"))
    catalog = load_catalog()

    # A mistyped label would silently count as a miss, so check labels first.
    for case in cases:
        if case["product"] not in catalog:
            sys.exit(f"case {case['id']}: unknown product {case['product']!r}")
        unknown = set(case["acceptable"]) - catalog[case["product"]][1]
        if unknown:
            sys.exit(f"case {case['id']}: headings not indexed for {case['product']}: {sorted(unknown)}")

    hits = misses = errors = no_answer = 0
    for case in cases:
        product_id = catalog[case["product"]][0]
        try:
            got = [r["heading"] for r in search_manual(case["question"], product_id)]
        except Exception as e:  # an API or DB failure is not a retrieval miss
            errors += 1
            print(f"ERROR  #{case['id']} {case['question']}")
            print(f"       {type(e).__name__}: {e}")
            continue

        if not case["acceptable"]:
            status = "n/a"
            no_answer += 1
        elif any(h in case["acceptable"] for h in got):
            status = "HIT"
            hits += 1
        else:
            status = "MISS"
            misses += 1

        print(f"{status:<6} #{case['id']} {case['question']}")
        print(f"       top 3: {got}")
        if case["acceptable"]:
            print(f"       wanted any of: {case['acceptable']}")

    answerable = hits + misses
    rate = f"{hits / answerable:.0%}" if answerable else "n/a"
    print()
    print(f"Hit rate: {hits}/{answerable} ({rate}). Misses: {misses}. Errors: {errors} (not counted as misses).")
    print(f"No-answer questions shown for inspection only: {no_answer}.")
    if errors:
        sys.exit(1)


if __name__ == "__main__":
    main()
