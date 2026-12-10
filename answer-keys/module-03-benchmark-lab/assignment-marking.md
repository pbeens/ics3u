# Module 3 Assignment: Typing Speed Test — Marking Notes

**Expectations:** A2.2, A2.3, A3.1, A3.2, B2.1, B2.4, C1.2, C1.4

Teacher-only. Do not publish or link from the site.

## Part A (`m03_assignment_read.py`)

1. 8 times for each call: `range(len(target))`, and every target here is 8 characters. The loop checks every character the user *should* have typed, whatever they actually typed.
2. `100%`
3. `75%`. `i` = 6 and 7 (`u` against `p`, and `p` against `u`): 6 of 8 correct.
4. `50%`. Without `i < len(typed)`, `typed[4]` would raise `IndexError: string index out of range` on line 4, because `"fast"` has only indexes 0 to 3. (`and` stops at the first `False`, so `typed[i]` is never checked.)
5. `100.0`: every character of the target matches, and the extra `s` is never looked at. That's unfair the other way: extra characters cost nothing. A fix: divide by the longer of the two lengths, `max(len(target), len(typed))`, so `cpus` scores 75%.
6. `50%`.

   | `i` | `target[i]` | `typed[i]` | Match? | `correct` |
   |---|---|---|---|---|
   | 0 | `f` | `f` | Yes | 1 |
   | 1 | `a` | `a` | Yes | 2 |
   | 2 | `s` | `s` | Yes | 3 |
   | 3 | `t` | `t` | Yes | 4 |
   | 4 | space | `c` | No | 4 |
   | 5 | `c` | `p` | No | 4 |
   | 6 | `p` | `u` | No | 4 |
   | 7 | `u` | (none: `i < len(typed)` is false) | No | 4 |

   One missing character shifts everything after it, so every later character is compared with the wrong one. Real typing tests compare word by word, or use a smarter matching algorithm.

## Part B checklist

| Requirement | Look for |
|---|---|
| Header | Name, date, and a sentence about the program |
| DONE functions | `accuracy()` and `count_words()` unchanged |
| `words_per_minute()` | `if seconds < 1: return 0`, otherwise `words / seconds * 60`. Check: `(10, 30)` → `20.0`; `(10, 0.5)` → `0` |
| `one_round()` | `random.choice(SENTENCES)`; `time.perf_counter()` before and after `input()`; calls `count_words()`, `words_per_minute()`, and `accuracy()`; prints WPM and accuracy, rounded; returns the WPM |
| Main loop | A `for` loop over `range(ROUNDS)` (or `range(1, ROUNDS + 1)`); a best-so-far variable; the best printed after the loop |
| Comments | Anything not obvious explained |

Test by running it: type one sentence correctly, one with a mistake, and press Enter at once on the third (the WPM should be 0, not an enormous number).

## Part C checklist

- Rounded boxes for start and end, rectangles for steps, slanted boxes for input and output, diamonds for decisions (Lesson 8).
- The rounds loop: a *more rounds?* diamond with an arrow back.
- Inside the loop: choose a sentence, show it, time the typing, work out WPM and accuracy, show them, and a *faster than best?* decision.
- The final output of the best WPM.
- If the program changed: the original chart plus one sentence on what changed and why. Don't penalize a plan that differs from the program when the change is explained.

## Part D checklist

- At least two computers, each with what it is, `platform.machine()`, `os.cpu_count()`, and the median of three runs for each test.
- A five-to-seven-sentence explanation with at least four terms used correctly.
- One sentence on fairness (same code, other programs closed, median of three) and one on what could still be unfair (background updates, different Python versions, a laptop on battery, a shared computer in Colab).
- Strong reports notice that the tests don't all change by the same ratio (the string test especially), and suggest why.

## Levels

| | Level 3 looks like | Level 4 adds |
|---|---|---|
| Knowledge (Part A) | All six answers correct, with the trace table for question 6 | Clear reasons, and a working fix for question 5 |
| Application (Part B) | Every TODO correct; the program runs three rounds and prints the best | Neat output, and evidence of testing (`words_per_minute` checks, an instant-Enter test) |
| Thinking (C and D) | A flow chart with the loop and both decisions; two computers, medians, a reasoned explanation | The flow chart matches the program or explains the change; the report names a real source of unfairness, with evidence |
| Communication | Header comment, clear names, four terms used correctly | Consistent comments and names; a report another student could repeat |

## Common slips

- `return words / seconds * 60` with no check: an instant Enter gives a huge WPM (or a `ZeroDivisionError` if the time rounds to 0).
- Timing starts *before* the sentence is shown, or after `input()`: the timer must wrap the `input()` call only.
- `best` reset to 0 inside the loop, so only the last round counts (the Lesson 2 accumulator bug).
- Calling `one_round()` but not storing what it returns.
- Counting the words in what the user typed instead of the target sentence. Either can be defended; ask the student which they chose and why.
- Part D with one computer run three times. Two different computers are required.

## Sample solution

```python
# Typing Speed Test (Module 3 Assignment)
# Name: Sample Solution
# Date: 2026-12-10
# Shows a random sentence, times the user typing it, and reports words
# per minute and accuracy over several rounds, then the best speed.

import random
import time

SENTENCES = [
    "the quick brown fox jumps over the lazy dog",
    "a benchmark is a loop with a stopwatch around it",
    "python runs one line at a time on one core",
    "every byte on the drive is eight bits",
    "the browser lends python a single core",
]
ROUNDS = 3


def accuracy(target, typed):
    """
    DONE. Return the percentage of characters typed correctly.
    """
    correct = 0
    for i in range(len(target)):
        if i < len(typed) and typed[i] == target[i]:
            correct += 1
    return correct / len(target) * 100


def count_words(text):
    """
    DONE. Return the number of words in text.
    """
    return len(text.split())


def words_per_minute(words, seconds):
    """
    Return the words per minute.
    If seconds is less than 1, return 0: nobody types a sentence that
    fast, so the timer must have gone wrong.
    """
    if seconds < 1:
        return 0
    return words / seconds * 60


def one_round(round_number):
    """
    Run one round, then return the words per minute.
    """
    target = random.choice(SENTENCES)
    print()
    print(f"Round {round_number}. Type this, then press Enter:")
    print("  " + target)
    start = time.perf_counter()
    typed = input("> ")
    seconds = time.perf_counter() - start
    wpm = words_per_minute(count_words(target), seconds)
    acc = accuracy(target, typed)
    print(f"Time: {seconds:.1f} s · Speed: {wpm:.0f} WPM · Accuracy: {acc:.0f}%")
    return wpm


# ===== Main program =====
print("=== Typing Speed Test ===")
best = 0
for round_number in range(1, ROUNDS + 1):
    wpm = one_round(round_number)
    # Keep the fastest round
    if wpm > best:
        best = wpm
print()
print(f"Best: {best:.0f} WPM")
```

A test run (typed input shown after each `>`; times are real typing):

```text
=== Typing Speed Test ===

Round 1. Type this, then press Enter:
  a benchmark is a loop with a stopwatch around it
> a benchmark is a loop with a stopwatch around it
Time: 9.8 s · Speed: 61 WPM · Accuracy: 100%

Round 2. Type this, then press Enter:
  every byte on the drive is eight bits
> every byte on the drive is eihgt bits
Time: 7.1 s · Speed: 68 WPM · Accuracy: 95%

Round 3. Type this, then press Enter:
  the browser lends python a single core
>
Time: 0.4 s · Speed: 0 WPM · Accuracy: 0%

Best: 68 WPM
```

Checked: `words_per_minute(10, 30)` gives `20.0` and `words_per_minute(10, 0.5)` gives `0`; the round 2 accuracy is 35 of 37 characters, 94.6%, shown as `95%`.

## Sample benchmark report

| Computer | Machine | Cores | Counting (s) | Strings (s) | Primes (s) |
|---|---|---|---|---|---|
| Classroom Mac | arm64 | 10 | 0.007 | 0.003 | 0.026 |
| Browser (same Mac) | wasm32 | 1 | 0.030 | 0.015 | 0.110 |

Example explanation (Level 4): "The classroom computer ran every test about four times as fast as the browser, even though it's the same computer. In the classroom, the Python interpreter runs directly on the CPU. In the browser, Python has been compiled to WebAssembly, which is safer but slower, and the browser lends it only one core. The extra nine cores didn't help the classroom computer, because each test is a single loop that runs on one core. I used the median of three runs for each test so that one slow run didn't change the result, and closed my other programs. It still isn't perfectly fair: the browser's stopwatch is less precise, and a background update could have slowed one set of runs."

(Browser figures are illustrative: students record their own.)
