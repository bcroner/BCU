#!/usr/bin/env python3
# SPDX-License-Identifier: AGPL-3.0-or-later
"""What one learner costs for a year at every stage, and what the price would be at cost."""
from common import load

def year(d, s):
    a = d["assumed"]
    staff = d["wages"][s["wage"]] * a["pay_above_median"] * a["benefits_and_payroll"] * s["coverage"] / s["learners_per_staff"]
    r = {"teaching": staff, "building": s["sqft"] * a["facility_usd_sqft_year"], "AI": s["ai_usd"], "materials": s["materials_usd"]}
    direct = sum(r.values())
    r["administration"] = direct * a["admin_share"]
    r["reserve"] = (direct + r["administration"]) * a["reserve_share"]
    r["price"] = direct + r["administration"] + r["reserve"]
    return r

def by_id(d, i):
    return next(s for s in d["stages"] if s["id"] == i)

def whole(d, i):
    s = by_id(d, i)
    return year(d, s)["price"] * s["years"]

def compare(d):
    b = d["benchmarks_2026_27"]; ours = whole(d, "bachelor")
    return {"BCU, 3 years at cost": ours, **{k: v * b["years"] for k, v in b.items() if k not in ("years",)}}

def staffing_for(d, i, target):
    """Learners per staff member needed to bring a stage's yearly price down to target, or None."""
    s = dict(by_id(d, i))
    for n in range(1, 201):
        s["learners_per_staff"] = n
        if year(d, s)["price"] <= target:
            return n
    return None

def main():
    d = load("stages.json")
    print(f"{'Stage':24s}{'Years':>6s}{'Teaching':>10s}{'Building':>10s}{'Other':>8s}{'Price/yr':>10s}{'Whole stage':>13s}")
    for s in d["stages"]:
        y = year(d, s); other = y["price"] - y["teaching"] - y["building"]
        print(f"{s['name']:24s}{s['years']:6}{y['teaching']:10,.0f}{y['building']:10,.0f}{other:8,.0f}{y['price']:10,.0f}{y['price']*s['years']:13,.0f}")
    print("\nBachelor's, tuition and fees for the whole degree")
    for k, v in compare(d).items():
        print(f"  {k:34s}{v:10,.0f}")
    print("\nLearners per teacher needed to match public sticker price per year:", staffing_for(d, "bachelor", d["benchmarks_2026_27"]["public_in_state_sticker"]))

if __name__ == "__main__":
    main()
