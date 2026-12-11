# Quick Build: Speed Log Summary — Marking Notes

**Module 5, after Lesson 4** · **Expectations:** A1.6, A2.3

Teacher-only. Do not publish or link from the site.

## Quick checklist

| Requirement | Look for |
|---|---|
| Header | Name, date, purpose |
| Count, total, average | An accumulator loop; average divided once, after the loop |
| Fastest and slowest | Own loop, not `min()`/`max()`; starts from a real element (`SPEEDS[0]` or index 0); keeps the index for the day |
| Day numbers | `index + 1` |
| Below target | A counter and a list of days built with `.append()` |
| Output | Clear, sensibly rounded (`:.2f` or `round()`) |
| Hand check | Expected numbers worked out first, pasted with the output |

## Check values

```text
Tests: 7
Average: 66.29 Mbps
Fastest: 110.0 Mbps (day 7)
Slowest: 8.75 Mbps (day 6)
Below 25 Mbps: 2 (days 4, 6)
```

Total: `464.0`. If day 1 becomes the slowest (say `5.0`), the average, the slowest line, and the below-target line all change; the fastest doesn't.

## Sample solution

`solutions/speed_log_summary.py` (run with Python 3.11; prints exactly the output above).

## Common problems

- `lowest = 0` (Lesson 4's Program A): the slowest comes out as `0`.
- Keeping the speed but not the index, so the day is missing or found with `.index()` (acceptable at Level 3, but say why the loop index is better: duplicates).
- Day numbers off by one (`day 5` for index 5).
- Average printed inside the loop (Lesson 4's Program B).
- Stretch: typed speeds appended as strings, so `total += speed` fails; `float()` must happen inside the `try`.
