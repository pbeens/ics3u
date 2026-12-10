# Module 2, Lesson 11 — Answers

**Lesson:** Review and Assignment Work Period · **Expectations:** reviews Module 2

Teacher-only. Do not publish or link from the site.

## Predict-Off

**Round 1 (`l11_review_1.py`)**

```text
476
1048576
```

512 × 1000³ bytes ÷ 1024³ is 476.8…, and `//` drops the decimal part. `476.0` loses the point: both values are integers, so `//` gives an integer. Line 3 is 2¹⁰ × 2¹⁰ = 2²⁰, the bytes in a mebibyte.

**Round 2 (`l11_review_2.py`)**

```text
Room for the demo
```

**Round 3 (`l11_review_3.py`)**

```text
False
True
False
```

**Round 4 (`l11_review_4.py`)**

```text
Use a decimal point, not a comma
Next
```

**Round 5 (`l11_review_5.py`)**

```text
yes 2
```

Only the first `if` is `True`; the second checks for `"y"`, which isn't the same string.

**Round 6 (`l11_review_6.py`)**

```text
Estimating...
ZeroDivisionError: division by zero
```

The error is on line 4. Bonus point: a run-time error.

## Lightning Round

1. The box counts a gigabyte as 1000³ bytes; the operating system divides by 1024³. 10¹² ÷ 1024³ ≈ 931.
2. `3` and `2`.
3. Three numbers, in bytes: `total`, `used`, and `free`.
4. `input()` always gives a string; you can't do arithmetic with text. A word gives a `ValueError`.
5. Normal, boundary, and invalid. Boundary tests find the most bugs.
6. Can find: operating system, processor type, cores, free storage. Must ask: total RAM, graphics card.
7. How many pixels fit in one inch of the screen, measured along the diagonal. The Pythagorean theorem: √(width² + height²) ÷ diagonal in inches.
