# Module 3, Lesson 8 — Answers

**Lesson:** Plan It, Then Wrap It · **Expectations:** A3.2, B2.1, B2.4

Teacher-only. Do not publish or link from the site.

## Review

1. Adds 1 to the item at index 2 of `counts`.
2. `total` was the accumulator; `best` was the best so far.
3. Any four, such as `print()`, `input()`, `int()`, `float()`, `round()`, `len()`, `min()`, `sum()`, `os.cpu_count()`, `time.perf_counter()`, `random.randint()`.

## Teach: Plan It

Flow chart to code (best of five, Lesson 6): the first rectangle is `best = 10.0` and `total = 0`; the `round <= 5?` diamond is the `for` loop; the slanted boxes are `input()` and the final `print()`; `reaction < best?` is the `if`.

Pseudocode for *ask until valid* (Lesson 5), for example:

```text
SET cores TO 0
WHILE cores <= 0
    ASK "How many cores?"
    IF the answer isn't a whole number THEN SHOW "Please type a whole number"
    ELSE IF cores <= 0 THEN SHOW "Cores must be more than 0"
SHOW "Thanks", cores
```

## Predict, Then Step: Functions

### `l08_def_basic.py`

1. Line 5 runs first. Lines 1–2 only *define* the function; its body runs when it's called.
2. `name` is `"Counting"` and `seconds` is `0.0421`.
3. ```text
   Counting    0.042 s
   Primes      0.300 s
   ```

### `l08_return.py`

```text
64.0 GB
2.0 GB
```

## Investigate

### Inside and outside (`l08_scope.py`)

```text
56.5
100
```

1. The `total` inside the function is a **local** variable: a different variable that happens to have the same name. Setting it doesn't change the `total` outside.
2. Only inside `add_tax`, and only while it's running.

### Spot the problem

- **Program A** (`l08_mistake_no_return.py`): prints `8`, then `Result: None`. The function prints but doesn't return anything, so it returns `None`. Fix: `return n * 2` in place of the `print`.
- **Program B** (`l08_mistake_order.py`): `NameError: name 'gb_to_mb' is not defined`. Python runs from the top; line 1 calls the function before the `def` has run. Fix: move the `def` (lines 4–5) above the call.

### The benchmark, wrapped

`count_to()` does the job; `time_it()` times it and returns the seconds. Sample (classroom computer):

```text
     100,000: 0.001 s
   1,000,000: 0.007 s
  10,000,000: 0.064 s
```

Wrapped in a function, counting is often about twice as fast as Lesson 1's version: Python finds local variables faster than variables at the top level of a program.

## Make: Benchmark, Version 2

Sample solution (one `time_it` with `if`/`elif`, the strong-student version; one timing function per job is also fine):

```python
# benchmark.py: a benchmark suite as functions (Module 3, Lesson 8)
# Name: Sample Solution
# Date: 2026-12-10
# Times three jobs (counting, building a string, finding primes), three
# times each, and prints the median of each. Copy into ics3u/toolkit/.

import time


def count_test(n):
    """
    Count to n, doing nothing else.
    """
    for i in range(n):
        pass


def string_test(n):
    """
    Build a string n characters long, one character at a time.
    """
    text = ""
    for i in range(n):
        text += "x"
    return text


def prime_test(limit):
    """
    Return how many primes are below limit.
    """
    primes = 0
    for n in range(2, limit):
        is_prime = True
        for d in range(2, n):
            if n % d == 0:
                is_prime = False
                break
        if is_prime:
            primes += 1
    return primes


def time_it(test_name):
    """
    Run one test by name and return the seconds it took.
    """
    start = time.perf_counter()
    if test_name == "Counting":
        count_test(1_000_000)
    elif test_name == "Strings":
        string_test(100_000)
    elif test_name == "Primes":
        prime_test(5000)
    return time.perf_counter() - start


def median_of_three(test_name):
    """
    Run a test three times and return the median time.
    """
    runs = [time_it(test_name), time_it(test_name), time_it(test_name)]
    runs.sort()
    return runs[1]


print(f"{'Test':<10}{'Median (s)':>12}")
for name in ["Counting", "Strings", "Primes"]:
    print(f"{name:<10}{median_of_three(name):>12.3f}")
```

Sample output (classroom Mac):

```text
Test        Median (s)
Counting         0.007
Strings          0.003
Primes           0.026
```

**Teacher note:** the string test is much faster here than in Lesson 3's suite (0.003 s against about 0.09 s). Inside a function, CPython can often add to a local string in place instead of copying it. Students who notice this have found a real interpreter optimization: a good talking point for the benchmark report, and a reminder that a benchmark measures the code *and* the interpreter.

The reaction skeleton (`l08_reaction_skeleton.py`), completed:

```python
def wait_random():
    """
    Wait between 2 and 5 seconds.
    """
    time.sleep(random.uniform(2, 5))


def one_round():
    """
    Run one round and return the reaction time in seconds.
    """
    input("Press Enter, then wait for GO!")
    wait_random()
    start = time.perf_counter()
    input("GO!")
    return time.perf_counter() - start


best = 10.0
for round_number in range(3):
    reaction = one_round()
    if reaction < best:
        best = reaction
print(f"Best: {best * 1000:.0f} ms")
```

## Exit Ticket (`l08_exit_ticket.py`)

```text
12
22
```
