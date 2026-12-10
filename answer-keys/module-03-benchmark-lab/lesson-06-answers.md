# Module 3, Lesson 6 — Answers

**Lesson:** Reaction Timer · **Expectations:** A2.2, A3.1

Teacher-only. Do not publish or link from the site.

## Review

1. Before every pass, including the first.
2. A condition that never becomes false, usually because nothing in the loop changes it. Stop with Thonny's Stop button or Ctrl+C.
3. A reading of a clock that's always running; the difference between two readings is the time taken.

## Teach (`l06_random_tools.py`)

```text
2
5
2.09
paper
```

These exact values come from `random.seed(3)`. Without the seed, students can predict only the *range* of each line: 1–6, 1–6, a decimal from 1 to 3, one of the three words.

Reaction times: typically 200–350 ms.

## Predict, Then Step (`l06_best_score.py`)

1. `best` starts as the first time, 312, so it's always a real time from the list.
2. It changes at 287 and at 268.
3. ```text
   Best: 268 ms
   Average: 302.6 ms
   ```

## Investigate

### Best of five

1. 10 seconds is slower than anyone's reaction, so the first real time always replaces it. Starting from the first value works when all the values are in a list already; here they arrive one at a time.
2. The early Enter press waits in the keyboard buffer, so the `input("GO!")` finishes almost immediately: a time of a few milliseconds. Catch it with `if reaction < 0.1:`.
3. Class medians are usually 220–300 ms.

### Spot the problem

- **Program A** (`l06_mistake_seed.py`): `2 2 2 2 2`. Setting the seed inside the loop restarts the same sequence every pass. Move `random.seed(1)` above the loop (or remove it).
- **Program B** (`l06_mistake_args.py`): prints `Rolling...`, then `TypeError: Random.randint() missing 1 required positional argument: 'b'`. `randint` needs a low and a high value: `random.randint(1, 6)`. (The message names `Random.randint` because `random`'s functions are methods of a hidden `Random` object; students don't need to know that.)
- A is the logic error.

## Modify

1. `random.randint(1, 20)`.
2. `range(10)`, with `high = 0` before the loop and `if roll >= 15: high += 1` inside it. Print `high` after the loop.
3. `print(random.choice(["Minecraft", "Fortnite", "Chess", "Tetris"]))`, or any four games.

## Make

`reaction_test.py`: five rounds in a `for` loop, each printed in ms, then the best and the average. Look for a best-so-far variable that starts at a large value (or the first round), and an accumulator for the average. Extension: a round under 100 ms prints `Too soon!` and isn't counted (so the average divides by the number of counted rounds).

## Exit Ticket (`l06_exit_ticket.py`)

```text
True
<class 'int'>
<class 'float'>
```
