# Quick Build: Study Timer — Marking Notes

**Module 3, after Lesson 5** · **Expectations:** A2.2

Teacher-only. Do not publish or link from the site.

## Quick checklist

| Requirement | Look for |
|---|---|
| Header | Name, date, purpose |
| Constants | Work time, break time, and seconds per "minute" (tiny for testing) |
| Sessions | `int(input(...))`, then a `while` loop with a session counter |
| Countdown | A second `while` loop counting minutes down, with `time.sleep(SECONDS_PER_MIN)` |
| Messages | A message at least every 5 minutes of work; a break message between sessions, not after the last |
| Summary | Sessions done and total minutes of study |
| Output comment | A test run pasted at the bottom |

## Check values

| Sessions | Break messages | Final line |
|---|---|---|
| 1 | 0 | `Done: 1 sessions, 25 minutes of study.` |
| 2 | 1 | `Done: 2 sessions, 50 minutes of study.` |
| 3 | 2 | `Done: 3 sessions, 75 minutes of study.` |

(Wording varies; "1 sessions" is fine for a Quick Build, and a Level 4 detail if fixed.)

## Levels

- **Level 3:** correct countdown, breaks only between sessions, and a correct total, with `while` loops and constants; tested with 1 and 3 sessions.
- **Level 4:** also a useful extra, such as a long break after every fourth session, or asking again until the number of sessions is sensible (Lesson 5's *ask until valid* pattern); a comment explains how the test constant made testing possible.
- **Level 1–2:** an extra break after the last session, a countdown that never ends or skips a number, or no test constant (so it was never really tested).

## Common slips

- A break after the last session: the session counter goes up after the break check, or there's no check at all.
- Forgetting to change the countdown variable: an infinite loop. Students should know to press Stop.
- `time.sleep(60)` hard-coded, so the program can't be tested in class.
- `minutes_left % 5 == 0` checked after decreasing, so the messages are off by one (24, 19, …). Either is acceptable if consistent.

## Sample solution

```python
# Study Timer
# Name: Sample Solution
# Date: 2026-12-10
# Counts down work and break periods and keeps a session count.

import time

WORK_MIN = 25
BREAK_MIN = 5
SECONDS_PER_MIN = 0.01   # 60 for real use; tiny for testing

sessions = int(input("How many study sessions? "))
done = 0

while done < sessions:
    print(f"--- Session {done + 1} of {sessions}: work ---")
    minutes_left = WORK_MIN
    while minutes_left > 0:
        if minutes_left % 5 == 0:
            print(f"{minutes_left} min of work left")
        time.sleep(SECONDS_PER_MIN)
        minutes_left -= 1
    done += 1
    if done < sessions:
        print(f"Break! {BREAK_MIN} minutes")
        minutes_left = BREAK_MIN
        while minutes_left > 0:
            time.sleep(SECONDS_PER_MIN)
            minutes_left -= 1

print(f"Done: {done} sessions, {done * WORK_MIN} minutes of study.")
```

Output with 2 sessions (the test constant makes it finish in about a second):

```text
How many study sessions? 2
--- Session 1 of 2: work ---
25 min of work left
20 min of work left
15 min of work left
10 min of work left
5 min of work left
Break! 5 minutes
--- Session 2 of 2: work ---
25 min of work left
20 min of work left
15 min of work left
10 min of work left
5 min of work left
Done: 2 sessions, 50 minutes of study.
```
