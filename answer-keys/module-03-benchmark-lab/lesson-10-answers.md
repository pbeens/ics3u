# Module 3, Lesson 10 — Answers

**Lesson:** Review and Assignment Work Period · **Expectations:** reviews Module 3

Teacher-only. Do not publish or link from the site.

## Review Game

**Round 1** (`l10_review_1.py`)

```text
10 7 4 1 
```

(A space after each number; `print()` then ends the line.)

**Round 2** (`l10_review_2.py`): `14` (1 + 4 + 9).

**Round 3** (`l10_review_3.py`)

```text
1 1
1 2
2 2
```

**Round 4** (`l10_review_4.py`): `3 3` (100 → 33 → 11 → 3, three steps).

**Round 5** (`l10_review_5.py`): `B A`.

**Round 6** (`l10_review_6.py`)

```text
0.2
0.4
IndexError: list index out of range
```

The error is on line 3, on the third pass (`i` is 3). Bonus point for naming `IndexError`.

## Lightning Round

1. It returns a reading of a clock that's always running. Read it before and after the block, and subtract.
2. A counter adds 1 each time something happens; an accumulator adds a value to a running total.
3. One slow run (a background program) pulls the mean up a lot but barely moves the median.
4. The browser runs Python compiled to WebAssembly, which is slower and more limited (one core); Thonny runs Python directly on the CPU.
5. `while` when you don't know how many passes you need (until a condition changes); `for` when you do, or when you go through a list. Stop an infinite loop with Ctrl+C or Thonny's Stop.
6. It makes the random numbers come out the same every run, so results can be repeated and checked.
7. A parameter is a value passed **into** a function; a return value is the value it sends **back**.
8. A trace table, and a debug print of the variables inside the loop. (Also: checking the output against a hand-worked example.)
