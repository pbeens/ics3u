# Module 4 Practice — Answers

**Expectations:** A1.2, A3.1, A4.1, A4.4

Teacher-only. Do not publish or link from the site. Lessons 1 and 2 so far.

## After Lesson 1

**Read and predict** (`l01_practice_read.py`)

```text
1 0b1 0x1
2 0b10 0x2
4 0b100 0x4
8 0b1000 0x8
16 0b10000 0x10
```

1. They're powers of two. 2. A 1 followed by more and more 0s: each power of two is one place further left. 3. Hex counts 0 to f in one digit; 16 needs a second digit, like 10 in decimal.

**Spot the mistake** (`l01_practice_mistake.py`, typing `12`)

1. A string, `"12"`. 2. `TypeError: 'str' object cannot be interpreted as an integer`: `bin()` needs a number. 3. `number = int(input("Number? "))`: the five characters `int(` and `)`. Output then: `Binary: 0b1100`.

**Modify**

1. `rgb(255, 136, 0)`: orange.
2. `green = int("00", 16)`: `rgb(255, 0, 0)`.
3. `print("Brightness:", (red + green + blue) / 3)`: `130.33333333333334` for `#ff8800` (or rounded).

**Make** (`binary_table.py`)

```python
for n in range(17):
    print(f"{n:>3}  {n:05b}  {n:>3x}")
```

## After Lesson 2

**Read and predict** (`l02_practice_read.py`)

| `ch` | `ord(ch)` | `total` |
|---|---|---|
| `C` | 67 | 67 |
| `a` | 97 | 164 |
| `b` | 98 | 262 |

1. Three times. 2. 67, 97, 98. 3. ```text
   C 67
   a 97
   b 98
   Total: 262
   ```

**Spot the mistake** (`l02_practice_mistake.py`)

1. One character; it gets three. 2. `TypeError: ord() expected a character, but string of length 3 found`. 3. `initial = "S"`: `Code: 83`.

**Modify**

1. `print(chr(ord("A") + 10))`: `K`.
2. `for n in range(26): print(chr(start + n), end=" ")`.
3. `for n in range(25, -1, -1): print(chr(start + n), end=" ")`, or `range(26)` with `chr(ord("Z") - n)`.

**Make** (`secret_codes.py`)

```python
message = input("Message (make one up)? ")
for ch in message:
    print(ord(ch), end=" ")
print()
```
