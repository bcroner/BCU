#!/usr/bin/env python3
# SPDX-License-Identifier: AGPL-3.0-or-later
"""Brian Croner's new mathematics, as a calculator for students.

  newmath.py "3H + 2H"        5H
  newmath.py "1 : 0"          H        (: divides, because / is part of a number)
  newmath.py "1/2 - 2/4"      0
  newmath.py add 5 -3         add in one's complement, built only from NAND
  newmath.py laws             which familiar laws hold, with counterexamples

The rules are those registered as v15 in BDECAD (nandmath/). A number is x/y times an order:
H is infinite, e is infinitesimal, fractions are never reduced, +0 and -0 differ, and the larger
order wins a sum. This is a small teaching model written from the rules, not the NAND circuit itself.
"""
import itertools, re, sys

NMAX, DMAX, OMAX = 2**63 - 1, 2**64 - 2, 4

class Fail(Exception):
    """The machine's FAIL: the result does not fit, or the word is not valid."""

class Part:
    __slots__ = ("neg", "x", "y", "o")
    def __init__(self, neg, x, y=1, o=0):
        if x > NMAX or not 1 <= y <= DMAX or abs(o) > OMAX: raise Fail("does not fit")
        self.neg, self.x, self.y, self.o = bool(neg), x, y, o
    def word(self): return (self.neg, self.x, self.y, self.o)
    def value(self):
        """Same value: cross-multiplied and compared, with every zero alike."""
        from fractions import Fraction
        return (0, 0) if not self.x else (Fraction(-self.x if self.neg else self.x, self.y), self.o)
    def __str__(self):
        n = str(self.x) if self.y == 1 else f"{self.x}/{self.y}"
        if self.o:
            unit = ("H" if self.o > 0 else "e") + (f"^{abs(self.o)}" if abs(self.o) > 1 else "")
            n = unit if n == "1" else (f"({n}){unit}" if self.y != 1 else n + unit)
        return ("-" if self.neg else "") + n

def zero(): return Part(False, 0)
def negate(a): return Part(not a.neg, a.x, a.y, a.o)

def add(a, b):
    if not a.x and not b.x: return zero()
    if not a.x: return b
    if not b.x: return a
    if a.o != b.o: return a if a.o > b.o else b          # the larger order wins, the smaller is dropped
    n = (-a.x if a.neg else a.x) * b.y + (-b.x if b.neg else b.x) * a.y
    r = Part(n < 0, abs(n), a.y * b.y, a.o)              # checked for fit before a zero is tidied
    return r if n else zero()

def sub(a, b): return add(a, negate(b))

def mul(a, b):
    if not a.x or not b.x: return zero()
    return Part(a.neg != b.neg, a.x * b.x, a.y * b.y, a.o + b.o)

def recip(a):
    if not a.x: return Part(a.neg, 1, 1, 1)              # 1 over +0 is H, 1 over -0 is -H
    return Part(a.neg, a.y, a.x, -a.o)

def div(a, b): return mul(a, recip(b))

# ---- built from NAND alone ----
class Gates:
    def __init__(self): self.count = 0
    def nand(self, a, b): self.count += 1; return 1 - (a & b)
    def full_add(self, a, b, c):
        n1 = self.nand(a, b); s1 = self.nand(self.nand(a, n1), self.nand(b, n1))
        n2 = self.nand(s1, c); s = self.nand(self.nand(s1, n2), self.nand(c, n2))
        return s, self.nand(n1, n2)
    def add(self, a, b):
        """One's complement: add, then add the final carry back in at the bottom."""
        c, s = 0, []
        for p, q in zip(a, b): t, c = self.full_add(p, q, c); s.append(t)
        out, c = [], c
        for p in s: t, c = self.full_add(p, 0, c); out.append(t)
        return out

def bits(n, w):
    if abs(n) >= 2 ** (w - 1): raise Fail("does not fit")
    b = [abs(n) >> i & 1 for i in range(w)]
    return [1 - k for k in b] if n < 0 else b

def number(b):
    neg = b[-1]; m = sum((1 - k if neg else k) << i for i, k in enumerate(b))
    return -m if neg else m

def is_theorem(statement, variables):
    """Proved when the opposite cannot be satisfied. Finding one case that works is not a proof."""
    return not any(not statement(*v) for v in itertools.product((0, 1), repeat=variables))

# ---- laws ----
def _try(f):
    try: return f()
    except Fail: return None

LAWS = [
    ("a + b  is  b + a", 2, lambda a, b: add(a, b), lambda a, b: add(b, a)),
    ("a x b  is  b x a", 2, lambda a, b: mul(a, b), lambda a, b: mul(b, a)),
    ("(a + b) + c  is  a + (b + c)", 3, lambda a, b, c: add(add(a, b), c), lambda a, b, c: add(a, add(b, c))),
    ("(a x b) x c  is  a x (b x c)", 3, lambda a, b, c: mul(mul(a, b), c), lambda a, b, c: mul(a, mul(b, c))),
    ("a x (b + c)  is  a x b + a x c", 3, lambda a, b, c: mul(a, add(b, c)), lambda a, b, c: add(mul(a, b), mul(a, c))),
    ("a - a  is  0", 1, lambda a: sub(a, a), lambda a: zero()),
    ("a x (1 : a)  is  1", 1, lambda a: mul(a, recip(a)), lambda a: Part(False, 1)),
    ("1 : (1 : a)  is  a", 1, lambda a: recip(recip(a)), lambda a: a),
]

def sample():
    r = [Part(False, 0), Part(True, 0)]
    for x, y in ((1, 1), (3, 1), (1, 2), (2, 4)):
        for o in (-1, 0, 1): r += [Part(False, x, y, o), Part(True, x, y, o)]
    return r

def laws():
    """Each law over a sample: (name, first counterexample by value, first by word). None means none was found."""
    out = []
    for name, n, f, g in LAWS:
        by_value = by_word = None
        for v in itertools.product(sample(), repeat=n):
            p, q = _try(lambda: f(*v)), _try(lambda: g(*v))
            if p is None or q is None: continue
            if by_value is None and p.value() != q.value(): by_value = (v, p, q)
            if by_word is None and p.word() != q.word(): by_word = (v, p, q)
        out.append((name, by_value, by_word))
    return out

def parse(t):
    m = re.fullmatch(r"(-?)(\d*)(?:/(\d+))?(?:([He])(?:\^(\d))?)?", t.replace("(", "").replace(")", ""))
    if not t or not m or not (m[2] or m[4]) or (m[3] and not m[2]): raise ValueError(f"cannot read {t!r}")
    o = int(m[5] or 1) if m[4] else 0
    return Part(m[1] == "-", int(m[2] or 1), int(m[3] or 1), -o if m[4] == "e" else o)

def calc(text):
    w = text.split()
    if len(w) == 1: return parse(w[0])
    if len(w) != 3 or w[1] not in "+-x*:": raise ValueError("write two numbers with + - x or : between them, spaced")
    return {"+": add, "-": sub, "x": mul, "*": mul, ":": div}[w[1]](parse(w[0]), parse(w[2]))

def main(a):
    if not a: print(__doc__); return 2
    try:
        if a[0] == "laws":
            show = lambda c: "holds on the sample" if c is None else f"FAILS at {', '.join(map(str, c[0]))}: {c[1]} against {c[2]}"
            for name, v, w in laws(): print(f"{name}\n    same value: {show(v)}\n    same word:  {show(w)}")
        elif a[0] == "add" and len(a) == 3:
            g = Gates(); p, q = (bits(int(k), 8) for k in a[1:]); r = g.add(p, q); s = int(a[1]) + int(a[2])
            if abs(s) > 127: raise Fail("does not fit")
            txt = lambda b: "".join(map(str, b[::-1]))
            print(f"{txt(p)} + {txt(q)} -> {txt(r)}   that is {'-0' if number(r) == 0 and r[-1] else number(r)}, using {g.count} NANDs")
        else: print(calc(" ".join(a)))
    except Fail as e: print("FAIL:", e); return 1
    except ValueError as e: print(e); return 2
    return 0

if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
