# Module 2, Lesson 6 — Answers

**Lesson:** More Than Two Choices · **Expectations:** A1.4, A2.2, A4.1, C1.1

Teacher-only. Do not publish or link from the site.

## Review

1. `=` stores a value in a variable; `==` asks whether two values are equal.
2. `B`.
3. `14`.

## Teach (`l06_rate_drive.py`, typing `80`)

```text
Percent of the drive used? 80
Getting full
Rating done
```

## Predict, Then Step (`l06_wrong_order.py`, typing `95`)

```text
Percent of the drive used? 95
Getting full
```

1. `percent_used >= 75`, which is `True` for 95.
2. As above. Wrong: a drive 95% full is critical.
3. No. Anything 90 or more is also 75 or more, so the first test always catches it and the `elif` never runs. Put the strictest test first.

## Investigate

### and, or, not (`l06_and_or_not.py`)

```text
False
True
True
True
```

1. As above.
2. `and` is `True` only when both sides are `True`. `or` is `True` when at least one side is `True`.
3. `not` turns `True` into `False`, and `False` into `True`.

### Who is this computer for? (`l06_suits_who.py`, typing `4` and `16`)

```text
Cores? 4
RAM in GB? 16
Fine for school work and browsing
```

1. `cores >= 8` is `False`, so the whole `and` is `False`.
2. `cores >= 4` is `True`, and one `True` is enough for `or`. With 2 cores and 16 GB, `ram_gb >= 8` is `True`, so it still passes.
3. Answers vary.

### Spot the problem (`l06_mistake_or.py`, typing `no`)

```text
Is the computer plugged in? no
Good. Starting the update.
```

1. Python reads it as `(answer == "y") or ("yes")`. A non-empty string like `"yes"` counts as `True`, so the condition is always `True`.
2. `if answer == "y" or answer == "yes":`

## Modify

```python
if percent_used >= 100:
    print("FULL: nothing more will fit")
elif percent_used >= 90:
    print("CRITICAL: free up space now")
elif percent_used >= 75:
    print("Getting full")
elif percent_used < 25:
    print("Almost empty")
else:
    print("Plenty of space")
if percent_used > 75 and free_gb < 20:
    print("Warning: less than 20 GB free")
```

With 80 and 15: `Getting full`, then `Warning: less than 20 GB free`. The `FULL` test must come before the `CRITICAL` one.

## Make

`drive_check.py` version 2 adds `CRITICAL` (90 or more), `LOW` (75 or more), and `OK`, each with advice, and was tested with 95, 80, and 30 before the real line was put back.

## Exit Ticket

```text
Low
```

`percent_free` is 12.0. `12.0 < 10` is `False`; `12.0 < 25 and 250 < 500` is `True`.
