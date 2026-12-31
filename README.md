# BCU: Brian Croner University

Education from daycare to doctorate, at cost, with a rebuilt curriculum and a structured social life.

- **Lower cost.** A three-year, 120-credit bachelor's degree for about $37,600 in total, priced at what it costs to teach.
- **Founders graduate owning a business.** The entrepreneurship degree is awarded when the business is real, profitable and theirs.
- **The new leads.** New Physics, New Chemistry and New Mathematics start with the new ideas in the first term. The old account is taught as the rival to test them against.
- **Politics, economics, philosophy and history from original texts.** Rival sides speak for themselves.
- **One standard for every person.** No racism against anyone, white people included. No diversity programs, statements or offices.
- **Nobody drifts through alone.** Every student has a crew, a house, a mentor and a job.

> **Status: specification draft, version 0.1.** BCU is not open, licensed, approved or accredited, and cannot award degrees yet. See [docs/LEGAL.md](docs/LEGAL.md).

## Five levels

| Price | What it is |
|---|---|
| **$10.0K** | One room: ten founders, one teacher, 24 weeks |
| **$1.00M** | Schoolhouse: 90 children, preschool to grade 5, with founders' classes at night |
| **$100M** | Campus: daycare to bachelor's, about 960 seats |
| **$10.0B** | University: regional campuses, graduate schools, professional doctorates |
| **$1.00T** | National system |

## Read

| | |
|---|---|
| [SPEC](docs/SPEC.md) | The whole plan, and the decisions still open |
| [CURRICULUM](docs/CURRICULUM.md) | What is taught at every age, and how the reformed subjects work |
| [CATALOG](docs/CATALOG.md) | All 156 undergraduate courses |
| [ENTREPRENEURSHIP](docs/ENTREPRENEURSHIP.md) | The graduation gate |
| [SOCIAL](docs/SOCIAL.md) | Crews, houses, the week, and keeping children safe |
| [FAIRNESS](docs/FAIRNESS.md) | One standard for every person |
| [TIER-10K](docs/TIER-10K.md) | The first room, priced |
| [Founders' course](docs/courses/FOUNDERS.md) | 48 sessions, ready to teach |
| [New mathematics](docs/courses/NEW-MATH.md) | The first course in it, 28 sessions |
| [LEGAL](docs/LEGAL.md) | What the law allows at each step |

## Run

Python 3, no packages needed.

```
python3 tools/catalog.py                                  # check the catalog
python3 tools/catalog.py ENT                              # nine-term plan for a program
python3 tools/newmath.py "1 : 0"                          # calculator for the new mathematics
python3 tools/tuition.py                                  # cost per student at every stage
python3 tools/tier.py                                     # the $10.0K room and the levels above
python3 tools/graduate.py data/example-business.json founders   # does this business meet the gate?
python3 tools/houses.py learners.csv 2027                 # sort learners into crews by lot
python3 tools/fair.py "Full name" "Diversity statement"   # check a form
python3 -m unittest discover tests
```

Licensed AGPL-3.0-or-later.
