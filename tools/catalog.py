#!/usr/bin/env python3
# SPDX-License-Identifier: AGPL-3.0-or-later
"""Course catalog: check it, look up a course, or print a nine-term plan.

  catalog.py                check everything
  catalog.py ENT            nine-term plan for a program
  catalog.py ENT103         one course
  catalog.py --write        rebuild docs/CATALOG.md
"""
import os, sys
from common import ROOT, load

LOAD = {1: 4, 2: 4, 3: 4, 4: 4, 5: 4, 6: 5, 7: 5, 8: 5, 9: 5}   # courses a term: 40 in all

def plan(d, prog):
    """Term -> (fixed courses, number of free choices)."""
    moved = d["plan_changes"].get(prog, {})
    mine = [c for c in d["courses"] if c["code"][:3] in ("COR", prog) or c["code"] in moved]
    out = {}
    for t, n in LOAD.items():
        rows = [c for c in mine if moved.get(c["code"], c["term"]) == t]
        out[t] = (rows, n - len(rows))
    return out

def credits(d, prog):
    return d["credits_each"] * sum(len(r) + e for r, e in plan(d, prog).values())

def problems(d):
    """A needed course must be in the student's own plan, before or alongside the course that needs it."""
    out, codes = [], [c["code"] for c in d["courses"]]
    if len(set(codes)) != len(codes):
        out.append("duplicate course code")
    for c in d["courses"]:
        if c["status"] not in d["status_key"]:
            out.append(f"{c['code']}: unknown status {c['status']}")
        if c["status"] == "contested" and len(c.get("texts", [])) < 2:
            out.append(f"{c['code']}: contested, but has fewer than two texts")
    for p in d["programs"]:
        n = sum(x[:3] == p for x in codes)
        if n != (12 if p == "COR" else 16):
            out.append(f"{p}: {n} courses")
        if p == "COR":
            continue
        pl = plan(d, p); when = {c["code"]: t for t, (r, _) in pl.items() for c in r}
        out += [f"{p}: term {t} is over its load" for t, (_, e) in pl.items() if e < 0]
        for r, _ in pl.values():
            for c in r:
                for n in c["needs"]:
                    if n not in when:
                        out.append(f"{p}: {c['code']} needs {n}, which is not in the plan")
                    elif when[n] > when[c["code"]] or n == c["code"]:
                        out.append(f"{p}: {c['code']} (term {when[c['code']]}) needs {n} (term {when[n]})")
    return out

def markdown(d):
    o = ["# Course catalog, version 0.1", "",
         "Made by `python3 tools/catalog.py --write` from [`data/courses.json`](../data/courses.json). Edit the data, not this page.", "",
         "Every course is 3 credits. The label says how sure anyone is of what it teaches:", "", "| Label | Meaning |", "|---|---|"]
    o += [f"| {k} | {v} |" for k, v in d["status_key"].items()]
    for p, name in d["programs"].items():
        o += ["", f"## {p}: {name}", "", "| Course | Term | Label | Needs (before or alongside) | By the end you can |", "|---|---|---|---|---|"]
        rows = [c for c in d["courses"] if c["code"][:3] == p]
        o += [f"| **{c['code']}** {c['title']} | {c['term']} | {c['status']} | {', '.join(c['needs']) or 'none'} | {c['can_do']} |" for c in rows]
        texts = [c for c in rows if c.get("texts")]
        if texts:
            o += ["", "**Texts read in the original (or a full translation)**", ""]
            o += [f"- {c['code']}: {'; '.join(c['texts'])}" for c in texts]
    return "\n".join(o) + "\n"

def main(a):
    d = load("courses.json"); bad = problems(d)
    if a[:1] == ["--write"]:
        with open(os.path.join(ROOT, "docs", "CATALOG.md"), "w", encoding="utf-8") as f:
            f.write(markdown(d))
        print("wrote docs/CATALOG.md"); return bool(bad)
    if a:
        k = a[0].upper()
        if k in d["programs"] and k != "COR":
            print(f"{d['programs'][k]}: {credits(d, k)} credits in nine terms")
            for t, (rows, e) in plan(d, k).items():
                print(f"\nTerm {t}")
                for c in rows:
                    print(f"  {c['code']}  {c['title']}  [{c['status']}]")
                if e:
                    print(f"  + {e} free choice")
            return 0
        for c in d["courses"]:
            if c["code"] == k:
                for f, v in c.items():
                    print(f"{f:8s} {'; '.join(v) if isinstance(v, list) else v}")
                return 0
        print(f"no program or course called {a[0]}"); return 1
    for b in bad:
        print("PROBLEM", b)
    count = {s: sum(c["status"] == s for c in d["courses"]) for s in d["status_key"]}
    print(len(d["courses"]), "courses", count)
    for p in d["programs"]:
        if p != "COR":
            print(f"  {p} {d['programs'][p]:28s}{credits(d, p)} credits")
    print("catalog OK" if not bad else f"{len(bad)} problems")
    return bool(bad)

if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
