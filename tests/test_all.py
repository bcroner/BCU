# SPDX-License-Identifier: AGPL-3.0-or-later
"""Run with: python3 -m unittest discover tests"""
import copy, os, re, sys, unittest
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."); sys.path.insert(0, os.path.join(ROOT, "tools"))
import catalog, fair, graduate, houses, newmath, tier, tuition
from common import load

class Catalog(unittest.TestCase):
    def setUp(self): self.d = load("courses.json")
    def test_clean(self): self.assertEqual(catalog.problems(self.d), [])
    def test_120_credits(self):
        for p in self.d["programs"]:
            if p != "COR": self.assertEqual(catalog.credits(self.d, p), 120, p)
    def test_finds_faults(self):
        d = copy.deepcopy(self.d); d["courses"][20]["needs"] = ["ZZZ999"]; self.assertTrue(catalog.problems(d))
        d = copy.deepcopy(self.d); c = next(c for c in d["courses"] if c["status"] == "contested"); c["texts"] = c["texts"][:1]
        self.assertTrue(catalog.problems(d))
    def test_new_science_is_taught_beside_the_established(self):
        for p in ("NPH", "NCH"):
            s = [c["status"] for c in self.d["courses"] if c["code"][:3] == p]
            self.assertGreaterEqual(s.count("established"), 7, p); self.assertGreaterEqual(s.count("research"), 7, p)
    def test_nothing_that_can_hurt_someone_rests_on_research(self):
        by = {c["code"]: c for c in self.d["courses"]}
        for c in self.d["courses"]:
            if c["code"][:3] in ("AIE", "COR", "ENT"):
                self.assertNotEqual(c["status"], "research")
                for n in c["needs"]: self.assertNotEqual(by[n]["status"], "research", c["code"])
    def test_senior_work_spans_two_terms(self):
        by = {c["code"]: c["term"] for c in self.d["courses"]}
        for p in self.d["programs"]:
            if p != "COR": self.assertLess(by[p + "115"], by[p + "116"])
    def test_page_is_current(self):
        with open(os.path.join(ROOT, "docs", "CATALOG.md"), encoding="utf-8") as f:
            self.assertEqual(f.read(), catalog.markdown(self.d))

    def test_the_new_leads(self):
        for p in ("NPH", "NCH", "NMA"):
            first = [c["code"] for c in catalog.plan(self.d, p)[1][0]]; self.assertIn(p + "101", first)
            if p != "NMA":
                self.assertIn(p + "102", first)   # measuring starts the same term
                self.assertLessEqual({"NMA101", "NMA102", "NMA104"}, {c["code"] for r, _ in catalog.plan(self.d, p).values() for c in r})
                self.assertEqual(next(c for c in self.d["courses"] if c["code"] == p + "101")["status"], "research")

class NewMath(unittest.TestCase):
    def test_hand_worked_from_the_v15_rules(self):
        for q, a in {"3H + 2H": "5H", "H + 3": "H", "3 + e": "3", "e + e^2": "e", "1/2H + 1/3H": "(5/6)H", "1/2 - 1/2": "0", "H^2 + H^2": "2H^2",
                     "1/2H x 1/3e": "1/6", "H x H": "H^2", "1 : 2H": "(1/2)e", "1 : 1/2H": "2e", "1 : 0": "H", "1 : -0": "-H", "1/5 + 1/5": "10/25"}.items():
            self.assertEqual(str(newmath.calc(q)), a, q)
    def test_fail(self):
        for q in ("H^4 x H", "9223372036854775807 + 1", "1/4294967296 + 1/4294967296"):
            with self.assertRaises(newmath.Fail): newmath.calc(q)
    def test_nand_adder_every_8_bit_pair(self):
        for a in range(-127, 128):
            for b in range(-127, 128):
                if abs(a + b) <= 127: self.assertEqual(newmath.number(newmath.Gates().add(newmath.bits(a, 8), newmath.bits(b, 8))), a + b)
    def test_grouping_matters(self):
        H, m, t = newmath.parse("H"), newmath.parse("-H"), newmath.parse("3"); add = newmath.add
        self.assertEqual((str(add(add(H, m), t)), str(add(H, add(m, t)))), ("3", "0"))
    def test_laws_match_the_course_table(self):
        self.assertEqual([(v is None, w is None) for _, v, w in newmath.laws()],
                         [(1, 1), (1, 1), (0, 0), (1, 1), (1, 0), (1, 1), (0, 0), (0, 0)])
        self.assertEqual(len(newmath.sample()), 26)
        for a in newmath.sample():
            if a.x:
                self.assertEqual(newmath.mul(a, newmath.recip(a)).value(), (1, 0)); self.assertEqual(newmath.recip(newmath.recip(a)).word(), a.word())
    def test_proof_needs_every_case(self):
        n = lambda a, b: 1 - (a & b)
        self.assertTrue(newmath.is_theorem(lambda a, b: n(n(a, a), n(b, b)) == (a | b), 2)); self.assertFalse(newmath.is_theorem(lambda a, b: a == b, 2))

class Stages(unittest.TestCase):
    def setUp(self): self.d = load("stages.json")
    def test_child_care_ratios(self):
        for s in self.d["stages"]:
            if "legal_max" in s: self.assertLessEqual(s["learners_per_staff"], s["legal_max"])
    def test_school_subjects(self):
        for b, need in self.d["school_required"].items():
            for x in need: self.assertGreater(self.d["school_week_hours"][b][x], 0, (b, x))
            self.assertGreaterEqual(self.d["school_week_hours"][b]["Physical education"], self.d["pe_min_hours_week"])
    def test_price_adds_up(self):
        for s in self.d["stages"]:
            y = tuition.year(self.d, s); self.assertAlmostEqual(y["price"], sum(v for k, v in y.items() if k != "price"))
    def test_bachelor_below_public_sticker(self):
        c = tuition.compare(self.d); self.assertLess(c["BCU, 3 years at cost"], c["public_in_state_sticker"])

class Levels(unittest.TestCase):
    def test_room(self):
        t = load("tier-10k.json"); m = tier.money(t)
        self.assertGreaterEqual(tier.upfront(t)["margin"], 0); self.assertLessEqual(m["running"], m["months_ceiling"])
        self.assertGreaterEqual(m["left"], 0); self.assertLessEqual(m["break_even_founders"], t["learners"])
        self.assertLessEqual(t["price_per_founder"], t["exempt_limit"])
    def test_break_even(self):
        t = load("tier-10k.json"); n = tier.money(t)["break_even_founders"]
        def left(k):
            u = dict(t); run = tier.money(t)
            per = sum(p for name, p in t["fees"] if "per founder" in name) / t["learners"]
            return k * (t["price_per_founder"] - per) - run["running"] * run["months"]
        self.assertGreaterEqual(left(n), 0); self.assertLess(left(n - 1), 0)
    def test_schoolhouse(self): self.assertLessEqual(tier.schoolhouse(load("levels.json"), load("stages.json"))["total"], 1e6)

class Gate(unittest.TestCase):
    def setUp(self): self.b = load("example-business.json"); self.g = load("gate.json")["gates"]["founders"]
    def ok(self, b): return all(x for _, x, _ in graduate.check(b, self.g, 16.9))
    def test_example_is_just_short(self): self.assertEqual([l for l, x, _ in graduate.check(self.b, self.g, 16.9) if not x], ["Owner's income averages $500 a month"])
    def test_passes_with_a_little_more(self):
        self.b["months"][2]["sales"]["cust-e"] += 100; self.assertTrue(self.ok(self.b))
        self.b["registered"] = "pending"; self.assertFalse(self.ok(self.b))
    def test_related_sales_never_help(self):
        self.b["months"][2]["related_sales"] = 1e6; self.assertFalse(self.ok(self.b))
    def test_empty(self): self.b["months"] = []; self.assertFalse(self.ok(self.b))

class Fair(unittest.TestCase):
    def test_blocks(self):
        for q in ("What is your race?", "Diversity statement", "Upload a photograph", "Parent an alumnus?", "Your religion"): self.assertTrue(fair.check(q), q)
    def test_allows(self):
        for q in ("Full name", "Date of birth", "A thing you built", "Can you trace a circuit?", "Embrace a hard problem"): self.assertFalse(fair.check(q), q)
    def test_draw(self):
        rows = [{"id": f"s{i}", "year": str(i % 3 + 1)} for i in range(50)]; a = houses.draw(rows, 7)
        self.assertEqual(a, houses.draw(rows[::-1], 7)); self.assertEqual(sum(len(c["members"]) for c in a), 50)
        self.assertLessEqual(max(len(c["members"]) for c in a), houses.CREW)
        for c in a: self.assertEqual(len({y for _, y in c["members"]}), 3)
    def test_draw_refuses_race(self):
        with self.assertRaises(ValueError): houses.draw([{"id": "a", "year": "1", "race": "x"}], 1)

class Docs(unittest.TestCase):
    def test_local_links(self):
        for base, _, files in os.walk(ROOT):
            if ".git" in base.split(os.sep): continue
            for f in files:
                if f.endswith(".md"):
                    with open(os.path.join(base, f), encoding="utf-8") as h: text = h.read()
                    for u in re.findall(r"\]\(([^)#\s]+)", text):
                        if not u.startswith("http"): self.assertTrue(os.path.exists(os.path.join(base, u)), (f, u))

if __name__ == "__main__":
    unittest.main()
