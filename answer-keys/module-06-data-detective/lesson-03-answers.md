# Module 6, Lesson 3 — Answers

**Lesson:** Top Ten · **Expectations:** A1.5, A1.6, B3.1, A4.1, A4.4

Teacher-only. Do not publish or link from the site. Every output was produced by running the code with Python 3.11, on a sample folder built with the default seed (2026). A folder listing's **order** depends on the operating system; don't mark order.

## Review

1. They need to say *which* file, so the name can be looked up in a parallel list. A value alone can't do that.
2. `top[3]` is an `IndexError`; the last valid index is `2`.
3. 1, 2, 4, 8, 16, 32, 64, 128: it goes round 7 times (stops when `n` is 128).

## Teach

Where it goes: between 452161 and 348706, at index 3. The shift runs backwards so no value is overwritten before it is copied. `.insert(spot, value)` hides the shifting.

## Predict, Then Step

**`l03_shift.py`**

```text
[1583269, 855922, 452161, 381996, 348706]
```

1. After `append(0)`: `[1583269, 855922, 452161, 348706, 0]`; `len(top) - 1` is 4.
2. `spot` is 3. The `for` loop ran once (`i = 4`) and copied 348706 into index 4. Then `top[3] = 381996`.
3. `[1583269, 855922, 452161, 381996, 348706]`.

**`l03_insert.py`**

```text
Inserted at index 3
[1583269, 855922, 452161, 381996, 348706]
```

## Investigate

**Delete** (`l03_delete.py`)

```text
[1583269, 855922, 381996, 348706]
[1583269, 855922, 381996, 348706]
```

1. The loop copies each value one place to the *left*, starting at the gone index and going forward. Forwards is safe here (each copy writes over a value already moved); backwards was needed for the insert.
2. The last box is now a duplicate of the one before it, so `top.pop()` removes the spare.
3. `del other[2]` hid the same shifting.

**Names and sizes** (`l03_top_three.py`)

```text
1 game-patch.bin 1583269
2 driver-update.bin 855922
3 setup-installer.bin 452161
```

1. Both lists must change in the same place, or names and sizes stop lining up.
2. `.pop()` runs on both lists, removing the smallest. From the six files, `track-05.wav`, `track-08.wav`, and `track-01.wav` end up dropped.
3. With `>` instead of `>=`, a later file of the same size goes *before* the earlier one; with `>=` the earlier file stays first.

**Spot the problem**

*Program A* (`l03_mistake_index.py`)

```text
Biggest: 1583269
```

Then it stops with `IndexError: list index out of range` on line 4.

1. `IndexError` on line 4. The last valid index of a length-3 list is `2`. Fix: `top[len(top) - 1]` or `top[-1]`.

*Program B* (`l03_mistake_order.py`)

```text
[381996, 1583269, 855922, 452161, 348706]
```

2. It doesn't crash, but 381996 is put at index 0 (the biggest place). The test `top[spot] < new` is false for the first value (1583269 is not smaller than 381996), so `spot` never moves from 0. It should be `>`: keep going while the value in the list is *bigger* than the new one.
3. A is a run-time error; B is a logic error.

## Modify

```python
names = ["setup-installer.bin", "track-05.wav", "game-patch.bin",
         "track-08.wav", "driver-update.bin", "track-01.wav"]
sizes = [452161, 381996, 1583269, 368100, 855922, 348706]
SHOW = 5
top_names = []
top_sizes = []
for i in range(len(sizes)):
    spot = 0
    while spot < len(top_sizes) and top_sizes[spot] >= sizes[i]:
        spot += 1
    top_names.insert(spot, names[i])
    top_sizes.insert(spot, sizes[i])
    if len(top_sizes) > SHOW:
        top_names.pop()
        top_sizes.pop()
for i in range(len(top_names)):
    print(i + 1, top_names[i], top_sizes[i])
print("Biggest:", top_sizes[0], "Smallest:", top_sizes[-1])
```

```text
1 game-patch.bin 1583269
2 driver-update.bin 855922
3 setup-installer.bin 452161
4 track-05.wav 381996
5 track-08.wav 368100
Biggest: 1583269 Smallest: 368100
```

Ties: two 500000-byte files, `track-08a.wav` then `track-08b.wav`, appended to the six files, with the top three kept. Run once with `>=` and once with `>`:

```python
names = ["setup-installer.bin", "track-05.wav", "game-patch.bin", "track-08.wav", "driver-update.bin", "track-01.wav", "track-08a.wav", "track-08b.wav"]
sizes = [452161, 381996, 1583269, 368100, 855922, 348706, 500000, 500000]
for tie_rule in [">=", ">"]:
    top_names = []
    top_sizes = []
    for i in range(len(sizes)):
        spot = 0
        while spot < len(top_sizes) and ((tie_rule == ">=" and top_sizes[spot] >= sizes[i]) or (tie_rule == ">" and top_sizes[spot] > sizes[i])):
            spot += 1
        top_names.insert(spot, names[i])
        top_sizes.insert(spot, sizes[i])
        if len(top_sizes) > 3:
            top_names.pop()
            top_sizes.pop()
    print(tie_rule, top_names)
```

```text
>= ['game-patch.bin', 'driver-update.bin', 'track-08a.wav']
> ['game-patch.bin', 'driver-update.bin', 'track-08b.wav']
```

With `>=` the *earlier* file (`track-08a.wav`) stays in the top three; with `>` the *later* one (`track-08b.wav`) does. Neither is "right", but the plan must say which. (The assignment's `top_n` needs the earlier file to stay first, so it uses `>=`; Part A's `top_two` uses `>`, which is why its tie goes the other way.)

## Make

Marking notes: a correct sorted insert (no `sorted()`), parallel lists in step, `SHOW`, read-only. Expected output for the default sample folder:

```text
The 10 biggest files:
 1. game-patch.bin          1583269 bytes
 2. driver-update.bin        855922 bytes
 3. setup-installer.bin      452161 bytes
 4. track-05.wav             381996 bytes
 5. track-08.wav             368100 bytes
 6. track-01.wav             348706 bytes
 7. track-06.wav             292606 bytes
 8. track-02.wav             282854 bytes
 9. track-04.wav             280112 bytes
10. track-09.wav             244920 bytes
```

## Exit ticket

```text
[80, 70]
```

`[80, 70]`: insert gives `[90, 80, 70, 40]`; `pop()` removes 40; `del top[0]` removes 90. Common wrong answers: `[90, 80, 70]` (forgot the `del`) or `[80, 70, 40]` (forgot the `pop`).

## Practice programs

See `practice-answers.md`.
