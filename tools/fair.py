#!/usr/bin/env python3
# SPDX-License-Identifier: AGPL-3.0-or-later
"""Check an application, hiring or scholarship form for questions BCU may not ask.

  fair.py "Full name" "Date of birth" "Diversity statement"
  fair.py --file form.txt          one question per line

A clean result means no known problem word was found. A person still has to read the form.
"""
import re, sys

RULES = [
    (r"\b(race|racial|ethnic\w*|skin colou?r|ancestry|national origin|tribe)\b", "race or ancestry"),
    (r"\b(diversity|equity|inclusion|dei|privilege|antiracis\w*|anti-racis\w*|multicultural\w*)\b", "a statement of belief about identity"),
    (r"\b(religio\w*|church|faith)\b", "religion"),
    (r"\b(political|politics|party affiliation|voted?|voting)\b", "politics"),
    (r"\b(photo\w*|headshot|picture of (you|yourself))\b", "a picture, which shows race"),
    (r"\b(alumn\w*|legacy|donor|donat\w*)\b", "family connections or money"),
    (r"\b(sexual orientation|gender identity|pregnan\w*|marital)\b", "private life"),
    (r"\b(disabilit\w*|disabled|diagnos\w*|medical)\b", "health: ask what help is needed, and only after the offer"),
]

def check(question):
    return [why for pat, why in RULES if re.search(pat, question.lower())]

def main(a):
    if a[:1] == ["--file"] and len(a) == 2:
        with open(a[1], encoding="utf-8") as f:
            a = [x.strip() for x in f if x.strip()]
    if not a or a[0].startswith("-"):
        print(__doc__); return 2
    bad = 0
    for q in a:
        w = check(q); bad += bool(w)
        print(f"{'REMOVE' if w else 'ok':8s}{q}" + (f"  <- asks about {'; '.join(w)}" if w else ""))
    return 1 if bad else 0

if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
