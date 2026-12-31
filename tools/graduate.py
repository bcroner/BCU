#!/usr/bin/env python3
# SPDX-License-Identifier: AGPL-3.0-or-later
"""Does this business meet the graduation gate?

  graduate.py data/example-business.json founders
  graduate.py mybusiness.json bachelor --wage 17.40

Sales to relatives, classmates or BCU go under related_sales. They are never counted.
"""
import argparse, json, sys
from common import load

YES = [("registered", "Business is registered"), ("licenses_checked", "Licenses checked and held"), ("own_bank_account", "Own bank account"),
       ("books_checked_by_outsider", "Books checked by an outsider"), ("taxes_set_aside", "Taxes set aside")]

def target_income(g, wage):
    return g["owner_income_usd_month"] if "owner_income_usd_month" in g else g["owner_income_hours_month"] * wage

def check(b, g, wage):
    """The latest months count, and each of them must stand on its own feet."""
    last = b["months"][-g["months"]:]
    # The owner's income is their share of what is left after costs, from unrelated customers only.
    profit = [sum(m["sales"].values()) - m["costs"] for m in last]
    income = [p * b["ownership"] for p in profit]
    tot = {}
    for m in last:
        for c, v in m["sales"].items():
            tot[c] = tot.get(c, 0) + v
    paid = {c: v for c, v in tot.items() if v > 0}; sales = sum(paid.values())
    top = max(paid.values()) / sales if sales else 1.0
    mean = sum(income) / len(income) if income else 0.0
    need = target_income(g, wage)
    r = [(f"At least {g['months']} months of books", len(last) >= g["months"], f"{len(last)}"),
         ("Profit in every one of those months", bool(profit) and min(profit) > 0, f"lowest ${min(profit, default=0):,.0f}"),
         (f"Owner's income averages ${need:,.0f} a month", mean >= need, f"${mean:,.0f}"),
         (f"At least {g['customers']} unrelated paying customers", len(paid) >= g["customers"], f"{len(paid)}"),
         (f"No customer above {g['top_customer_share']:.0%} of sales", top <= g["top_customer_share"], f"{top:.0%}"),
         (f"Graduate owns at least {g['ownership']:.0%}", b["ownership"] >= g["ownership"], f"{b['ownership']:.0%}")]
    return r + [(label, b.get(k) is True, "yes" if b.get(k) is True else "no") for k, label in YES]

def main(argv=None):
    cfg = load("gate.json")
    p = argparse.ArgumentParser(); p.add_argument("file"); p.add_argument("gate", choices=list(cfg["gates"]))
    p.add_argument("--wage", type=float, default=cfg["minimum_wage_usd_hour"])
    a = p.parse_args(argv)
    with open(a.file, encoding="utf-8") as f:
        rows = check(json.load(f), cfg["gates"][a.gate], a.wage)
    for label, ok, got in rows:
        print(f"{'PASS' if ok else 'NOT YET':8s}{label:52s}{got}")
    done = all(ok for _, ok, _ in rows)
    print("\nMeets the gate" if done else "\nNot yet. Keep the business going and check again next month")
    return 0 if done else 1

if __name__ == "__main__":
    sys.exit(main())
