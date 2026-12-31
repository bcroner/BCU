# BCU specification, version 0.1

**Status: draft.** Text marked **[proposed]** is a suggestion that needs the owner's yes or no.

## 1. Rules at every level

| Rule | Meaning |
|---|---|
| The new leads | New Physics, New Chemistry and New Mathematics open with the new ideas. The old account is taught as the rival they are tested against |
| Price at cost **[proposed]** | The published price is what teaching costs, plus 5% reserve. The worksheet is public |
| Mastery, not seat time **[proposed]** | A student moves on by showing the skill. Anyone may retake a test after more work |
| Every claim is labeled **[proposed]** | Each course says whether its content is established, BCU's own research, contested, or practice |
| One standard | The same rules for every person ([FAIRNESS](FAIRNESS.md)) |
| Safety follows established practice **[proposed]** | Medicine, engineering, food and laboratory safety use licensed, tested practice, never an unconfirmed model |
| AI assists, people decide **[proposed]** | AI tutors, drafts and drills. People grade final work, admit, discipline and care for children |
| Publish the results **[proposed]** | How many started, finished, earned and failed, every year |

## 2. Stages

| Stage | Ages | Years | Price a year at cost |
|---|---|---|---|
| Infants | 0 to 18 months | 1.5 | $26,261 |
| Toddlers | 18 to 36 months | 1.5 | $18,715 |
| Preschool | 3 to 5 | 2 | $12,678 |
| Grades K to 2 | 5 to 8 | 3 | $11,615 |
| Grades 3 to 5 | 8 to 11 | 3 | $10,776 |
| Grades 6 to 8 | 11 to 14 | 3 | $12,291 |
| Grades 9 to 12 | 14 to 18 | 4 | $12,919 |
| Bachelor's | 18 and up | 3 | $12,533 |
| Master's | | 1 | $18,437 |
| PhD, after the master's | | 3 | $39,409 |
| Professional doctorate | | 3 to 4 | $42,389 |

These are costs, not final prices. They come from [`data/stages.json`](../data/stages.json) and `python3 tools/tuition.py`. Teachers are paid 10% above the national median, plus 30% for benefits and payroll. Building, AI, materials and staffing figures are planning assumptions, not quotes. Room and board are not included.

## 3. Is it really cheaper?

Tuition and fees for a whole bachelor's degree, at [2026-27 prices](https://www.insidehighered.com/node/223046):

| | Whole degree |
|---|---|
| **BCU, three years at cost** | **$37,598** |
| Public university, in-state, published price | $49,160 |
| Public university, out-of-state, published price | $130,920 |
| Private nonprofit, [published price](https://www.nasfaa.org/news-item/40313/What_Students_Actually_Paid_to_Attend_College_in_2026-27) | $185,400 |
| Private nonprofit, average after grants | $69,120 |
| Public in-state, average after grants | $7,680 |

**BCU beats every published price and the private price after grants. It does not beat a public university for a student who gets large grants.** Those students should be told so.

Where the saving comes from:

1. **Three years instead of four.** Same 120 credits, three 14-week terms a year, no long summer.
2. **Nothing hidden in the price.** No stadiums, no large administration (held to 15% of direct cost).
3. **Crews and AI tutors** do the drilling, so teachers spend their hours on discussion, labs and grading.

**The price depends on 18 students per teacher.** Full classes keep it down; half-empty ones would break it.

**Infant care cannot be made cheap by better teaching.** California allows [four infants per adult](https://mybrightwheel.com/licensing-requirements/california/california-childcare-center-licensing-requirements/), so wages set the price. **[Proposed]** Older stages do not subsidize it silently: any discount is shown as a line in the budget.

## 4. The five levels

| Level | Upfront | Monthly ceiling | What it is |
|---|---|---|---|
| 1 | $10.0K | $3,333 | One room, ten founders ([TIER-10K](TIER-10K.md)) |
| 2 | $1.00M | $333,333 | Schoolhouse |
| 3 | $100M | $33.3M | Campus, about 960 seats |
| 4 | $10.0B | $3.33B | University, about 96,000 seats |
| 5 | $1.00T | $333B | National system, about 9.6 million seats |

The monthly ceiling is one third of upfront, as in the sibling projects. **[Proposed]** Treat it as a cap only. From level 2 up it is far more than tuition could ever cover.

### Level 2: $1.00M schoolhouse

| Budget | |
|---|---|
| Fit-out of a leased 8,100 sq ft building at $60 | $486,000 |
| Furniture and equipment, $1,000 a child | $90,000 |
| Licenses, design and inspections | $60,000 |
| Three months of operating cost | $264,270 |
| **Total** | **$900,270** |

Ninety children: 30 preschool, 36 in K to 2, 24 in grades 3 to 5. It costs about $1.06M a year to run, or $11,700 a child. Founders' classes use the building at night. No infants at this level: the staffing cost is too high for a first school.

### Level 3: $100M campus

Everything from daycare to bachelor's on one site, at 120 sq ft a seat and $600 a square foot, keeping a quarter back for land and reserve. California allows an unaccredited school only two degree programs at first, so it opens with **Entrepreneurship and AI-Assisted Engineering [proposed]**.

### Level 4: $10.0B university

All nine bachelor's programs, master's, PhD and the professional doctorates, each opened when its accreditor allows. A precision-measurement laboratory lets outside teams check BCU's own science.

### Level 5: $1.00T national system

A campus within reach of most families, built by [BriansTrades](https://github.com/bcroner/BriansTrades). Teachers, not money, are the limit: 9.6 million students need over half a million of them.

## 5. Programs

- **Bachelor's (9):** New Physics, New Chemistry, New Mathematics, AI-Assisted Engineering, Entrepreneurship, Politics, Economics, Philosophy, History. Each is 40 courses: 12 shared, 16 in the subject, 12 supporting or free choice.
- **Master's:** 10 courses in three terms, ending in a public defense.
- **PhD:** three more years with four public gates.
- **Professional doctorates (5):** medicine, law, engineering, enterprise, teaching.

Graduate plans are in [`data/graduate.json`](../data/graduate.json).

## 6. Paying for it

1. **No BCU debt [proposed].** BCU does not lend to students or sell their debt.
2. **Pay by the term, leave at any time.** The unused part comes back.
3. **Work inside [proposed].** Paid campus jobs in kitchens, workshops and offices, at normal wages.
4. **Graduates may give, never must [proposed].** BCU takes no share of a graduate's business or income, and gifts are not tax-deductible.
5. **PhD students are paid for teaching and research [proposed].** The cost above is what a sponsor or grant must cover.

## 7. Connections

| Project | Use |
|---|---|
| [BDECAD](https://github.com/bcroner/BDECAD) | The atoms-as-stars model and its record of tests; the rules of the new mathematics |
| [EverythingEquationApp](https://github.com/bcroner/EverythingEquationApp) | The NAND theorem table, in New Mathematics |
| [getfactors](https://github.com/bcroner/getfactors) | The 3SAT method, in New Mathematics |
| [RZNAI_AGI](https://github.com/bcroner/RZNAI_AGI) | Integer neural networks in New Mathematics |
| [BriansRISCV](https://github.com/bcroner/BriansRISCV) | The core students put on a board in Engineering |
| [BriansTrades](https://github.com/bcroner/BriansTrades) | Making and repair; a first business in a trailer |
| [SophiesBakeries](https://github.com/bcroner/SophiesBakeries) | Kitchens, and the flavor chemistry course |
| [BriansHealthcareStuff](https://github.com/bcroner/BriansHealthcareStuff) | Clinics for the medical program |

## 8. Decisions needed

**Settled 31 December 2026:** the new physics, chemistry and mathematics lead, from the first term. BCU is a business, not a charity: nothing paid to it is a tax-deductible donation.

**Working choices, to revisit with evidence:** Entrepreneurship and AI-Assisted Engineering as the first two degrees; a graduation gate of 12 straight months of profit.

Still open:

1. **First location.** Costs and law here assume California.
2. **Religion:** taught as a subject, with no sponsored worship **[proposed]**?

## 9. Road to version 0.2

1. Settle section 8.
2. Have a California education attorney review [LEGAL](LEGAL.md) and the enrollment form.
3. Teach the [founders' course](courses/FOUNDERS.md) to ten people and publish what happened to all ten.
4. Correct the costs from that room's real books.
5. Have a teacher with a credential review the school week, and a professor from outside review each bachelor's program.
