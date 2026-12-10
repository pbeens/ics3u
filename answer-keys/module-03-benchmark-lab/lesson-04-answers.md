# Module 3, Lesson 4 — Answers

**Lesson:** Run It Everywhere · **Expectations:** C1.2, C1.4

Teacher-only. Do not publish or link from the site.

## Review

1. One unusually slow run (a background update, for example) pulls the mean up a lot but barely changes the median.
2. 4 × 5 = 20 times.
3. `1`: the browser lends Python one core.

## Teach (`l04_where_it_happens.py`)

```text
count is 1
count is 2
count is 3
```

Line 1: RAM. Line 2: the CPU decides whether to go round again. Line 3: the CPU adds, and the result goes back to RAM. Line 4: output to the screen.

## Investigate

### Three machines

Results vary. Typical pattern: the classroom computer is fastest; Colab is close, or a little slower and more variable; the browser takes 3–6 times as long. The browser reports `wasm32`, `Emscripten`, 1 core.

Sample from a classroom Mac:

```text
Machine: arm64
System:  Darwin
Cores:   10
Python:  CPython 3.11.4
Count to a million: 0.014 s
```

### Comparing fairly (`l04_compare_results.py`)

```text
Browser: 4.0 times as long as the classroom
Colab:   1.7 times as long as the classroom
Fastest: 0.021 s
```

1. A ratio means the same thing at any size of test; a difference in seconds grows with the test.
2. A quarter as many counts per second.
3. `min()` returns the smallest of its arguments. Others: `print()`, `input()`, `int()`, `round()`, `len()`, `os.cpu_count()`, `time.perf_counter()`.

### More cores?

A single loop is one sequence of instructions, run one after another on one core. Extra cores only help if the work is split into pieces that run at the same time.

## Spot the Problem (`l04_mistake_name.py`)

```text
Starting the stopwatch...
AttributeError: module 'time' has no attribute 'perfcounter'. Did you mean: 'perf_counter'?
```

1. Line 4; a run-time error (`AttributeError`). Line 3 has already printed.
2. `perf_counter`, with the underscore. (The "Did you mean" hint appears in Python 3.10 and later.)

## Modify

1. Class values in place of the three numbers.
2. A fourth variable and a fourth `print`, and the variable added to `min()`.
3. For example:

   ```python
   fastest = min(classroom, browser, colab)
   if fastest == classroom:
       print("Fastest: the classroom computer")
   elif fastest == browser:
       print("Fastest: the browser")
   else:
       print("Fastest: Colab")
   ```

## Make

`results.txt` with the class table and a five-to-seven-sentence paragraph using at least four of the listed terms correctly. Strong answers: the classroom computer runs Python directly on its CPU; the browser runs Python compiled to WebAssembly, with one core; Colab is a shared computer in a data centre; the test is one loop, so extra cores don't help; medians of three runs make the comparison fair.

## Exit Ticket (`l04_exit_ticket.py`)

```text
4.0
0.01
```

`0.01`, not `0.010`: Python doesn't print trailing zeros without formatting.
