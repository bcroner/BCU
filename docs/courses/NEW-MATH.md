# The new mathematics: first course

Twenty-eight sessions of 90 minutes over 14 weeks, for anyone who can add and multiply. It opens the way into NMA101, NMA102 and NMA104 in the [catalog](../CATALOG.md), and can be taught on its own.

> Draft, not yet taught. The rules come from the owner's registered work in [BDECAD, `nandmath/`](https://github.com/bcroner/BDECAD/tree/main/nandmath), version 15. The course order, the examples and the calculator are BCU's.

## The idea in one page

| Ordinary arithmetic | The new mathematics |
|---|---|
| Many starting rules | One operation, NAND. Everything else is built from it |
| 2/4 is tidied to 1/2 | Fractions are never reduced. 2/4 and 1/2 have the same value but are different words |
| One zero | Two zeros, +0 and -0, because negative numbers are made by flipping every bit |
| 1 divided by 0 is not allowed | 1 : +0 is H, an infinite number. 1 : -0 is -H |
| Infinity is not a number you compute with | H is infinite and e is infinitesimal. H x e is 1 |
| 3 plus something tiny is a little more than 3 | The larger order wins: 3 + e is 3, and H + 3 is H |
| Results can grow without limit | Every number has a fixed size. If the answer does not fit, the machine says FAIL |

Try it:

```
python3 tools/newmath.py "1 : 0"
python3 tools/newmath.py "1/2H + 1/3H"
python3 tools/newmath.py add 5 -5
python3 tools/newmath.py laws
```

## Part 1: One operation (weeks 1 to 4)

| Week | First session | Second session | Show |
|---|---|---|---|
| 1 | NAND: "not both." Play it with two switches and a lamp | Make NOT from NAND, then AND, then OR | NOT, AND and OR from memory |
| 2 | XOR from four NANDs | Adding two bits, then three: nine NANDs | A one-bit adder on a breadboard |
| 3 | Counting in twos; an eight-bit adder | Negative numbers by flipping bits: one's complement | 5 + -3 by hand, bit by bit |
| 4 | The carry that comes back round | Two zeros: why 5 + -5 gives all ones | Explain -0 to someone outside the class |

## Part 2: Numbers as words (weeks 5 to 7)

| Week | First session | Second session | Show |
|---|---|---|---|
| 5 | A number is x over y, and is left alone | Same value or same word? | Three words with the value one half |
| 6 | Adding and multiplying without reducing | How fast the numbers grow, and FAIL | Predict which of ten sums will FAIL |
| 7 | What unreduced fractions remember that reduced ones forget | **Check 1**, by hand | |

## Part 3: Infinite and infinitesimal (weeks 8 to 10)

| Week | First session | Second session | Show |
|---|---|---|---|
| 8 | Order: a third field beside x and y. H, 1, e | Multiplying adds the orders | (1/2)H x (1/3)e is 1/6 |
| 9 | Adding: the larger order wins | What was thrown away, and when that matters | Find a sum where the dropped part mattered |
| 10 | Dividing by zero, both ways | 1 : 2H is (1/2)e | Carry one problem through 1 : 0 and back |

## Part 4: Which laws survive? (weeks 11 to 14)

| Week | First session | Second session | Show |
|---|---|---|---|
| 11 | Order does not matter in a + b. Is that true here? | Grouping: work out (H + -H) + 3, then H + (-H + 3) | Both answers, and why they differ |
| 12 | Division undoes multiplication, except at zero | Run `newmath.py laws` and read every counterexample | One counterexample of your own |
| 13 | Proof: one case that works proves nothing. Show the opposite is impossible | Turn a small statement into NAND cells and settle it | One theorem proved, one refuted |
| 14 | **Check 2**, by hand and by machine | Each student presents a question nobody in the room can answer | |

## What the laws look like

Tried on a sample of 26 numbers by `tools/newmath.py laws`. "Holds" means no counterexample was found there, which is not a proof.

| Law | Same value? | Same word? |
|---|---|---|
| a + b is b + a | Holds | Holds |
| a x b is b x a | Holds | Holds |
| **(a + b) + c is a + (b + c)** | **Fails** | **Fails** |
| (a x b) x c is a x (b x c) | Holds | Holds |
| a x (b + c) is a x b + a x c | Holds | Fails |
| a - a is 0 | Holds | Holds |
| a x (1 : a) is 1 | Fails only at zero | Fails |
| 1 : (1 : a) is a | Fails only at zero | Fails only at zero |

**Grouping matters.** (H + -H) + 3 is 3, but H + (-H + 3) is 0, because the 3 was dropped on the way. So a sum has to say what is added first. Everyone who uses this mathematics must know that before anything else.

## Where it stands

- **Solid:** NAND can build every logic operation. This is old and proven, and computers rest on it. One's complement was used in real machines.
- **The owner's own design:** never reducing, the order field, larger order wins, and the 1 : 0 rule, all in one word. The registered tests found the NAND circuits matched the written rules, after faults found on the way were fixed. That shows the machine follows the rules. It does not show the rules describe nature.
- **Open:** what the new numbers can do that ordinary ones cannot. That is the question for the senior projects.

## Use it for the right things

Bridges, medicine doses, money and tax use ordinary arithmetic. The new numbers drop small amounts on purpose, which is unsafe where a small amount matters. Every student should be able to work in both, and say which one they are using.
