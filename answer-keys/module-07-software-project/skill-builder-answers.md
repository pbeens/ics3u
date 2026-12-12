# Module 7: Skill Builder Answers

Twelve read-and-predict programs for review. Teacher-only. Outputs were produced by running each program.

| # | From | Output | The point |
|---|---|---|---|
| 1 | Modules 1–2 | see below | `*` and `/` on an int and a float; `//` and `%`; `type` |
| 2 | Module 2 | see below | `if`/`elif` order; f-string format `:.1f` |
| 3 | Module 3 | see below | a counting loop, and a `while` that changes by 4 |
| 4 | Modules 3–4 | see below | `return`; an empty list totals `0` |
| 5 | Modules 5–6 | see below | index of the first biggest (ties keep the first); `insert`; `pop` removes the last |
| 6 | Module 4 | see below | indexes, slices, methods; `find` gives `-1` when missing |
| 7 | Module 4 | see below | `bin`, `hex`, `int(text, base)`, `ord`, `chr` |
| 8 | Module 4 | see below | a shift of 3 turns `abc` into `def` |
| 9 | Module 5 | see below | `split(".")` gives text parts; `int` makes a number |
| 10 | Module 6 | see below | skip the `-1`; average of `[90, 70]` |
| 11 | Module 6 | see below | kWh = watts × hours ÷ 1000; cost = kWh × rate |
| 12 | Module 6 | see below | `len(values) // 2` as an index; the empty list raises `IndexError` |

## 1

```text
lab-pc 16
4.0
<class 'float'>
2 2
```

## 2

```text
Almost full
90.0%
```

## 3

```text
16
2
```

## 4

```text
Sum: 12
Empty: 0
```

## 5

```text
1
[40, 60, 90, 15, 90]
90
```

## 6

```text
n k
two
NETWORK 7
3 -1
neted
```

## 7

```text
0b1010 0xff
10
65 b
6
True
```

## 8

```text
def
True
```

## 9

```text
['192', '168', '1', '25']
4
26
True
```

## 10

```text
[90, 70]
80.0
```

## 11

```text
1.2
0.14
36.0
```

## 12

```text
2
3
```

Then it stops with `IndexError: list index out of range` on line 2.

**Scoring suggestion:** a point for each exact line; 12 programs; below 8 of 12 on a module's items suggests reviewing that module's practice page. Item 12 stops with `IndexError`: the program has a bug when the list is empty; the last line of output is the error.
