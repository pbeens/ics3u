# Module 6 Practice — Answers

Teacher-only. Do not publish or link from the site. Every output was produced by running the code with Python 3.11. Parts that need the sample folder use the default seed (2026). A folder listing's order depends on the operating system; don't mark order.

## After Lesson 1: What's in This Folder?

**Read and predict** (`l01_practice_read.py`)

1. 1000 bytes.
2. `lab-power-readings.csv` (7895) and `screen-time-sam.csv` (2050). `screen-time-alex.csv` (692) doesn't.
3. `big` is `['lab-power-readings.csv', 'screen-time-sam.csv']`. Output:

```text
2 files over 1 KB:
['lab-power-readings.csv', 'screen-time-sam.csv']
```

**Spot the mistake** (`l01_practice_mistake.py`): `track-01.wav 348 KB` and `track-02.wav 282 KB`, then `IndexError: list index out of range` on line 5.

1. `names` has 3 items; `sizes` has 2.
2. `IndexError` on line 5, when `i` is `2` (`sizes[2]` doesn't exist).
3. `sizes = [348706, 282854, 125814]` prints a third line, `track-03.wav 125 KB`. In an `os.scandir()` loop, each entry's name and size are appended together, in the same pass, so the two lists always have the same length.

**Modify**

```python
names = ["screen-time-alex.csv", "lab-power-readings.csv", "screen-time-sam.csv", "screen-time-maya.csv"]
sizes = [692, 7895, 2050, 1308]

for limit in [5000, 1000]:
    big = []
    total = 0
    for i in range(len(names)):
        if sizes[i] > limit:
            big.append(names[i])
            total += sizes[i]
    print("Over", limit, "->", len(big), "files, total", total)
    print(big)
```

```text
Over 5000 -> 1 files, total 7895
['lab-power-readings.csv']
Over 1000 -> 3 files, total 11253
['lab-power-readings.csv', 'screen-time-sam.csv', 'screen-time-maya.csv']
```

With 5000, only `lab-power-readings.csv` passes. With the fourth file (1308) added and the limit back at 1000, three files pass.

**Make** (`big_files.py`): `os.scandir()` on `sample-folder/data`; for each file, `entry.is_file()` and `entry.stat().st_size > 1000`; print name and size; a count at the end. Accept any correct layout. (Order varies.)

## After Lesson 2: Counting and Comparing

**Read and predict** (`l02_practice_read.py`)

```text
screen-time-alex.csv is the smallest
Together: 9895 bytes
```

1. `lowest` is `1` (`screen-time-alex.csv`). 2. `total` is 9895. 3. See the output.

**Spot the mistake** (`l02_practice_mistake.py`)

```text
```

Then it stops with `IndexError: list index out of range` on line 7.

1. `biggest` starts as `sizes[0]`, which is the *size* 146, a number. 2. `IndexError` on line 7, when `i` is `0` (`sizes[146]` doesn't exist). 3. Start with `biggest = 0` (an index).

**Modify**

```python
names = ["lab-power-readings.csv", "screen-time-alex.csv", "screen-time-maya.csv", "screen-time-sam.csv"]
sizes = [7895, 692, 1308, 2050]
highest = 0
lowest = 0
total = 0
for i in range(len(sizes)):
    total += sizes[i]
    if sizes[i] > sizes[highest]:
        highest = i
    if sizes[i] < sizes[lowest]:
        lowest = i
print(names[highest], "is the biggest")
print(names[lowest], "is the smallest")
print("Together:", total, "bytes")
print("Average:", round(total / len(sizes)), "bytes")
```

```text
lab-power-readings.csv is the biggest
screen-time-alex.csv is the smallest
Together: 11945 bytes
Average: 2986 bytes
```

Changing `<` to `>` finds the biggest (`lab-power-readings.csv`). The average of the original three files is 3298 bytes (9895 ÷ 3). With `screen-time-sam.csv` added, as in the output above: together 11945 bytes, average 2986.

**Make:** `oldest_file.py`: `os.scandir()` on `old-stuff`, keep the index of the smallest `st_mtime`, print the name and date. On the default folder: `old-notes-9.txt 2018-08-06`.

## After Lesson 3: Top Ten

**Read and predict** (`l03_practice_read.py`)

```text
[7895, 2303]
```

1. After `1308`: `[1308]`. 2. It runs only when the list has grown to 3, which needs a third size. 3. `[7895, 2303]`.

**Spot the mistake** (`l03_practice_mistake.py`)

```text
```

Then it stops with `IndexError: list index out of range` on line 5.

1. There is no `top[3]`: `top` has three items. 2. `IndexError` on line 5. 3. `while spot < len(top) and top[spot] > new:` prints `[300, 200, 100, 50]`.

**Modify**

```python
for keep in [2, 3]:
    sizes = [1308, 2303, 692, 7895]
    top = []
    for size in sizes:
        spot = 0
        while spot < len(top) and top[spot] > size:
            spot += 1
        top.insert(spot, size)
        if len(top) > keep:
            top.pop()
    print("Keep", keep, top)

sizes = [1308, 2303, 692, 7895, 5000]
top = []
for size in sizes:
    spot = 0
    while spot < len(top) and top[spot] > size:
        spot += 1
    top.insert(spot, size)
    if len(top) > 2:
        top.pop()
print("With 5000:", top)

sizes = [1308, 2303, 692, 7895]
top = []
for size in sizes:
    spot = 0
    while spot < len(top) and top[spot] < size:
        spot += 1
    top.insert(spot, size)
    if len(top) > 2:
        top.pop()
print("With <:", top)
```

```text
Keep 2 [7895, 2303]
Keep 3 [7895, 2303, 1308]
With 5000: [7895, 5000]
With <: [692, 1308]
```

With `<` the list is kept smallest first, and `pop()` then drops the biggest, so it keeps the two *smallest* (reading `[692, 1308]`).

**Make:** `top_five.py`: the Lesson 3 method with two parallel lists on `sample-folder/downloads`; five lines of `name size`, biggest first.

## After Lesson 4: Breaking It into Functions

**Read and predict** (`l04_practice_read.py`)

```text
8 KB
8
```

1. `to_kb(1308)` is 1; `to_kb(692)` is 0. 2. `total` is 8 (1 + 7 + 0). 3. `8 KB` then `8`.

**Spot the mistake** (`l04_practice_mistake.py`)

```text
7
```

Then it stops with `TypeError: to_kb() missing 1 required positional argument: 'size'` on line 9.

1. `7`. 2. `TypeError` on line 9: `to_kb()` missing 1 required positional argument: `'size'`. 3. `print(to_kb(692))` or any value.

**Modify**

```python
def to_kb(size):
    """
    Return a size in bytes as whole kilobytes, rounded.
    """
    return round(size / 1000)


def to_mb(size):
    """
    Return a size in bytes as megabytes.
    """
    return size / 1000000


sizes = [1308, 7895, 692]
total = 0
for size in sizes:
    total += to_kb(size)
print(total, "KB")
print(to_kb(total * 1000))
print(round(to_mb(1583269), 1), "MB")
print(to_kb("1308"))
```

```text
10 KB
10
1.6 MB
[stops: TypeError: unsupported operand type(s) for /: 'str' and 'int', line 5]
```

Rounding changes `total` to 10 (1 + 8 + 1). `to_kb("1308")` stops with a `TypeError` (a string divided by a number): the message shows the function got the wrong *type*.

**Make:** `size_label.py`: `size_label(42)` → `42 bytes`; `size_label(348706)` → `348 KB`; `size_label(1583269)` → `1.6 MB`. Each branch returns text; nothing prints inside.

## After Lesson 5: Back It Up and Prove It

**Read and predict** (`l05_practice_read.py`)

```text
2 different, 2 copies
```

1. Two different contents (`abc`, `abd`) and two repeats. 2. Whether this digest has already been seen. 3. See the output.

**Spot the mistake** (`l05_practice_mistake.py`)

```text
```

Then it stops with `TypeError: can only concatenate str (not "datetime.date") to str` on line 4.

1. A `datetime.date`, not text. 2. `TypeError` on line 4: can only concatenate str to str. 3. `"backup-" + str(day) + ".zip"` gives `backup-2026-09-14.zip`.

**Modify**

```python
import hashlib

contents = [b"abc", b"abd", b"abc", b"abc", b"abd"]
digests = []
copies = 0
for data in contents:
    digest = hashlib.sha256(data).hexdigest()
    if digest in digests:
        copies += 1
    else:
        digests.append(digest)
print(len(digests), "different,", copies, "copies")
print(digests[0][:8])

print(hashlib.sha256(b"ABC").hexdigest()[:8], "versus", digests[0][:8])
```

```text
2 different, 3 copies
ba7816bf
b5d4045c versus ba7816bf
```

Changing one letter's case changes the hash completely (different bytes), so the first two contents are then different from the `abc` copies.

**Make:** `dated_name.py`: `def backup_name(day): return "backup-" + str(day) + ".zip"`; `backup_name(datetime.date(2026, 9, 14))` is `backup-2026-09-14.zip`.

## After Lesson 6: Reading Your Own Data

**Read and predict** (`l06_practice_read.py`)

```text
[30.5, 45.5]
38.0
```

1. `["day", "ms"]`. 2. `-1` means the test failed; the `>= 0` test leaves it out. 3. `[30.5, 45.5]` and `38.0`.

**Spot the mistake** (`l06_practice_mistake.py`)

```text
```

Then it stops with `ValueError: could not convert string to float: 'ms'` on line 12.

1. `"ms"`, text. 2. `ValueError` on line 12: could not convert string to float: `'ms'`. 3. Skip the heading with `if row[0] != "day":`.

**Modify**

```python
import csv

with open("days.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["day", "ms"])
    writer.writerow(["Mon", 30.5])
    writer.writerow(["Tue", -1])
    writer.writerow(["Wed", 45.5])
    writer.writerow(["Thu", 60.0])
    writer.writerow(["Fri", -1])

good = []
with open("days.csv", newline="") as file:
    for row in csv.reader(file):
        if row[0] != "day" and float(row[1]) >= 0:
            good.append(float(row[1]))
print(good)
print(sum(good) / len(good))

highest = good[0]
for value in good:
    if value > highest:
        highest = value
print("Highest:", highest)

over = []
for value in good:
    if value > 40:
        over.append(value)
print("Over 40:", over)
```

```text
[30.5, 45.5, 60.0]
45.333333333333336
Highest: 60.0
Over 40: [45.5, 60.0]
```

With Thursday and Friday: good is `[30.5, 45.5, 60.0]`, average about 45.33.

**Make:** `failed_tests.py`: reads the sample log, counts rows and `-1`s, prints the percentage: 126 rows, 2 failed, 1.6%.

## After Lesson 7: What Does the Lab Cost to Run?

**Read and predict** (`l07_practice_read.py`)

```text
0.96 kWh
0.12
```

1. 0.16 (20 × 8 ÷ 1000). 2. kilowatt-hours; 0.12 is rounded to cents. 3. See the output.

**Spot the mistake** (`l07_practice_mistake.py`)

```text
```

Then it stops with `IndexError: list index out of range` on line 6.

1. `watts` has 3 items; `hours` has 2. 2. `IndexError` on line 6, when `i` is 2. 3. A CSV row carries a device's watts and hours together, so lists built from one row can't be different lengths.

**Modify**

```python
for rate in [0.12, 0.15]:
    watts = [20, 60, 250, 40]
    hours = [8, 5, 2, 24]
    total = 0
    for i in range(len(watts)):
        total += watts[i] * hours[i] / 1000
    print("Rate", rate, ":", round(total, 2), "kWh a day,", round(total * rate, 2), "dollars a day,", round(total * 365 * rate, 2), "dollars a year")
```

```text
Rate 0.12 : 1.92 kWh a day, 0.23 dollars a day, 84.1 dollars a year
Rate 0.15 : 1.92 kWh a day, 0.29 dollars a day, 105.12 dollars a year
```

With the three devices and `0.15`: the cost line prints `0.14`. With the fourth device (40 W × 24 h): 1.92 kWh a day.

**Make:** `my_room.py`: any four devices; kWh per day for each; the total; a 30-day cost; the rate stated and where it came from.

## After Lesson 8: Where Old Computers Go

**Read and predict** (`l08_practice_read.py`)

```text
Newest: 2022 age 4
Oldest age: 11
```

1. `1` (the year 2022). 2. The smallest year is the oldest device. 3. See the output.

**Spot the mistake** (`l08_practice_mistake.py`)

```text
Share working: 66.66666666666666
```

Then it stops with `NameError: name 'broken' is not defined` on line 8.

1. Line 8 fails: `broken` is not defined (`NameError`). 2. `Share working: 66.66666666666666`. 3. Count `broken` in the same loop.

**Modify**

```python
years = [2015, 2022, 2019, 2010]
THIS_YEAR = 2026

oldest = 0
total_age = 0
for i in range(len(years)):
    total_age += THIS_YEAR - years[i]
    if years[i] < years[oldest]:
        oldest = i
print("Oldest age:", THIS_YEAR - years[oldest])
print("Average age:", round(total_age / len(years), 1))
```

```text
Oldest age: 16
Average age: 9.5
```

Adding `2010`: the newest stays 2022; the oldest age becomes 16. With the original three years the average age is 7.3.

**Make:** `condition_percent.py`: the Lesson 8 `kinds` and `counts` method, with `round(count / len(conditions) * 100)` for each.

## After Lesson 9: Healthy Computing

**Read and predict** (`l09_practice_read.py`)

```text
2 of 4 days over an hour
5 hours 37 minutes
```

1. 146 and 138. 2. `% 60` is the minutes left over after whole hours. 3. See the output.

**Spot the mistake** (`l09_practice_mistake.py`)

```text
Average: 1.4041666666666666 hours
```

Then it stops with `NameError: name 'maximum' is not defined` on line 7.

1. `Average: 1.4041666666666666 hours`. 2. `NameError` on line 7: `maximum` was never made. 3. Loop with `maximum = video[0]`.

**Modify**

```python
video = [146, 8, 45, 138]

long_days = 0
total = 0
maximum = video[0]
for m in video:
    total += m
    if m > 140:
        long_days += 1
    if m > maximum:
        maximum = m
print(long_days, "of", len(video), "days over 140 minutes")
print("Average:", round(total / len(video)), "minutes")
print("Most:", maximum)
```

```text
1 of 4 days over 140 minutes
Average: 84 minutes
Most: 146
```

With 140: 1 of 4. The average is 84 minutes (84.25 rounded).

**Make:** `screen_goal.py`: seven made-up numbers, total in hours and minutes with `//` and `%`, the average, the days over the chosen goal, and a comment for the goal.

## After Lesson 10: Testing with Every Case

**Read and predict** (`l10_practice_read.py`)

```text
PASS count
FAIL last
PASS empty
```

1. `PASS label` when equal; `FAIL label` when not. 2. `last` fails. 3. The test is wrong: the last of `[10, 20, 30]` is 30.

**Spot the mistake** (`l10_practice_mistake.py`)

```text
```

Then it stops with `IndexError: list index out of range` on line 3.

1. It crashes on an empty list. 2. `IndexError` on line 3. 3. `if len(sizes) == 0: print("Biggest: no files")` before using `sizes[0]`.

**Modify**

```python
def check(label, actual, expected):
    """
    Print PASS or FAIL for one test.
    """
    if actual == expected:
        print("PASS", label)
    else:
        print("FAIL", label)


sizes = [10, 20, 30]
check("count", len(sizes), 3)
check("last", sizes[len(sizes) - 1], 30)
check("empty", len([]), 0)
check("sum of nothing", sum([]), 0)
check("deliberate failure", len(sizes), 4)
```

```text
PASS count
PASS last
PASS empty
PASS sum of nothing
FAIL deliberate failure
```

Fixing the expected value makes every test pass; the deliberate failure prints `FAIL deliberate failure`.

**Make:** A table of eight tests with *Expected* written first. Look for: an empty folder, a missing folder, a path to a file, two files with the same date, one file, and a tie rule stated (earlier or later wins).
