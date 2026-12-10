# Module 2, Lesson 2 — Answers

**Lesson:** Bytes to Gigabytes · **Expectations:** A1.3, A1.4, B1.1

Teacher-only. Do not publish or link from the site.

## Review

1. `int`. `os.cpu_count() / 2` on a 4-core computer gives `2.0`, a `float`.
2. `2.5`.

The vote: no one was cheated. The box counts 1 GB as 1000³ bytes; Windows counts 1024³ bytes and still calls it GB.

## Teach (`l02_terabyte.py`)

```text
Bytes on the box: 1000000000000
GB, the box's way: 1000.0
GB, Windows' way: 931.3225746154785
GB, Windows' way: 931
```

## Predict, Then Step (`l02_operators.py`)

```text
3.3333333333333335
3
20
3 min 20 s
1024 bytes in a kibibyte
```

1. `3.3333333333333335` (the `float`), `3`, `20`.
2. `//` divides and drops the remainder (whole minutes); `%` gives the remainder (seconds left over). 200 seconds is 3 min 20 s.
3. A kibibyte is 2¹⁰ = 1024 bytes: computers count in powers of 2.

## Investigate

### How many movies fit? (`l02_movies_fit.py`)

```text
Movies that fit: 31
GB left over: 2
Check: 126
```

1. `movies` is 31; `spare_gb` is 2.
2. `//` and `%` split a number into whole groups and a remainder, so groups × size + remainder always rebuilds the original.
3. `Movies that fit: 25` and `GB left over: 0`.

### Order of operations (`l02_order.py`)

```text
60001.0
33.33333333333333
50
80
```

1. Line 4 is right (33.3% used). Line 3 calculated `300 / 300` (1.0) plus `600 * 100` (60000).
2. Line 5: `4 ** 2` first (16), then `3 * 16` (48), then `2 + 48`. Line 6: the brackets make `2 + 3` happen first: `5 * 16 = 80`.
3. Brackets; `**`; `*` `/` `//` `%`; `+` `-`. (`**` is evaluated right to left.)

### Spot the problem (`l02_mistake_caret.py`)

```text
Bytes in a kibibyte: 8
Bytes in 4 KiB: 32
```

1. No: line 2 should print 1024.
2. `kibibyte = 2 ** 10`.
3. A logic error: it runs and gives a wrong answer. Python can't tell, so only checking the answer finds it.

## Modify

1. Line 1: `drive_bytes = 2 * 1000 ** 4`. Output: `The box says 2000 GB`, `Windows says 1863 GB`.
2. `print(f"Windows says {drive_bytes / 1024 ** 4:.2f} TB")`: for 1 TB, `0.91 TB`.
3. `print(f"Missing: {box_gb - windows_gb:.0f} GB")`: for 1 TB, `Missing: 69 GB`.

## Make

See `quick-build-storage-unit-converter-marking.md`.

## Exit Ticket

```text
4
3
9.0
```

Line 3: `2 ** 2` is 4, then `4 / 4` is 1.0, then `10 - 1.0` is `9.0`. Common errors: `1.5` (working left to right) and `9` (forgetting that `/` gives a `float`).
