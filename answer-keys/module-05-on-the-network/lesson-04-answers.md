# Module 5, Lesson 4 — Answers

**Lesson:** How Far Away Is That Server? · **Expectations:** A1.6, A2.3, A4.1, A4.4

Teacher-only. Do not publish or link from the site.

## Review

1. Turns a name such as `python.org` into an IP address (the internet's phone book).
2. `.append()` changes the list and gives back `None`, so `results` becomes `None`. Write `results.append(site)`.
3. `start = time.perf_counter()` before, then `time.perf_counter() - start` after (seconds; multiply by 1000 for milliseconds).

## Teach

`l04_response_timer.py` runs only on a real computer; the times change every run.

**`l04_total_average.py`**

```text
Total: 120.0
Average: 30.0
```

## Predict, Then Step (`l04_lowest_highest.py`)

1. Both are `31.5` (`times[0]`).
2. Trace table:

| `t` | `lowest` | `highest` |
|---|---|---|
| 31.5 | 31.5 | 31.5 |
| 18.0 | 18.0 | 31.5 |
| 44.25 | 18.0 | 44.25 |
| 26.25 | 18.0 | 44.25 |

3. `Fastest: 18.0 Slowest: 44.25`

## Investigate

**Which site was fastest?** (`l04_which_site.py`): `Fastest: school.example.ca 12.5 ms`.

1. An index.
2. The index finds both the time and the site in the parallel list; a time alone can't tell you which site it was.
3. Change `<` to `>` (and rename `best` to `worst`): `games.example.com 48.0 ms`.

**Python's own tools** (`l04_builtins.py`)

```text
18.0 44.25 120.0
[18.0, 26.25, 31.5, 44.25]
[31.5, 18.0, 44.25, 26.25]
```

1. Smallest, largest, and total of a list. Writing the loop first shows how they work, the curriculum asks for it (A2.3), and the loop can also find *which* element, which `min()` alone can't.
2. No: the last line shows `times` in its original order. `sorted()` makes a new list.

**`l04_count_slow.py`**: `2 of 4 over 30 ms`.

**Spot the problem**

- Program A (`l04_mistake_start_zero.py`): `Fastest: 0`. No time is less than 0, so `lowest` never changes; 0 isn't in the list. Fix line 2: `lowest = times[0]`.
- Program B (`l04_mistake_average_inside.py`): three lines, `Average: 10.0`, `Average: 16.666666666666668`, `Average: 30.0`. Line 5 is inside the loop; unindent it so it runs once after the loop (`Average: 30.0`).
- Question 3 as given in the plan.

## Modify

1. `3 of 4 over 25 ms`.
2. One time is under 20 ms (`18.0`): a second counter with `if t < 20:`.
3. `slow_times = []` before the loop and `slow_times.append(t)` inside the `if`: `[31.5, 44.25]` (with `LIMIT = 30`).

## Make

See `quick-build-speed-log-summary-marking.md`.

## Exit Ticket

```text
120 68.75
```

`best` is the highest; `275 / 4` is `68.75`.
