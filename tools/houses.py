#!/usr/bin/env python3
# SPDX-License-Identifier: AGPL-3.0-or-later
"""Sort learners into crews and houses by lot.

  houses.py learners.csv 2027      the CSV has two columns, id and year

The draw knows nothing else about anyone, and refuses a file with any other column.
The same file and the same seed always give the same crews, so anyone can check the draw.
"""
import csv, random, sys

CREW, HOUSE = 8, 6   # learners in a crew, crews in a house

def draw(rows, seed):
    for r in rows:
        if set(r) != {"id", "year"}:
            raise ValueError("the draw takes id and year only, found: " + ", ".join(sorted(map(str, r))))
    if len({r["id"] for r in rows}) != len(rows):
        raise ValueError("an id appears twice")
    if not rows:
        return []
    rng = random.Random(str(seed)); years = {}
    for r in sorted(rows, key=lambda r: r["id"]):
        years.setdefault(r["year"], []).append(r["id"])
    n = max(1, -(-len(rows) // CREW)); crews = [[] for _ in range(n)]; i = 0
    # Deal like cards, one year group at a time, so every crew mixes older and newer students.
    for y in sorted(years):
        ids = years[y]; rng.shuffle(ids)
        for x in ids:
            crews[i % n].append((x, y)); i += 1
    return [{"house": k // HOUSE + 1, "crew": k + 1, "members": c} for k, c in enumerate(crews)]

def main(a):
    if len(a) != 2:
        print(__doc__); return 2
    with open(a[0], newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    try:
        for c in draw(rows, a[1]):
            print(f"House {c['house']}, crew {c['crew']}: " + ", ".join(f"{x} (year {y})" for x, y in c["members"]))
    except ValueError as e:
        print("refused:", e); return 1
    return 0

if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
