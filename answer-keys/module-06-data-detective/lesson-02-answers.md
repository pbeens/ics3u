# Module 6, Lesson 2 — Answers

**Lesson:** Counting and Comparing · **Expectations:** A1.6, A2.3, A3.1, A4.1, A4.4

Teacher-only. Do not publish or link from the site. Every output was produced by running the code with Python 3.11, on a sample folder built with the default seed (2026). A folder listing's **order** depends on the operating system; don't mark order.

## Review

1. `entry.is_file()` asks whether the entry is a file (not a folder). `entry.stat().st_size` is its size in bytes.
2. A `lowest` that starts at `0` can never be beaten by a real time (nothing is below 0), so it would report 0. Starting from the first element means the answer always comes from the data.
3. `sizes[names.index("c")]` is `sizes[2]`, which is `30`.

## Teach

**`l02_walk_totals.py`** (on the classroom computer):

```text
157 files, 6945089 bytes
Biggest: game-patch.bin 1583269 bytes
Oldest: old-notes-9.txt 2018-08-06
```

157, not 156: the hidden `.sample-folder` marker file is counted too. `folder`, `subfolders`, and `files` are the folder being visited, its sub-folder names, and its file names. `names[7]`, `sizes[7]`, and `stamps[7]` are the same file (parallel lists). `biggest` and `oldest` are indexes.

## Predict, Then Step

**Count and total** (`l02_totals.py`)

```text
5 files, 1444262 bytes
Average: 288852 bytes
```

1. `count` is 5, `total` is 1444262, `average` is 288852 (`//` drops the fraction).
2. Dividing inside the loop would divide by a changing count; the average needs the final total and count, once.

**Biggest** (`l02_biggest.py`)

```text
Biggest: track-05.wav 381996
Found at index 2
```

1. `biggest` is `0` after the first pass (nothing bigger than itself), then `2` from the third pass on, and stays `2`.
2. It prints the index `2`. The size is `sizes[biggest]`; the name is `names[biggest]`.

## Investigate

**The oldest file** (`l02_oldest.py`)

```text
Oldest: track-08.wav
Its timestamp: 1667078190
```

1. An older file has a *smaller* timestamp (fewer seconds since 1970), so the test is `<`. The biggest has the *largest* size, so `>`.
2. `oldest = 0` is an index, and `stamps[0]` is a real value, so the first comparison is fair. The warning in Module 5 was about starting the *value* at 0.
3. 1667078190 ÷ 31,536,000 is about 52.9 years after 1970: the year 2022 (Oct 30, 2022).

**Search** (`l02_search.py`)

```text
track-05.wav is at index 2 and is 381996 bytes
```

1. `found = -1` means "not found yet". `-1` can never be a real index.
2. With `"track-99.wav"`: `track-99.wav is not in the list`, from the `if found == -1` branch.
3. It comes after the loop so it runs once, when the whole list has been checked. Inside the loop it would run for every non-matching name.

**Count by type** (`l02_types.py`)

```text
['.png', '.txt', '.wav', '.py']
[3, 2, 1, 1]
```

1. Both run only when `kind` isn't in `kinds` yet (the first time a type is seen), and they run together so the two lists stay the same length.
2. `kinds.index(kind)` is where that type sits. The same number picks its count in `counts`, so `counts[kinds.index(kind)] += 1` adds to the right one.
3. `kinds[i]` and `counts[i]` describe the same type: parallel lists.

**Spot the problem**

*Program A* (`l02_mistake_smallest.py`)

```text
Smallest: 0
```

1. `smallest` starts at `0`, and no size is below 0, so it never changes. Start with `smallest = sizes[0]`. A logic error: the program runs.

*Program B* (`l02_mistake_search.py`)

```text
track-03.wav is not here
Found track-03.wav
track-03.wav is not here
```

2. The `else` runs for every name that isn't the wanted one (the first and third). Fix: set `found = False`, change it to `True` in the `if`, and print "is not here" once after the loop if it is still `False`.
3. Both are logic errors. Neither crashes.

## Modify

On the five music files:

```python
names = ["track-01.wav", "track-03.wav", "track-05.wav", "track-07.wav", "track-08.wav"]
sizes = [348706, 125814, 381996, 219646, 368100]
count = 0
total = 0
big = 0
smallest = 0
for i in range(len(sizes)):
    count += 1
    total += sizes[i]
    if sizes[i] > 300000:
        big += 1
    if sizes[i] < sizes[smallest]:
        smallest = i
print(count, "files,", total, "bytes")
print("Average:", round(total / count / 1000, 1), "KB")
print("Over 300000 bytes:", big)
print("Smallest:", names[smallest])
```

```text
5 files, 1444262 bytes
Average: 288.9 KB
Over 300000 bytes: 3
Smallest: track-03.wav
```

## Make

Plan on paper: three lists (types, counts, byte totals); a new type appends to all three; a known type adds to the count and total at `kinds.index(kind)`; no extension is `(none)`. The sample solution is `solutions/extension_report.py`; marking notes are in `quick-build-extension-report-marking.md`.

## Exit ticket

```text
2 0
```

`2 0`: two sizes are over 100 (220 and 1308), and the smallest is 0. Common wrong answer: `3 0` (counting 100 or more) or `2 54` (the smallest non-zero).

## Practice programs

See `practice-answers.md`.
