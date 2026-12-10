# Module 2 Practice — Answers

Teacher-only. Do not publish or link from the site.

Outputs are for the browser (1 core; a 4,096,000,000-byte drive, half used) unless stated. On a classroom computer, numbers from `os` and `shutil` will differ.

## After Lesson 1: How Many Cores?

### Read and predict (`l01_practice_read.py`)

```text
Cores: 1
Threads: 2
Cores as text: 1!
True
```

1. As above.
2. `TypeError: can only concatenate str (not "int") to str`: `+` can't join text and a number.
3. `True`: both values are `int`.

### Spot the mistake (`l01_practice_mistake.py`)

```text
Cores: <built-in function cpu_count>
TypeError: unsupported operand type(s) for *: 'builtin_function_or_method' and 'int'
```

1. Without `()`, `cores` holds the function itself, not its answer, and Python prints a description of the function.
2. `TypeError`: you can't multiply a function by 2.
3. `cores = os.cpu_count()`.

### Modify

1. `Threads:` equals the core count.
2. `print("Cores for each of 3 programs:", cores // 3)` (browser: `0`).
3. `print("Cores in a lab of 30:", cores * 30)` (browser: `30`).

### Make

`core_report.py`: the core count and one sensible sentence, with its output pasted as a comment.

## After Lesson 2: Bytes to Gigabytes

### Read and predict (`l02_practice_read.py`)

```text
Photos: 21333
MB left: 1
Full cards for 50000 photos: 2
```

1. `64000`.
2. `64000 // 3` is 21333; `64000 % 3` is 1.
3. `50000 * 3` (150000), then `// 64000`.

### Spot the mistake (`l02_practice_mistake.py`)

Prints `Free: 476.0%`.

1. `used_gb / total_gb` first (0.24), then `* 100` (24), then `500 - 24`.
2. `percent_free = (total_gb - used_gb) / total_gb * 100`.

### Modify

1. `Photos: 12800`, `MB left: 0`.
2. `card_mb` is 65536: `Photos: 21845`, 512 more.
3. `print("KB:", card_gb * 1000 ** 2)`: `KB: 64000000`.

### Make

`phone_storage.py`: the size in MB (× 1000) and bytes (× 1000³), whole apps with `//`, and space left with `%`.

## After Lesson 3: How Full Is My Drive?

### Read and predict (`l03_practice_read.py`)

```text
Free MB: 2048
Songs that fit (5 MB each): 409
Used: 50%
```

### Spot the mistake (`l03_practice_mistake.py`)

Prints `Free: 0.5%`.

1. `usage.free / usage.total` is a fraction (0.5), not a percentage.
2. `percent_free = usage.free / usage.total * 100` (prints `Free: 50.0%`).

### Modify

1. `print(f"Free GB: {usage.free / 1000 ** 3:.2f}")`: `Free GB: 2.05`.
2. `free_mb // 4`: `512`.
3. `print(f"Used GB: {usage.used / 1000 ** 3:.1f}")`: `Used GB: 2.0`.

### Make

Two outputs from `drive_check.py` (main drive and USB key, or browser), with a comparison sentence.

## After Lesson 4: Asking the User

### Read and predict (`l04_practice_read.py`, typing `USB key` and `64`)

```text
Drive name? USB key
Size in GB? 64
USB key holds 64 GB
That is 64000 MB
Or 0.064 TB
```

1. `name` and `size` hold text; `size_gb` holds a number.
2. `+` joins strings; `size_gb` is a `float`, and `"64.0"` would look wrong anyway.
3. `Or 0.064 TB`.

### Spot the mistake (`l04_practice_mistake.py`, typing `12`)

1. `songs` is the string `"12"`; `"12" * 4` repeats it four times.
2. `songs = int(input("How many songs? "))`.

### Modify

1. `USB key holds 256 GB`, `That is 256000 MB`.
2. Works with `float()`: `That is 1500 MB`. `int("1.5")` would give a `ValueError`.
3. Input: drive name, size. Process: size × 1000. Output: the two sentences.

### Make

`download_time.py`: minutes = size_gb × 8000 ÷ speed ÷ 60, with an IPO chart in a comment. A 4 GB file at 100 Mbps takes about 5.3 minutes.

## After Lesson 5: Making Decisions

### Read and predict (`l05_practice_read.py`, typing `8`)

```text
RAM in GB? 8
False
Add 8 GB
Memory check done
```

1. `False`.
2. `else`.
3. Yes: it isn't indented, so it isn't part of the `if`/`else`.

### Spot the mistake (`l05_practice_mistake.py`)

1. `SyntaxError`. Nothing prints: Python checks the syntax before running.
2. Line 2: `expected ':'`.
3. `if cores >= 8:`.

### Modify

1. 16: `True`, `Enough memory`. 32: the same.
2. 16 now gives `False` and `Add 0 GB`.
3. A second indented `print` inside `else`.

### Make

`room_for_update.py`: asks for the update size, compares it with `shutil`'s free space, and prints either result.

## After Lesson 6: More Than Two Choices

### Read and predict (`l06_practice_read.py`, typing `25` and `n`)

```text
Battery percent? 25
Plugged in (y/n)? n
Low battery
```

1. A Boolean: `False` (`"n" == "y"`).
2. The third: `battery <= 30`.
3. `Battery fine`.

### Spot the mistake (`l06_practice_mistake.py`)

Prints `Warm`.

1. 95 also prints `Warm`: `95 > 70` is checked first, so the shutdown message never prints.
2. Put `temperature > 90` first, then `elif temperature > 70`.

### Modify

1. Not plugged in: `Plug in now`. Plugged in: `Charging`.
2. Add `elif plugged_in and battery == 100: print("Battery full")` (anywhere before `else`; the first test is already `False` at 100).
3. Same output; most people find `not plugged_in` clearer.

### Make

A fourth level in `drive_check.py` with a comment justifying the boundary.

## After Lesson 7: When Users Type Nonsense

### Read and predict (`l07_practice_read.py`, typing `0`)

```text
Songs? 0
About 0.0 hours of music
No songs, no music.
```

1. Lines 2, 3, and 4 run; line 5 raises the error.
2. `ZeroDivisionError` on line 5.
3. `lots`: `Type a whole number of songs.` `20`: `About 1.2 hours of music`, `3.5 minutes per song`.

### Spot the mistake (`l07_practice_mistake.py`, typing `eight`)

```text
RAM in GB? eight
Whole numbers only.
NameError: name 'ram_gb' is not defined
```

1. Line 5 is outside the `try`, so it runs even after the error.
2. Line 5, `NameError`: `ram_gb` was never given a value.
3. Indent line 5 into the `try` block, after line 2.

### Modify

1. `"lots"`: ValueError message. `"0"`: as above. `"20"`: as above. `"-3"`: `About -0.2 hours of music`, `3.5 minutes per song`.
2. An `if songs < 0:` check inside the `try`, before the calculation.
3. Any friendly message.

### Make

`download_time.py` handles words, blanks, 0, and negatives.

## After Lesson 8: Testing with a Test Plan

### Read and test (`l08_practice_read.py`, typing `correcthorse`)

1. `Long enough` (12 characters meets the rule).
2. `Too short`.
3. Example:

| # | Type | Input | Expected | Actual (buggy) | Pass/Fail |
|---|---|---|---|---|---|
| 1 | Normal | `correcthorsebattery` (19) | Long enough | Long enough | Pass |
| 2 | Normal | `cat` (3) | Too short | Too short | Pass |
| 3 | Boundary | 11 characters | Too short | Too short | Pass |
| 4 | Boundary | 12 characters | Long enough | Too short | **Fail** |
| 5 | Boundary | 13 characters | Long enough | Long enough | Pass |
| 6 | Invalid | empty | Too short | Too short | Pass |

4. `if len(password) >= 12:`. All six pass after the fix.

### Make

Eight or more tests for a program from the module, with retests after fixes.

## After Lesson 9: Will This Game Run?

### Read and predict (`l09_practice_read.py`)

```text
Cores FAIL
RAM in GB PASS
1 passed
```

1. Twice.
2. `"Cores"`, `2`, `4`; then `"RAM in GB"`, `8`, `8`.
3. `1`.

### Spot the mistake (`l09_practice_mistake.py`, typing `windows`)

Prints `Sorry, Windows only.`

1. `"windows"`, compared with `"Windows"`.
2. Never: after `.lower()` there's no capital W.
3. `if os_name.strip().lower() == "windows":`.

### Modify

1. Adds `Free space in GB PASS`; `2 passed`.
2. `Cores PASS`; `2 passed` (3 with the extra line).
3. `if passed == len(checks): print("Will it run? YES")`, `else: print("Will it run? NO")`.

## After Lesson 10: Peripherals and People

### Read and predict (`l10_practice_read.py`, typing `130`)

```text
Pages to print? 130
130 pages take about 7 minutes
Send it to the faster office printer
```

1. `6.5`; `math.ceil()` rounds up to 7.
2. The job isn't finished until the last page is out: 6 minutes would be too few.
3. Yes: 7 > 5.

### Spot the mistake (`l10_practice_mistake.py`)

1. `TypeError: can only concatenate str (not "float") to str`, on line 5.
2. `print(f"Sharpness: {ppi:.0f} ppi")`: `Sharpness: 109 ppi`.

### Modify

1. Answers vary.
2. `print(f"Width: {width_px / ppi:.1f} in")`: `Width: 23.5 in`.

### Make

A four- or five-sentence recommendation naming at least three specifications.
