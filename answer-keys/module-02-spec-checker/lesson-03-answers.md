# Module 2, Lesson 3 — Answers

**Lesson:** How Full Is My Drive? · **Expectations:** A1.3, A4.3, C1.2

Teacher-only. Do not publish or link from the site.

The browser's pretend drive: `usage(total=4096000000, used=2048000000, free=2048000000)`. Local outputs below are from a Mac with a 494 GB drive, 93% full.

## Review

1. `3` and `20`.
2. `1000000000` (one billion): one gigabyte, the box's way.
3. Where a file or folder is: the drive and the folders to go through to reach it.

## Teach (`l03_disk_usage.py`)

```text
usage(total=494384795648, used=459599630336, free=34785165312)
Total bytes: 494384795648
Free bytes: 34785165312
```

## Predict, Then Step (`l03_drive_gauge.py`)

Browser:

```text
Total:      4.1 GB
Used:       2.0 GB
Free:       2.0 GB
Full:      50.0 %
```

Classroom Mac:

```text
Total:    494.4 GB
Used:     459.6 GB
Free:      34.8 GB
Full:      93.0 %
```

1. Lines 5 to 8: `/` (and `*` on line 8).
2. Shows a `float` with 1 decimal place, right-aligned in 8 characters.
3. See the browser output above.

## Investigate

### Rounding three ways (`l03_rounding.py`)

```text
72.4861
72
72.5
72.5%
72%
72
```

1. As above.
2. None of these lines change `percent`: lines 3, 4, and 7 make new numbers (which could be stored); lines 5 and 6 only change how it looks.
3. It chops off the decimal part (towards zero) without rounding: `int(72.9)` is 72.

### A gauge you can see (`l03_bar.py`)

```text
[##############------] 72%
```

1. `filled` is 14; `empty` is 6.
2. A string of 14 `#` characters.
3. Each character stands for 5%, so the bar is 20 characters wide. 100% is 20 `#` and no `-`.

### Spot the problem

**Program A (`l03_mistake_attribute.py`)**: prints `Checking drive...`, then `AttributeError: 'usage' object has no attribute 'size'` on line 5.

1. The result has no value called `size`. Its three names are `total`, `used`, and `free`.

**Program B (`l03_mistake_path.py`)**: prints `Checking the USB key...`, then `FileNotFoundError: [Errno 2] No such file or directory: '/no/such/drive'` on line 4.

2. There's no drive or folder at that path. A correct program gets this error if the USB key is unplugged, or has a different name or letter on another computer.
3. Both printed their first message, then stopped.

## Modify

```python
MB = 1000 ** 2
print(f"Free:  {usage.free // MB} MB")
print(f"Free:  {usage.free / usage.total * 100:.0f}%")
print(f"Total: {usage.total / 1024 ** 3:.1f} GB (Windows' way)")
```

Browser: `Free:  2048 MB`, `Free:  50%`, `Total: 3.8 GB (Windows' way)`.

## Make

`drive_check.py` version 1 reports total, used, and free in GB, the percentage used, and a 20-character bar, lined up. The second run uses a USB key path (or the browser), with a comment explaining the difference.

## Exit Ticket

```text
25.0%
25
##
```

Line 3: `25.0 // 10` is `2.0`, and `int()` makes it 2. Common error: `25` on line 1 (missing `.1f`).
