# Module 6 Test — Answers and Marking

Teacher-only. Do not publish or link from the site. Every code answer below was produced by running the code with Python 3.11.

## Part 1 (30)

**1. (5)**

a) **(3)** One mark for each correct column pair: the table has four rows.

| `i` | `sizes[i]` | `total` | `best` |
|---|---|---|---|
| 0 | 120 | 120 | 0 |
| 1 | 80 | 200 | 0 |
| 2 | 300 | 500 | 2 |
| 3 | 300 | 800 | 2 |

b) **(1)**

```python
names = ["a.txt", "b.png", "c.txt", "d.wav"]
sizes = [120, 80, 300, 300]
total = 0
best = 0
for i in range(len(sizes)):
    total += sizes[i]
    if sizes[i] > sizes[best]:
        best = i
print(best, total)
print(names[best])
```

```text
2 800
c.txt
```

c) **(1)** The test uses `>`, so an equal size doesn't replace the earlier file: `c.txt` (found first) stays.

**2. (4)** Output **(2)**; the trace after each pass **(2)**: `[40]`, `[90, 40]`, `[90, 40, 40]`, `[90, 70, 40]`. The last pass is the tricky one: `70` goes at index 1, the list is four long, and `pop()` removes the last `40`.

```python
sizes = [40, 90, 40, 70]
top = []
for size in sizes:
    spot = 0
    while spot < len(top) and top[spot] > size:
        spot += 1
    top.insert(spot, size)
    if len(top) > 3:
        top.pop()
print(top)
```

```text
[90, 70, 40]
```

**3. (4)** One mark for each of `4`, `4 None`, `5`, and one for knowing `show` returns `None`.

```python
def half(n):
    return n // 2


def show(n):
    print(n)


a = half(9)
b = show(a)
print(a, b)
print(half(half(20)))
```

```text
4
4 None
5
```

**4. (4)** `3 50.0` **(2)** (the `-1` row is left out of both the total and the count); `-180` **(1)**; one mark for the reason: the values are text, so `+` joins them.

```python
rows = [["time", "ms"], ["07:00", "20"], ["19:00", "-1"], ["19:00", "80"], ["21:00", "50"]]
total = 0
count = 0
for row in rows:
    if row[0] != "time" and float(row[1]) >= 0:
        total += float(row[1])
        count += 1
print(count, total / count)
print(rows[2][1] + rows[3][1])
```

```text
3 50.0
-180
```

The second line joins the strings `"-1"` and `"80"`, giving `-180`.

**5. (3)** One mark per line, and one for the method. Output:

```python
watts = [100, 50]
hours = [4, 10]
total = 0
for i in range(len(watts)):
    total += watts[i] * hours[i] / 1000
print(total)
print(round(total * 0.12, 2))
```

```text
0.9
0.11
```

(0.4 + 0.5 = 0.9 kWh; 0.9 × 0.12 = 0.108, rounded to 0.11.) Award **(2)** for the two outputs and **(1)** for showing the working.

**6. (4)** a) **(3)**

```python
import hashlib

files = ["a.txt", "b.txt", "c.txt", "d.txt"]
data = [b"hi", b"yo", b"hi", b"Hi"]
seen = []
copies = []
for i in range(len(files)):
    h = hashlib.sha256(data[i]).hexdigest()
    if h in seen:
        copies.append(files[i])
    else:
        seen.append(h)
print(copies)
print(len(seen), len(h))
```

```text
['c.txt']
3 64
```

b) **(1)** A different byte (`H` is not `h`) gives a completely different hash.

**7. (3)** Output before the error **(1)**: `Mon 1`, `Tue 1`, `Wed 2`. Error **(1)**: `IndexError` on line 4 (when `i` is 3; accept "line 4" only). Fix **(1)**: `range(len(days))`.

```python
days = ["Mon", "Tue", "Wed"]
minutes = [60, 90, 120]
for i in range(len(days) + 1):
    print(days[i], minutes[i] // 60)
```

```text
Mon 1
Tue 1
Wed 2
[stops: IndexError: list index out of range, line 4]
```

**8. (3)** One mark per line.

```python
def check(label, actual, expected):
    if actual == expected:
        print("PASS", label)
    else:
        print("FAIL", label, actual)


check("empty", len([]), 0)
check("last", [4, 5, 6][2], 5)
check("sum", sum([1, 2, 3]), 6)
```

```text
PASS empty
FAIL last 6
PASS sum
```

## Part 2 (16)

**9. (3)** 3 copies, on 2 kinds of storage, 1 off-site **(1)**; for example, the laptop, a USB drive, and cloud storage: it survives a failed drive, a lost laptop, and a fire or theft **(1)**; a backup that has not been checked is only a hope, so compare **hashes** (SHA-256) of every file in the backup with the original **(1)**.

**10. (3)** A watt is a rate of using energy; a kilowatt-hour is an amount: 1000 watts for one hour **(1)**. 250 W × 4 h × 100 days ÷ 1000 = 100 kWh **(1)**; × $0.12 = $12.00 **(1)**.

**11. (3)** Reduce, reuse, refurbish, recycle **(1)**. A negative effect: harmful materials can leak into soil and water if devices are dumped or dismantled carelessly; making new devices uses energy and materials **(1)**. A partner or agency: a municipal e-waste depot, a school board program, a community group that refurbishes computers, a store drop-off, or a government agency **(1)**. Accept any reasonable, correct answer.

**12. (3)** Effects (any two, **1**): eye strain; neck, back, or wrist strain; low activity; less time with other people. Measures (any two, **1**): screen at or below eye level and an arm's length away; feet flat and back supported; wrists straight; breaks and movement. 20-20-20: every 20 minutes, look at something about 20 feet (6 metres) away for at least 20 seconds **(1)**.

**13. (2)** One mark per row, with an expected result written as a result, not as "it works".

| Scenario | Input | Expected | Actual | Pass or fail |
|---|---|---|---|---|
| Empty list (edge) | `[]` | a clear result (for example `-1`), not a crash | | |
| A tie | `[300, 300]` | `0` (the first of the two) | | |

(Accept a different rule for ties if it is stated.)

**14. (2)** A box `folder_detective.py` (main) at the top, with four boxes below it, arrows from the main program to each function **(1)**; arrows labelled with the data: `scan_folder` takes a folder path and returns names, paths, sizes, stamps; `count_by_type` takes names (and sizes) and returns types, counts; `top_n` takes names, sizes, `n` and returns two lists; `find_copies` takes paths and returns two lists **(1)**.

## Part 3 (14)

**15. (4)** One mark each: the function with a docstring; the loop; the count and the comparison `>` (not `>=`); returns the count.

```python
def count_over(sizes, limit):
    """
    Return how many sizes are greater than limit.
    """
    count = 0
    for size in sizes:
        if size > limit:
            count += 1
    return count


print(count_over([500, 1200, 3000], 1000))
print(count_over([], 1000))
print(count_over([1000, 1000], 1000))
```

```text
2
0
0
```

**16. (4)** One mark each: the empty list returns `None`; `best` starts as an index (0); the loop compares `sizes[i] > sizes[best]`; returns `names[best]`. No `max()`.

```python
def biggest_name(names, sizes):
    """
    Return the name of the biggest file, or None for an empty list.
    """
    if len(sizes) == 0:
        return None
    best = 0
    for i in range(len(sizes)):
        if sizes[i] > sizes[best]:
            best = i
    return names[best]


print(biggest_name(["a.txt", "b.png"], [120, 80]))
print(biggest_name([], []))
print(biggest_name(["a.txt", "b.txt"], [5, 5]))
```

```text
a.txt
None
a.txt
```

**17. (6)** One mark each: `csv` and `open` correct; heading skipped; numbers converted with `float()`/`int()`; the total in kWh; the biggest found with an own loop (an index); "No devices." handled without a crash.

```python
import csv

with open("devices.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["device", "watts", "hours"])
    writer.writerow(["Desktop", 95, 6])
    writer.writerow(["Monitor", 25, 6])
    writer.writerow(["Projector", 250, 2])

devices = []
watts = []
hours = []
with open("devices.csv", newline="") as file:
    for row in csv.reader(file):
        if row[0] != "device":
            devices.append(row[0])
            watts.append(float(row[1]))
            hours.append(float(row[2]))

if len(devices) == 0:
    print("No devices.")
else:
    total = 0
    most = 0
    for i in range(len(devices)):
        kwh = watts[i] * hours[i] / 1000
        total += kwh
        if kwh > watts[most] * hours[most] / 1000:
            most = i
    print("Total:", round(total, 2), "kWh a day")
    print("Uses the most:", devices[most])
```

```text
Total: 1.22 kWh a day
Uses the most: Desktop
```

## Marking summary

| Part | Marks |
|---|---|
| 1. Reading and tracing | 30 |
| 2. Concepts | 16 |
| 3. Writing code | 14 |
| **Total** | **60** |

Suggested levels (adapt to your school's scale): 80% and above is Level 4, 70–79% Level 3, 60–69% Level 2, 50–59% Level 1. A student who loses most of Part 1 should redo the practice pages before the next module.
