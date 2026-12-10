# Quick Build: Download Time Table — Marking Notes

**Module 3, after Lesson 3** · **Expectations:** A2.2, A2.3

Teacher-only. Do not publish or link from the site.

## Quick checklist

| Requirement | Look for |
|---|---|
| Header | Name, date, purpose |
| Two lists | At least four sizes (MB) and four speeds (Mbps) |
| Nested loops | Outer loop over sizes (rows), inner loop over speeds (columns); no rows written out by hand |
| Calculation | `size * 8 / speed` seconds, converted to the unit shown (÷ 60 for minutes) |
| Layout | A heading row; f-string widths so the columns line up; `end=""` inside a row and `print()` to end it |
| Output comment | A run pasted at the bottom |

## Check values

| Size | Speed | Seconds | Minutes |
|---|---|---|---|
| 1000 MB | 100 Mbps | 80 | 1.3 |
| 100 MB | 10 Mbps | 80 | 1.3 |
| 5000 MB | 50 Mbps | 800 | 13.3 |
| 50000 MB | 1000 Mbps | 400 | 6.7 |

## Levels

- **Level 3:** correct times from nested loops, with a heading row and lined-up columns.
- **Level 4:** also adds something useful (file names, the student's home speed, hours for big files), and explains in a comment why 100 Mbps is about 12.5 MB/s (100 ÷ 8).
- **Level 1–2:** forgets the × 8 (times eight times too short), wrong unit, or rows typed out one by one.

## Common slips

- Forgetting × 8: a byte is 8 bits, and internet speeds are in bits.
- `print()` to end the row inside the inner loop (one number per line), or missing altogether (the whole table on one line): the Lesson 3 bug.
- The heading row printed inside the outer loop, so it repeats.
- Columns that drift because widths differ between the heading and the numbers.

## Sample solution

```python
# Download Time Table
# Name: Sample Solution
# Date: 2026-12-10
# Prints how long files of different sizes take to download at
# different internet speeds.

SIZES_MB = [100, 1000, 5000, 50000]
SPEEDS_MBPS = [10, 50, 100, 1000]
NAMES = ["Song album", "Movie", "HD movie", "Big game"]

print("=== Download Time Table (minutes) ===")
print()
print(f"{'File':<12}{'Size':>9}", end="")
for speed in SPEEDS_MBPS:
    print(f"{str(speed) + ' Mbps':>11}", end="")
print()

for i in range(len(SIZES_MB)):
    size = SIZES_MB[i]
    print(f"{NAMES[i]:<12}{size:>6} MB", end="")
    for speed in SPEEDS_MBPS:
        minutes = size * 8 / speed / 60
        print(f"{minutes:>11.1f}", end="")
    print()

print()
print("1 MB = 8 megabits, so time = size x 8 / speed.")
```

Output:

```text
=== Download Time Table (minutes) ===

File             Size    10 Mbps    50 Mbps   100 Mbps  1000 Mbps
Song album     100 MB        1.3        0.3        0.1        0.0
Movie         1000 MB       13.3        2.7        1.3        0.1
HD movie      5000 MB       66.7       13.3        6.7        0.7
Big game     50000 MB      666.7      133.3       66.7        6.7

1 MB = 8 megabits, so time = size x 8 / speed.
```
