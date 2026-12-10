# Module 2, Lesson 8 — Answers

**Lesson:** Testing with a Test Plan · **Expectations:** A4.1, A4.5, B4.4

Teacher-only. Do not publish or link from the site.

## Review

1. `Done` only (the `print` in the `try` never runs). If there's an `except ValueError` with a message, that message comes first.
2. `>` is "greater than"; `>=` is "greater than or equal to". They differ only when the two values are equal.
3. Syntax, run-time, and logic errors. Python finds syntax errors before running.

## Teach: the buggy rater (`l08_rate_drive_buggy.py`)

| # | Type | Input | Expected | Actual | Pass/Fail |
|---|---|---|---|---|---|
| 1 | Normal | 50 | OK | OK | Pass |
| 2 | Normal | 95 | CRITICAL | CRITICAL | Pass |
| 3 | Boundary | 74.9 | OK | OK | Pass |
| 4 | Boundary | 75 | LOW | LOW | Pass |
| 5 | Boundary | 90 | CRITICAL | LOW | **Fail** |
| 6 | Boundary | 100 | CRITICAL | CRITICAL | Pass |
| 7 | Invalid | `full` | Please type a number. | Please type a number. | Pass |
| 8 | Invalid | 120 | Impossible: a drive is 0 to 100% used. | CRITICAL | **Fail** |

## Predict, Then Step (`l08_rate_drive_fixed.py`, typing `90`)

```text
Percent used? 90
CRITICAL
```

1. `>` became `>=`, so exactly 90 is CRITICAL.
2. Line 5 (with line 6): values below 0 or above 100 are caught first.
3. `-5`: lines 3, 4, 5, 6 run. Output: `Impossible: a drive is 0 to 100% used.`

## Investigate (`l08_battery_buggy.py`, typing `50` and `0`)

```text
Battery capacity in Wh? 50
Power draw in W? 0
ZeroDivisionError: float division by zero
```

(The exact wording of the message depends on the Python version.)

1. `0 < 0` is `False`, so the `else` runs and divides by zero. There's no `except ZeroDivisionError`.
2. `if draw_w <= 0:`
3. Example test plan for the fixed program:

| # | Type | Input (Wh, W) | Expected |
|---|---|---|---|
| 1 | Normal | 50, 10 | About 5.0 hours |
| 2 | Normal | 60, 15 | About 4.0 hours |
| 3 | Boundary | 50, 0 | Power draw must be more than 0 W. |
| 4 | Boundary | 50, 0.1 | About 500.0 hours |
| 5 | Invalid | `lots`, — | Numbers only. |
| 6 | Invalid | 50, -5 | Power draw must be more than 0 W. |

## Modify

1. 74.9 gives `OK`; 75 `LOW`; 90 `CRITICAL`; 100 `CRITICAL`.
2. ```python
   elif percent_used >= 50:
       print("FINE")
   else:
       print("PLENTY")
   ```
   in place of the `else: print("OK")`. Boundary tests: 50 (`FINE`) and 49.9 (`PLENTY`).
3. `0` is possible (an empty drive), so it should print `PLENTY` (or `OK` before the change). It does.

## Make

A test plan of eight or more rows for the student's own `drive_check.py`, with every boundary in their rules, 0 and 100, and at least two invalid inputs. The Expected column must be filled in before running. Look for a retest after any fix.

## Exit Ticket (`l08_exit_ticket.py`)

1. Boundaries: 2 (`Still new`), 3 (`Check its health`), 4 (`Check its health`), 5 (`Time to replace`). Also 0 (`Still new`), and a negative age, which the program wrongly accepts as `Still new`.
2. Example: `old` gives `ValueError: invalid literal for int() with base 10: 'old'`, a crash, because there's no `try`.
