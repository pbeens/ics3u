# Module 3 Test — Answers and Marking

Teacher-only. Do not publish or link from the site. Every code answer below was produced by running the code with Python 3.11.

## Part 1 (30)

**1. (3)** One mark per line.

```text
0 1 2 
5 3 1 
4
```

(A space after each number on the first two lines. `range(2, 12, 3)` is 2, 5, 8, 11.)

**2. (6)** Four marks for the trace table (one per row), one for each output value.

| Pass | `n` | `total` | `count` |
|---|---|---|---|
| 1 | 4 | 4 | 0 |
| 2 | 9 | 13 | 1 |
| 3 | 2 | 15 | 1 |
| 4 | 7 | 22 | 2 |

Output: `22 2`

**3. (4)** One mark per line, one for the count.

```text
1 *
2 **
3 ***
```

Line 4 runs 1 + 2 + 3 = **6** times.

**4. (4)**

a. `5 3` (40 → 20 → 10 → 5; then `5 > 5` is false). One mark each.
b. An infinite loop: `n` goes 40, 20, 10, 5, 2, 1, 0, 0, … and never equals 3, so the condition is always true. One mark for "never stops", one for the reason.

**5. (4)** One mark per line, one for the explanation.

```text
150.0
50.0
0
```

The `rate` inside the function is a local variable; it doesn't change the `rate` outside, which is still 0.

**6. (4)** One for the list, one for the index, two for the bars (one off for any mistake).

```text
[1, 2, 0, 3]
3
0 #
1 ##
2 
3 ###
```

(Line `2 ` has a space and nothing after it: `print` puts a space between `2` and the empty string. Accept `2` with or without the space.)

**7. (5)**

a. Logic error, line 2: `for n in range(1, 11):`. (One for the kind, one for the fix.)
b. Run-time error (`IndexError`), on line 3, caused by line 2: `for i in range(3):` (or `range(len(times))`). Accept line 2 or 3 if the fix is right. (One for the kind, one for the fix.)
c. Syntax error, line 2: `while count < 5:`.

## Part 2 (16)

**8. (3)**

a. Median 0.21 s; mean 0.45 s. (One each.)
b. The median: the 0.95 s run is an outlier (something else was running), and it pulls the mean up a lot but doesn't change the median.

**9. (3)**

a. 4 times as long.
b. Any two: the browser runs Python compiled to WebAssembly, which is slower than running directly on the CPU; the browser lends Python only one core; the browser's version of the interpreter is built differently; the browser is doing other work at the same time. (Not accepted: "the internet is slow": the code runs on the computer, not over the network.)

**10. (2)** The benchmark is a single loop: one sequence of instructions, done one after another, so it runs on one core. Extra cores only help when the work is split into pieces that can run at the same time.

**11. (4)**

- Start and end in rounded boxes. (1)
- Input (ask for the password) and output (print attempts) in slanted boxes. (1)
- A decision diamond (`password == "open"?`) with Yes and No arrows, and the No arrow going back to the input. (1)
- `attempts = 0` before the loop and `attempts += 1` inside it, in rectangles. (1)

**12. (2)** The formula. The loop does ten million additions, so its time grows with *n*; the formula does three operations whatever *n* is. (One for the choice, one for the reason.)

**13. (2)**

a. So the "random" numbers are the same every run, and test results can be repeated and checked.
b. It returns `None`; it shuffles the list `songs` itself, in place.

## Part 3 (14)

**14. (4)** One each: `range(5, 51, 5)` (or a test with `%`); an accumulator started at 0 before the loop; the total printed (`275`); `perf_counter()` before and after, subtracted and printed with `:.3f`.

```python
import time

start = time.perf_counter()
total = 0
for n in range(5, 51, 5):
    total += n
seconds = time.perf_counter() - start
print("Total:", total)
print(f"Time: {seconds:.3f} s")
```

**15. (5)** One each: a `while` loop that asks again; a condition that keeps asking outside 1–10 (both ends correct); `int(input(...))`; a starting value that makes the loop run the first time; a `for` loop printing `Lap 1` to `Lap n` (not `Lap 0`).

```python
laps = 0
while laps < 1 or laps > 10:
    laps = int(input("How many laps (1 to 10)? "))
    if laps < 1 or laps > 10:
        print("Please type a number from 1 to 10.")
for lap in range(1, laps + 1):
    print("Lap", lap)
```

(The message is a nice touch; not required.)

**16. (5)** Three for the function (a loop over possible divisors; `%` to test them; returns `True` and `False` correctly), two for the main loop (`range(2, 31)`; calls the function and prints only primes).

```python
def is_prime(n):
    """
    Return True if n is prime.
    """
    if n < 2:
        return False
    for d in range(2, n):
        if n % d == 0:
            return False
    return True


for n in range(2, 31):
    if is_prime(n):
        print(n, end=" ")
print()
```

Output: `2 3 5 7 11 13 17 19 23 29`. A flag version (as in Lesson 3) is equally good. The `n < 2` check isn't required for 2 to 30. Common slip: `return True` inside the loop (on the first divisor that *doesn't* divide), which makes 9 prime.
