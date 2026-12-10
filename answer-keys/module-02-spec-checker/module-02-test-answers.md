# Module 2 Test — Answers and Marking

Teacher-only. Do not publish or link from the site. Every code answer below was produced by running the code with Python 3.11.

## Part 1 (30)

**1. (3)** One mark per line.

```text
238
3 2
26
```

256 × 1000³ ÷ 1024³ is 238.4…; `//` drops the decimals. `2 ** 3` first (8), then `3 * 8`, then `2 + 24`.

**2. (3)** One mark per line.

```text
Free: 34.8 GB
7% free
35 34
```

**3. (6)** Four marks for the trace table (a mark for each correct variable column), two for the output.

| Line | `a` | `b` | `total` | `ram` | Output |
|---|---|---|---|---|---|
| 1 | `"12"` | | | | |
| 2 | `"12"` | `"4.5"` | | | |
| 3 | `"12"` | `"4.5"` | 24 | | |
| 4 | `"12"` | `"4.5"` | 24 | 4.5 | |
| 5 | `"12"` | `"4.5"` | 24 | 4.5 | `1212` |
| 6 | `"12"` | `"4.5"` | 24 | 4.5 | `24 4.5` |

```text
1212
24 4.5
```

Accept `12` without quotation marks in the table if the student shows elsewhere that it's a string (the `1212` output).

**4. (4)** One mark per input; both lines needed.

| Input | Output |
|---|---|
| `75` | `LOW`, `Done` |
| `90` | `CRITICAL`, `Done` |
| `74.9` | `OK`, `Done` |
| `89.9` | `LOW`, `Done` |

**5. (4)**

```text
False
True
False
True
```

**6. (5)** a: 1 mark. b: 2 marks. c: 2 marks.

a.
```text
Numbers only
Bye
```

b. `3 // 4` is 0, so `movies` is 0; line 4 prints, then `3 / 0` raises `ZeroDivisionError`.
```text
0 movies
Not enough space
Bye
```

c.
```text
10 movies
4.0
Bye
```

**7. (5)**

a. **(2)** Run-time error (`TypeError`), line 3. `print("Cores: " + str(cores))` or `print(f"Cores: {cores}")`.

b. **(2)** Logic error, line 2. After `.lower()` the answer can never contain a capital. `if answer == "yes":`

c. **(1)** Syntax error, line 2. `if size == 0:`

## Part 2 (16)

**8. (3)** The box uses decimal units: 1 TB = 1000⁴ = 1,000,000,000,000 bytes (1 mark). The operating system divides by 1024³ (1 mark): 1,000,000,000,000 ÷ 1,073,741,824 ≈ 931 (1 mark). Nothing is missing; the units are different sizes.

**9. (4)** One mark per test with a correct expected output and the right type. Example:

| Type | Input | Expected |
|---|---|---|
| Normal | 16 | PASS |
| Boundary | 8 | PASS |
| Boundary | 7 (or 7.9) | FAIL |
| Invalid | 0 (or −4, or `lots`) | Impossible (or a friendly message for `lots`) |

A boundary at 0 (`Impossible`) also counts as boundary. Don't accept an invalid input without an expected output.

**10. (4)**

a. **(2)** Meets: processor cores (6 ≥ 4) and RAM (8 ≥ 8). Fails: free storage (45 < 60) and graphics (no separate card with 2 GB). One mark for each correct pair.

b. **(2)** Free up at least 15 GB of storage (or add a larger drive), and check whether the integrated graphics can run the game, or use a computer with a graphics card. One mark for a sensible recommendation, one for correct terminology (storage capacity, graphics card or GPU, cores, RAM).

**11. (3)** One mark each, with a reason. For example:
- Monitor: high resolution and accurate colour (to see detail and true colours); a large size.
- Storage device (external drive): large capacity and fast transfer (video files are huge).
- Keyboard and mouse: comfort and precision for long editing sessions; programmable keys.
- Speakers or headphones: accurate sound for editing audio.

**12. (2)** `ppi = (1920 ** 2 + 1080 ** 2) ** 0.5 / 21.5` (or using `math.sqrt`) (1 mark). About 102 ppi (1 mark).

## Part 3 (14)

**13. (6)** Two `float(input(...))` lines (1); a `try`/`except ValueError` with a friendly message (2); a correct comparison (1); both outputs correct, including the amount to free (2).

```python
try:
    download_gb = float(input("Download size in GB? "))
    free_gb = float(input("Free space in GB? "))
    if download_gb <= free_gb:
        print("There's room")
    else:
        print(f"Free up {download_gb - free_gb:.1f} GB first")
except ValueError:
    print("Please type sizes as numbers, like 70 or 4.5.")
```

**14. (4)** Correct percentage (1); formatted with no decimals and `%` (1); correct `if` with `>= 90` (1); the warning printed (1).

```python
percent_used = usage.used / usage.total * 100
print(f"{percent_used:.0f}%")
if percent_used >= 90:
    print("Warning: almost full")
```

**15. (4)** `.strip().lower()` (1); yes and y accepted (1); no and n accepted (1); a friendly `else` (1).

```python
answer = input("Is it plugged in? ").strip().lower()
if answer == "yes" or answer == "y":
    print("Starting the update")
elif answer == "no" or answer == "n":
    print("Plug it in first")
else:
    print("Please answer yes or no.")
```
