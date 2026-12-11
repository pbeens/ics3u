# Module 6, Lesson 6 — Answers

**Lesson:** Reading Your Own Data · **Expectations:** A1.6, A2.3, A3.1, A4.1, A4.4

Teacher-only. Do not publish or link from the site. Every output was produced by running the code with Python 3.11, on a sample folder built with the default seed (2026). A folder listing's **order** depends on the operating system; don't mark order.

## Review

1. `"a"` adds to the end of the file; `"w"` erases it first.
2. `stamp[:4]` is `"2026"`; `stamp[11:13]` is `"19"`.
3. From the sample folder, made on 2026-09-15 (the date in the name).

## Teach

`l06_analyze_log.py` on the sample log (`l06_make_sample_log.py` first):

```text
126 rows, 2 failed
Average by hour (ms):
  07:00    24.9
  12:00    26.0
  16:00    27.1
  19:00    74.6
  21:00    84.4
  23:00    25.9
Slowest hour: 21:00, 84.4 ms
Fastest hour: 07:00, 24.9 ms
```

The slowest hours are in the evening (19:00 and 21:00); a likely cause is everyone streaming at home. A family could schedule big downloads in the morning.

## Predict, Then Step

**`l06_read_log.py`**

```text
4 rows
[24.1, 88.5, -1.0, 97.2]
```

1. More rows are written than end up in the lists, because the heading row is skipped. 2. `row[2]` is text; `times[0]` is a number (a float). 3. See the output: `-1` becomes `-1.0`.

## Investigate

**`l06_by_hour.py`**

```text
07 23.9
19 89.9
21 99.8
Slowest hour: 21
```

1. `"19"`: characters 11 and 12 of `"2026-11-02 19:00"` (counting from 0). 2. `hours` holds the hours seen, `totals` the sum of good times for each, `counts` how many; same index, same hour. 3. The test comes first, so the `-1` is never added. 4. The same highest-so-far loop as Lesson 2, over the averages.

**Spot the problem**

*Program A* (`l06_mistake_text.py`)

```text
```

Then it stops with `TypeError: unsupported operand type(s) for +=: 'int' and 'str'` on line 13.

1. `TypeError` on line 13: `row[2]` is text (`"ms"` in the first row, `"24.1"` in the others), and `total` is a number. Two fixes: convert with `float(row[2])`, and skip the heading row (`if row[0] != "time"`), because `float("ms")` would be a `ValueError`.

*Program B* (`l06_mistake_failures.py`)

```text
Average: 20.0 ms
Slowest: 30.0 ms
```

2. The three good tests average 27.0 ms ((24 + 30 + 27) ÷ 3). The program prints 20.0 because the `-1` was added in and the count includes the failed test. Fix: leave `-1` out of both the total and the count. (The slowest line is right here, but `min()` would have returned `-1`.) 3. A: run-time error; B: logic error.

## Modify

```python
stamps = ["2026-11-02 07:00", "2026-11-02 19:00", "2026-11-02 21:00", "2026-11-03 07:00",
          "2026-11-03 19:00", "2026-11-03 19:00", "2026-11-03 21:00", "2026-11-04 07:00", "2026-11-04 12:00"]
times = [24.1, 88.5, 97.2, 21.0, -1, 91.3, 102.4, 26.5, 30.0]
hours = []
totals = []
counts = []
for i in range(len(times)):
    if times[i] >= 0:
        hour = stamps[i][11:13]
        if hour not in hours:
            hours.append(hour)
            totals.append(0)
            counts.append(0)
        where = hours.index(hour)
        totals[where] += times[i]
        counts[where] += 1
slowest = 0
fastest = 0
for i in range(len(hours)):
    average = totals[i] / counts[i]
    print(hours[i], counts[i], "good tests,", round(average, 1))
    if average > totals[slowest] / counts[slowest]:
        slowest = i
    if average < totals[fastest] / counts[fastest]:
        fastest = i
print("Slowest hour:", hours[slowest])
print("Fastest hour:", hours[fastest])
```

```text
07 3 good tests, 23.9
19 2 good tests, 89.9
21 2 good tests, 99.8
12 1 good tests, 30.0
Slowest hour: 21
Fastest hour: 07
```

Adding the 12:00 row adds a fourth hour in the list (with one test); the slowest and fastest don't change.

## Make

`slowest_hour.py`: on the sample log it should print `126 rows, 2 failed`, slowest `21:00, 84.4 ms`, fastest `07:00, 24.9 ms`. Marking: the heading row skipped, `float()`, failures left out of the averages, a plain-words conclusion.

## Exit ticket

```text
19
20
2026-11-02
```

`19`, then `20`, then `2026-11-02`. A common slip is `"19" + 1`, which is a `TypeError`: the slice is text, so it needs `int()` first.

## Practice programs

See `practice-answers.md`.
