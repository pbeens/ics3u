# Module 6, Lesson 4 — Answers

**Lesson:** Breaking It into Functions · **Expectations:** A3.2, B2.2, B2.3, B2.4, A4.1, A4.4

Teacher-only. Do not publish or link from the site. Every output was produced by running the code with Python 3.11, on a sample folder built with the default seed (2026). A folder listing's **order** depends on the operating system; don't mark order.

## Review

1. `[900, 500, 400, 300]`: index 2, and the old `300` moves to index 3.
2. `None`.
3. It lets you write `tools.some_function(...)` for any function in `password_tools.py`, using `tools` as the short name.

## Teach

**Structure chart.** Top box: `folder_detective.py` (the report). It calls `scan_folder`, `total_size`, `biggest_index`, `oldest_index`, `top_n`, and `count_by_type`; `count_by_type` calls `file_kind`. Takes and returns (accept reasonable wording):

| Function | Takes | Returns |
|---|---|---|
| `scan_folder(root)` | a folder path | four lists: names, paths, sizes, stamps |
| `total_size(sizes)` | list of sizes | the total |
| `biggest_index(sizes)` | list of sizes | an index |
| `oldest_index(stamps)` | list of timestamps | an index |
| `top_n(names, sizes, n)` | two lists and a number | two lists |
| `count_by_type(names)` | a list of names | two lists (types, counts) |
| `file_kind(name)` | a file name | the type, such as `.png` |

2. `file_kind` is called by `count_by_type`. 3. `biggest_index` (or the line that prints it).

**The modules.** 1. Nothing is printed: it only defines functions. 2. It loads the file and lets the program call its functions as `tools.name(...)`; `tools.total_size(sizes)` calls `total_size` from that file. 3. The lines that assign `names, paths, sizes, stamps = tools.scan_folder(root)`, `kinds, counts = tools.count_by_type(names)`, and `top_names, top_sizes = tools.top_n(...)` receive two or more lists; Python unpacks them in order.

Output of `l04_folder_detective.py`:

```text
157 files, 6945089 bytes
Biggest: game-patch.bin 1583269 bytes
Oldest: old-notes-9.txt 2018-08-06
Types:
  (none)     1
  .bin       3
  .csv       8
  .log       6
  .md        1
  .png      63
  .py       16
  .txt      48
  .wav       9
  .zip       2
Top 3:
  1 game-patch.bin 1583269
  2 driver-update.bin 855922
  3 setup-installer.bin 452161
```

## Predict, Then Step

**`l04_functions.py`**

```text
Total: 1444262
Biggest: track-05.wav
```

1. Each call receives the list `sizes` and gives back one value (a total, an index).
2. `total` and `biggest` exist only inside their functions; the main program can't see them.

**`l04_scope.py`**

```text
3
0
300000
```

## Investigate

**Two designs** (`l04_design_a.py`, `l04_design_b.py`)

```text
5 files, 1444262 bytes
Biggest: track-05.wav
```

```text
5 files, 1444262 bytes
Biggest: track-05.wav
```

Both print the same. Accept any reasonable table. A model answer:

| | Design A | Design B |
|---|---|---|
| Looks like | One long program | Small functions, then a short main program |
| If the total were wrong | Search the whole program | Look in `total_size` |
| Add the smallest file | Edit the middle of the program | Add one function and one call |
| Reuse | Hard: copy and paste | Easy: import the function |
| Hand to a teammate | Only if tiny | B: each part has a name and a docstring |

**Scope.** 1. The count depends on the list passed in and the global `LIMIT`; each call makes a new local `count` starting at 0. 2. It could not change `LIMIT` by assigning to it (that would make a new local variable); it shouldn't, since a constant is not changed. 3. `LIMIT` is global; `count` exists only while `count_big` runs.

**Spot the problem**

*Program A* (`l04_mistake_return.py`)

```text
856516
```

Then it stops with `TypeError: unsupported operand type(s) for /: 'NoneType' and 'int'` on line 12.

1. The function prints the total (856516) but without `return` it gives back `None`, so line 12 tries `None / 1000000`: a `TypeError`. Fix: change `print(total)` inside the function to `return total`.

*Program B* (`l04_mistake_scope.py`)

```text
```

Then it stops with `NameError: name 'count' is not defined. Did you mean: 'round'?` on line 14.

2. `NameError` on line 14 (the message may add *Did you mean...*): `count` exists only inside the function. Fix: `print(count_big(sizes))`, or `result = count_big(sizes)` then print `result`.
3. Both are run-time errors.

## Modify

```python
def total_size(sizes):
    """
    Return the total of a list of sizes.
    """
    total = 0
    for size in sizes:
        total += size
    return total


def count_over(sizes, limit):
    """
    Return how many sizes are over limit.
    """
    count = 0
    for size in sizes:
        if size > limit:
            count += 1
    return count


def smallest_index(sizes):
    """
    Return the index of the smallest size (0 for an empty list).
    """
    smallest = 0
    for i in range(len(sizes)):
        if sizes[i] < sizes[smallest]:
            smallest = i
    return smallest


names = ["track-01.wav", "track-03.wav", "track-05.wav", "track-07.wav", "track-08.wav"]
sizes = [348706, 125814, 381996, 219646, 368100]
print("Total:", total_size(sizes))
print("Over 300000:", count_over(sizes, 300000))
print("Smallest:", names[smallest_index(sizes)])
print("Empty list:", total_size([]))
```

```text
Total: 1444262
Over 300000: 3
Smallest: track-03.wav
Empty list: 0
```

3. `total_size` already works for an empty list: it returns `0`. (A good point to make: the loop simply doesn't run.)

## Make

Marking notes: `oldest_n` uses the Lesson 3 insert with `<` (older = smaller), parallel lists in step, a docstring on every function, the module prints nothing, and the chart shows `folder_detective.py` calling the module's functions. The skeleton solution (`solutions/folder_detective.py`) has the same pattern.

## Exit ticket

```text
42
42 None
```

`42` is printed inside `show`; then `a` is `42` and `b` is `None`, so the second line is `42 None`. Common wrong answer: `42 42`.

## Practice programs

See `practice-answers.md`.
