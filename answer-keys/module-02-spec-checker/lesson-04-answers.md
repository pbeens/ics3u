# Module 2, Lesson 4 — Answers

**Lesson:** Asking the User · **Expectations:** A1.1, A2.1, B1.3

Teacher-only. Do not publish or link from the site.

## Review

1. `total`, `used`, and `free`, in bytes.
2. `str`, always.
3. `31` and `2`.

## Teach (`l04_download_time.py`, typing `500` and `50`)

```text
Download size in MB? 500
Internet speed in Mbps? 50
About 80 seconds (1.3 minutes)
```

## Predict, Then Step (`l04_movies_fit.py`, typing `126` and `4`)

```text
Free space in GB? 126
Size of one movie in GB? 4
31 movies fit, with 2.0 GB to spare.
```

1. Input: lines 1–2. Process: lines 3–4. Output: line 5.
2. `movies` is 31; `spare_gb` is 2.0. `free_gb // movie_gb` is `31.0` (a `float`, because both are floats); `int()` makes it a whole number of movies.
3. As above.

## Investigate

### Input from the user and the computer (`l04_cores_per_program.py`, typing `3`)

```text
How many programs do you run at once? 3
10 cores for 3 programs
Cores per program: 3.3
```

1. `programs` comes from the user; `cores` comes from the computer.
2. You can't run half a program: the answer should be a whole number.
3. The browser lends Python one core, so `cores` is 1 (and the grammar is off: a good extension question). The classroom computer gives its real count.

### Spot the problem

**Program A (`l04_mistake_no_convert.py`, typing `120`)**: prints `Checking...`, then `TypeError: unsupported operand type(s) for -: 'str' and 'int'` on line 3.

1. Line 3. "You can't subtract a number from text." Fix: `free_gb = float(input("Free space in GB? "))`.

**Program B (`l04_mistake_int.py`, typing `4.7`)**: `ValueError: invalid literal for int() with base 10: '4.7'` on line 1. Nothing else prints.

2. `int()` only accepts text that looks like a whole number. The program is wrong: movie sizes can have decimals. Fix: use `float()`.
3. `ValueError: could not convert string to float: 'four'` (with `float()`).

### Plan before you code

| Input | Process | Output |
|---|---|---|
| battery capacity (Wh) | hours = capacity ÷ power use | hours of battery life |
| power use (W) | | |

## Modify

1. `print(f"Or {seconds / 3600:.2f} hours")`: `Or 0.02 hours`.
2. `print(f"Size: {size_mb / 1000} GB")`: `Size: 0.5 GB`.
3. `TypeError: unsupported operand type(s) for /: 'str' and 'int'` on the `seconds` line. `"500" * 8` repeats the text eight times (`"500500500..."`), then Python can't divide text by a number. Quotation marks make it a string, just like `input()` does.

## Make

`movies_on_my_drive.py` gets free space from `shutil`, asks for one movie's size, converts with `float()`, and prints whole movies (`//`) and space left over (`%`), with `# Input`, `# Process`, and `# Output` comments.

## Exit Ticket

```text
First number? 6
Second number? 3
63
9
2.0
```

Common errors: `9` on the first output line (forgetting that `input()` gives strings); `2` on the last (`/` always gives a `float`).
