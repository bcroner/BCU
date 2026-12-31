# Graduates own a business

**The rule:** the entrepreneurship degree is awarded when the student holds a business that earns them an income. Passing courses is not enough.

All numbers below are **[proposed]** and live in [`data/gate.json`](../data/gate.json).

| | Founders' course, 24 weeks | Bachelor's degree |
|---|---|---|
| Straight months of profit | 3 | 12 |
| Owner's average monthly income | $500 | A full-time minimum wage: $3,016 in California [from January 2027](https://dir.ca.gov/DIRNews/2026/2026-106.html) |
| Unrelated paying customers | 5 | 10 |
| Largest customer, at most | 50% of sales | 40% of sales |
| Graduate's ownership, at least | 51% | 51% |
| Registered, licensed, own bank account, books checked by an outsider, taxes set aside | All | All |

"Owner's income" is the graduate's share of what is left after costs. Sales to relatives, classmates or BCU never count.

```
python3 tools/graduate.py mybusiness.json bachelor
```

The example in `data/example-business.json` is invented, and falls $16 a month short on purpose.

## Four ways to get there

| Way | Good for |
|---|---|
| Start a service | Fastest first sale: repair, cleaning, tutoring, bookkeeping |
| Make and sell a product | Food, furniture, software |
| Buy a small business | Owners who are retiring; taught in ENT114 |
| Run a site or trailer from a sibling project | [BriansTrades](https://github.com/bcroner/BriansTrades), [SophiesBakeries](https://github.com/bcroner/SophiesBakeries) |

## If the business is not there yet

- **No limit on tries.** Closing a business honestly and starting another is part of the program.
- **Keep going without paying tuition [proposed].** A student who has finished the courses keeps the crew, the mentor and the monthly review for up to 24 months.
- **Never hidden.** A student who stops gets a transcript of every course passed.

## What BCU may promise

**May say:** "Every graduate of this program owned a profitable business on the day they graduated."

**May not say:** "You will succeed" or "you will earn." Only [34.7% of US business locations opened in March 2013](https://www.bls.gov/opub/ted/2024/34-7-percent-of-business-establishments-born-in-2013-were-still-operating-in-2023.htm) were still open ten years later.

**Must publish each year:** how many started, how many graduated, how many are still in business after 1, 3 and 5 years, and their middle income. The first line matters most. A strict gate looks good on graduates by leaving out everyone who did not pass it.

## Guard rails

1. BCU takes no ownership and no share of sales.
2. No teacher may invest in, lend to or buy from a student's business while grading it.
3. No borrowing to pass the gate: loans are not sales.
4. No business built mainly on recruiting others to join.
5. Students under 18 run a business only with a parent's agreement and within child-labor law.
