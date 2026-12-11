# Module 6, Lesson 9 — Answers

**Lesson:** Healthy Computing · **Expectations:** A1.6, A2.3, A4.1, A4.4, D1.1, D1.2

Teacher-only. Do not publish or link from the site. Every output was produced by running the code with Python 3.11, on a sample folder built with the default seed (2026). A folder listing's **order** depends on the operating system; don't mark order.

The screen-time data is **made up**. The lesson is not medical advice.

## Review

1. `kinds` keeps each condition once; `conditions` has one per device.
2. It skips the heading row.
3. It starts at an index of a real element, so the first comparison uses real data. (A value of 0 would never be beaten by a size when 0 is the smallest.)

## Teach

Eyes: top of the screen at or just below eye level, an arm's length away, look away often (20-20-20). Neck and back: feet flat, back supported, screen straight ahead. Wrists: elbows near 90 degrees, wrists straight. Whole body: move and stretch. Effects (D1.1): eye strain, neck/back/wrist strain, low activity, and for some people less time with others. Measures (D1.2) can come from the student (setup, breaks), the lab (rules), the school (furniture), or a standard.

## Predict, Then Step

**`l09_screen_week.py`**

```text
Busiest day: 2026-08-03 548 minutes
Days over the goal: 1
```

1. `leisure` is gaming plus video; `day_total` adds school work. 2. No day can have fewer than 0 minutes. 3. See the output.

**`l09_averages.py`**

```text
Gaming: 1.5 hours a day
Video: 1.4 hours a day
```

1. Total gaming 629 minutes, total video 608. 2. The first `/` gives the average per day (minutes); the second turns minutes into hours.

## Investigate

**`l09_screen_report.py`** (`screen-time-sam.csv`, made up):

```text
92 days, from 2026-06-02 to 2026-09-01
Average: 5.8 hours a day
Busiest day: 2026-07-04 9.3 hours
Days with gaming and video over 4 hours: 31
```

1. The goal is personal (set by the person), not a medical limit. 2. The average hides the spread: a few very long days. 3. Why the time was spent, whether it was school work, how the person felt.

**Break reminder:** `WORK_SECONDS` and `LOOK_SECONDS`; `range(1, ROUNDS + 1)` counts rounds 1 to 3; it can't make you look away.

**Spot the problem**

*Program A* (`l09_mistake_hours.py`)

```text
Total: 37 hours
Average: 5 hours a day
```

1. The truth is 37.4 hours and 5.3 hours a day. `//` drops the fraction (37 and 5). Fix: `/` and `round(..., 1)`.

*Program B* (`l09_mistake_range.py`)

```text
Mon 9.133333333333333
Tue 3.716666666666667
Wed 3.7
```

Then it stops with `IndexError: list index out of range` on line 5.

2. `IndexError` on line 5, when `i` is 3. Fix: `range(len(days))`.
3. B stops; A keeps going with a wrong answer. A is more dangerous.

## Modify

```python
days = ["2026-08-03", "2026-08-04", "2026-08-05", "2026-08-06", "2026-08-07", "2026-08-08", "2026-08-09"]
school = [234, 45, 101, 65, 207, 147, 207]
gaming = [168, 170, 76, 68, 91, 43, 13]
video = [146, 8, 45, 138, 32, 47, 192]

for goal in [240, 180]:
    over = 0
    for i in range(len(days)):
        if gaming[i] + video[i] > goal:
            over += 1
    print("Goal", goal, "minutes: days over =", over)

least = 0
total_school = 0
for i in range(len(days)):
    total_school += school[i]
    if school[i] + gaming[i] + video[i] < school[least] + gaming[least] + video[least]:
        least = i
print("Least busy day:", days[least])
print("Average school:", round(total_school / len(days) / 60, 1), "hours a day")
```

```text
Goal 240 minutes: days over = 1
Goal 180 minutes: days over = 3
Least busy day: 2026-08-05
Average school: 2.4 hours a day
```

## Make

Marking: heading skipped, average and busiest day correct, days over a goal the student chose (with a reason), a reminder with named constants, three sentences that say what the report cannot tell. On `screen-time-sam.csv`: average 5.8 hours a day, busiest day 2026-07-04 at 9.3 hours.

## Exit ticket

```text
5 0
100.0
```

`5 0` and `100.0`. (`/` gives a float, so `100.0`.)

## Practice programs

See `practice-answers.md`.
