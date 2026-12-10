# Module 3 Practice — Answers

**Expectations:** A2.2, A2.3, A3.1, A3.2, A4.1, A4.4, B3.2, B4.5, C1.4

Teacher-only. Do not publish or link from the site. Timings vary by computer; the numbers shown are examples.

## After Lesson 1

**Read and predict** (`l01_practice_read.py`)

```text
Lap 1 of 4
Lap 2 of 4
Lap 3 of 4
Lap 4 of 4
Race over
```

1. 1, 2, 3, 4. 2. Five lines. 3. It isn't indented, so it runs once, after the loop.

**Spot the mistake** (`l01_practice_mistake.py`, typing `3`)

1. A string, `"3"`. 2. `TypeError: 'str' object cannot be interpreted as an integer`: `range()` needs a whole number. 3. `laps = int(input("How many laps? "))`: the five characters `int(` and `)`.

**Modify**

1. About twice as long, but not exactly: short timings are noisy. 2. `print(f"Counted to a million in {(end - start) * 1000:.0f} ms")`. 3. The three times differ a little; that's why Lesson 3 takes the median.

**Make** (`countdown_laps.py`)

```python
laps = int(input("How many laps? "))
for lap in range(laps, 0, -1):
    print("Laps left:", lap)
print("Finished!")
```

## After Lesson 2

**Read and predict** (`l02_practice_read.py`)

1. `big` is the counter; `total` is the accumulator.
2. | `size` | `total` | `big` |
   |---|---|---|
   | 120 | 120 | 1 |
   | 45 | 165 | 1 |
   | 300 | 465 | 2 |
   | 15 | 480 | 2 |
3. ```text
   Total MB: 480
   Big files: 2
   ```

**Spot the mistake** (`l02_practice_mistake.py`)

1. `0`: nothing in the loop adds to it. 2. `ZeroDivisionError: division by zero` on the last line. 3. Add `count += 1` inside the loop. Output then: `Average: 63.25`.

**Modify**

1. Two games over 100 minutes (120 and 150). 2. `Average: 88.0`. 3. `longest = 0` before the loop; `if g > longest: longest = g` inside; `150`.

**Make** (`steps_week.py`): a total, `total / 7`, and a counter with `if steps >= 10000:`.

## After Lesson 3

**Read and predict** (`l03_practice_read.py`)

1. 3 × 2 = 6 times.
2. 1 GB is 1000 MB, and each byte is 8 bits: 8000 megabits.
3. ```text
   1 GB at 10 Mbps: 800 s
   1 GB at 100 Mbps: 80 s
   ```

**Spot the mistake** (`l03_practice_mistake.py`)

1. `is_prime = True` is inside the loop, so it's reset on every pass. Only the last divisor, 8, decides the answer, and 8 doesn't divide 9.
2. d = 2: True; 3: False; 4: True; 5: True; 6: True; 7: True; 8: True.
3. Move `is_prime = True` above the `for`. Then 9 → False, 7 → True, 15 → False.

**Modify**

1. `range(1, 5)` for the rows. 2. `range(1, 7)` for the columns. 3. Inside the inner loop:

   ```python
   if row * col % 2 == 0:
       print(row * col, end="\t")
   else:
       print(".", end="\t")
   ```

**Make** (`fair_test.py`): three timed runs appended to a list (or three variables put in a list), `sort()`, then the middle item.

## After Lesson 4

**Read and predict** (`l04_practice_read.py`)

1. The mean of the three laptop times, 0.030. 2. The last line. 3. ```text
   Laptop: 0.030 s
   Phone:  0.060 s
   The laptop is 2.0 times as fast
   ```

**Spot the mistake** (`l04_practice_mistake.py`)

1. The function `time.perf_counter` itself, not a reading: there are no brackets, so it's never called.
2. `TypeError: unsupported operand type(s) for -: 'float' and 'builtin_function_or_method'`.
3. `start = time.perf_counter()`.

**Modify**

1. Usually the classroom computer, by 3–6 times over the browser. 2. The browser runs Python compiled to WebAssembly (32-bit), and lends it one core. 3. `print("Python:", platform.python_version())`.

**Make**: a row in `results.txt` with the place, machine, cores, and time, and a sentence that explains the difference with at least one correct term.

## After Lesson 5

**Read and predict** (`l05_practice_read.py`)

1. 5 times. 2. `6 weeks to save $200; you'll have $230` (the message still says $200 unless it's changed too). 3. `5 weeks to save $200; you'll have $200`.

**Spot the mistake** (`l05_practice_mistake.py`)

1. 0, 3, 6, 9, 12, 15, …: it skips past 10, so `count != 10` is always true. 2. `while count < 10:`. 3. `Reached 12`.

**Modify**

1. `battery -= 15`: the last line is `Hour 7: -5%`. A good question: should it print a negative percentage?
2. `while battery > 20:`, then `print("Warning: battery low")` after the loop.
3. `print("Lasted", hour, "hours")` after the loop.

**Make** (`guess_the_number.py`)

```python
secret = 13
guesses = 0
guess = 0
while guess != secret:
    guess = int(input("Guess (1 to 20): "))
    guesses += 1
print("Got it in", guesses, "guesses")
```

(Strong students add "higher" and "lower" hints.)

## After Lesson 6

**Read and predict** (`l06_practice_read.py`)

1. It makes the "random" numbers the same every run. 2. 0 or 1. 3. No: a new seed gives a different sequence, so you can only say it will be between 0 and 10. Output with seed 10: `Heads: 5 of 10`.

**Spot the mistake** (`l06_practice_mistake.py`, typing `2`)

1. A string, `"2"`. 2. `Waiting...` prints, then `TypeError: unsupported operand type(s) for +: 'float' and 'str'` on line 5: Python can't add a number of seconds to a piece of text. 3. `wait = float(input("Seconds to wait? "))`. The `while` loop then does nothing over and over until the time is up: a do-it-yourself `time.sleep()` (a "busy wait", which keeps a core busy the whole time).

**Modify**

1. `print(random.randint(1, 6) + random.randint(1, 6))`.
2. ```python
   rolls = 0
   total = 0
   while total != 12:
       total = random.randint(1, 6) + random.randint(1, 6)
       rolls += 1
   print(rolls, "rolls")
   ```
   About 36 rolls on average, but it varies a lot.
3. The rolls change every run. With seed 4: `2 3 1 6 4`, one per line.

**Make**: `if reaction < 0.1: print("Too soon! Did you press early?")`, `else:` print the time.

## After Lesson 7

**Read and predict** (`l07_practice_read.py`)

1. A decimal from 0 up to (but not including) 1. 2. About 5: a quarter of the time. 3. `Won 3 of 20 (15%)`.

**Spot the mistake** (`l07_practice_mistake.py`)

1. `None`: it shuffles the list in place. 2. `TypeError: 'NoneType' object is not subscriptable`. 3. `random.shuffle(songs)` on its own line, then `print("First song:", songs[0])`.

**Modify**

1. Yes: as percentages, the counts get closer to one sixth each. 2. `print(i + 1, counts[i], "#" * (counts[i] // 10))`. 3. `print(f"Sixes: {counts[5] / 600 * 100:.1f}%")` (with 600 rolls).

**Make** (`coin_streak.py`): a `streak` counter that resets to 0 on tails, and a `longest` best-so-far. With 100 flips the longest run of heads is usually 5 or 6, longer than most people guess.

## After Lesson 8

**Read and predict** (`l08_practice_read.py`)

1. Parameters `words` and `seconds`; it returns `words / seconds * 60`. 2. `90.0`. 3. ```text
   30.0
   90
   ```

**Spot the mistake** (`l08_practice_mistake.py`)

1. It needs two; it gets one. 2. The error only happens when line 6 runs; line 5 has already printed. 3. `print(speed(500, 4))`: `125.0`.

**Modify**

```python
def gb_to_mb(gb):
    return gb * 1000


def download_seconds(mb, mbps):
    return mb * 8 / mbps


print(gb_to_mb(2), "MB")
print(download_seconds(gb_to_mb(2), 100), "s")
```

`2000 MB` and `160.0 s`.

**Make**: a flow chart with a decision diamond (`done?`) and an arrow back, a running total and a count, and the average after the loop. The pseudocode should match it step for step.

## After Lesson 9

**Read and predict** (`l09_practice_read.py`)

1. Five rows after the starting values: `n` is 25, 12, 6, 3, 1. 2. `25`; `1`. 3. `5 1`.

**Spot the mistake** (`l09_practice_mistake.py`)

```text
10 Mbps
50 Mbps
100 Mbps
IndexError: list index out of range
```

1. 0, 1, 2, 3. 2. Index 3. 3. `range(len(speeds))`, or `for speed in speeds: print(speed, "Mbps")`.

**Modify**: prints `Average: 56.666666666666664`. A debug print (`print("DEBUG i =", i, "total =", total)`) shows `i` starts at 1, so 70 is never added. Fix: `range(len(scores))`; output `Average: 80.0`.

**Make**: one line per fix, such as `Debug print; range started at 1; changed to range(len(scores))`.
