#!/usr/bin/env python3
# SPDX-License-Identifier: AGPL-3.0-or-later
"""Check the $10.0K room (budget, month, break-even) and size the levels above it."""
import math
from common import load
from tuition import by_id, year

def upfront(t):
    goods = sum(p for _, p in t["goods"]); tax = goods * t["sales_tax"]; fees = sum(p for _, p in t["fees"])
    total = goods + tax + fees
    return {"goods": goods, "tax": tax, "fees": fees, "total": total, "margin": t["ceiling_usd"] - total}

def monthly(t):
    m = dict(t["monthly"]); k = t["teacher"]
    m["Teacher"] = k["hours_week"] * k["usd_hour"] * k["payroll"] * 52 / 12
    return m

def money(t):
    months = t["weeks"] * 12 / 52; run = sum(monthly(t).values()); income = t["learners"] * t["price_per_founder"]
    # Filings and launch money are spent again on every group of founders.
    per_group = sum(p for n, p in t["fees"] if "per founder" in n)
    cost = run * months + per_group
    return {"months": months, "running": run, "income": income, "cohort_cost": cost, "left": income - cost,
            "break_even_founders": math.ceil(run * months / (t["price_per_founder"] - per_group / t["learners"])),
            "months_ceiling": t["ceiling_usd"] * t["monthly_fraction"]}

def schoolhouse(l, d):
    s = l["schoolhouse"]; n = sum(s["learners"].values()); area = n * s["sqft_each"]
    yearly = sum(k * year(d, by_id(d, i))["price"] for i, k in s["learners"].items())
    r = {"fit-out": area * s["fitout_usd_sqft"], "furnishing": n * s["furnish_usd_each"], "licenses and design": s["licenses_and_design"],
         "operating reserve": yearly / 12 * s["operating_reserve_months"]}
    return {"learners": n, "sqft": area, "yearly_operating": yearly, **r, "total": sum(r.values())}

def seats(l, usd):
    c = l["campus"]; each = c["sqft_each"] * c["build_usd_sqft"] + c["furnish_usd_each"]
    return int(usd * (1 - c["land_and_reserve_share"]) / each)

def main():
    t, l, d = load("tier-10k.json"), load("levels.json"), load("stages.json")
    print("$10.0K room, upfront", {k: round(v, 2) for k, v in upfront(t).items()})
    for k, v in monthly(t).items():
        print(f"  {k:32s}{v:9,.2f}")
    for k, v in money(t).items():
        print(f"  {k:32s}{v:9,.2f}")
    print("\n$1.00M schoolhouse")
    for k, v in schoolhouse(l, d).items():
        print(f"  {k:32s}{v:12,.0f}")
    print("\nSeats the upper levels could build")
    for x in l["levels"][2:]:
        print(f"  ${x['usd']:>17,}  {seats(l, x['usd']):>12,}")

if __name__ == "__main__":
    main()
