# Quick Build: Battery Life Estimator — Marking Notes

**Module 2, after Lesson 5** · **Expectations:** A1.1, A2.1, A2.2, B1.3

Teacher-only. Do not publish or link from the site.

## Quick checklist

| Requirement | Look for |
|---|---|
| Header and IPO chart | Name, date, purpose; an IPO chart in comments that matches the program |
| Input | Two `input()` calls, both converted with `float()` |
| Impossible values | `if draw_w <= 0:` (not `< 0` and not `== 0`) with a friendly message, and no calculation in that case |
| Hours | One decimal place |
| Hours and minutes | Whole hours, and minutes from 0 to 59 |
| School day | A second `if`/`else` comparing with 6.5 hours |
| Output comment | Three runs pasted, including a 0 W run |

## Check values

| Capacity (Wh) | Draw (W) | Hours | Hours and minutes |
|---|---|---|---|
| 56 | 15 | 3.7 | 3 h 44 min |
| 56 | 7 | 8.0 | 8 h 0 min |
| 50 | 20 | 2.5 | 2 h 30 min |
| 56 | 0 | — | friendly message |
| 56 | −5 | — | friendly message |

## Levels

- **Level 3:** correct hours and minutes, a friendly message for 0 or less, a school-day suggestion, and a matching IPO chart.
- **Level 4:** also checks the capacity (0 or less), and tests reading, video, and gaming draws, compared in a comment.
- **Level 1–2:** crashes on 0, wrong minutes (e.g. `3 h 73 min` from using the decimal part as minutes), or no IPO chart.

## Common slips

- `hours % 1 * 100` for minutes (gives hundredths of an hour, not minutes). Minutes must be `× 60`.
- `if draw_w == 0:` misses negative values; `< 0` misses 0 (the Lesson 8 boundary bug).
- Students who know `try`/`except` may use it for words; not required until Lesson 7.
- Because `elif` comes in Lesson 6, a capacity check here is usually a separate `if`/`else` or a nested `if`. Accept either.

## Sample solution

```python
# Battery Life Estimator (Quick Build, Module 2 Lesson 5)
# Name: Sample Solution
# Date: 2026-12-10
# Estimates how long a laptop battery lasts.
#
# Input:   battery capacity (Wh), power draw (W)
# Process: hours = capacity / draw; whole hours and minutes;
#          compare with a 6.5-hour school day
# Output:  hours, hours and minutes, and a suggestion

SCHOOL_DAY_HOURS = 6.5

print("=== Battery Life Estimator ===")
capacity_wh = float(input("Battery capacity in Wh? "))
draw_w = float(input("Power draw in W? "))
print()

if draw_w <= 0:
    print("A laptop always uses some power. Please enter a power draw above 0 W.")
else:
    hours = capacity_wh / draw_w
    total_minutes = int(hours * 60)
    print(f"About {hours:.1f} hours ({total_minutes // 60} h {total_minutes % 60} min) of use.")
    if hours >= SCHOOL_DAY_HOURS:
        print("Enough for a 6.5-hour school day.")
    else:
        print("Not enough for a 6.5-hour school day: plug in at lunch.")
```

Output (typing `56`, then `15`):

```text
=== Battery Life Estimator ===
Battery capacity in Wh? 56
Power draw in W? 15

About 3.7 hours (3 h 44 min) of use.
Not enough for a 6.5-hour school day: plug in at lunch.
```
