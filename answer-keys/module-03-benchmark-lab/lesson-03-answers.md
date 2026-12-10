# Module 3, Lesson 3 — Answers

**Lesson:** A Fair Benchmark Suite · **Expectations:** A2.3, B1.1, B3.2

Teacher-only. Do not publish or link from the site.

## Review

1. A counter adds 1 each time something happens; an accumulator adds a value (a running total).
2. If it's inside the loop it's reset every pass; if it's missing, the first `total + n` is a `NameError`.
3. That `d` divides `n` exactly (no remainder).

## Teach

### Nested table (`l03_nested_table.py`)

```text
1	2	3
2	4	6
3	6	9
```

(A tab after every number, including the last on each row.)

### Prime check (`l03_is_prime.py`)

`21 is prime: False` (3 and 7 divide 21).

## Predict, Then Step (`l03_primes_up_to.py`)

1. The outer loop is `for n in range(2, 21)`: the numbers 2 to 20.
2. Each number must start as "prime until proven otherwise". Above the outer loop, once one number (4) set it to `False`, every later number would stay `False`.
3. ```text
   2 3 5 7 11 13 17 19 
   8 primes
   ```

## Investigate

### The suite

Sample (classroom computer): counting 0.013 s, strings 0.091 s, primes 0.049 s (669 found).

1. Each `text += "x"` makes a new, longer string and copies the old one, so each pass does more work than an empty loop pass.
2. `break` leaves the inner loop at the first divisor. Without it, every number is divided by every smaller number: the primes test becomes several times slower (about 5 times on a classroom computer).
3. The times change a little each run; the shortest test usually changes most in proportion.

### Fair tests (`l03_median.py`)

```text
Sorted: [0.047, 0.052, 0.081]
Median: 0.052
Mean: 0.06
```

### Spot the problem (`l03_mistake_nested.py`)

1. Everything on one line: `1 2 3 2 4 6 3 6 9 `.
2. Line 4, `print()`, isn't indented inside the outer loop. Indent it by four spaces.
3. Line 4 runs once now; it should run three times (once per row).

## Modify

1. `range(1, 6)` in both loops.
2. Inside the inner loop: `if row * col % 2 == 0:` before the print. (Students may print a space or `.` for odd products to keep the grid.)
3. `print(f"{row * col:>4}", end="")`.

## Make

See the Download Time Table marking notes.

## Exit Ticket (`l03_exit_ticket.py`)

`12`. Line 4 runs 3 × 4 = 12 times.
