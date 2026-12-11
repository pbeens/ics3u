# Module 6, Lesson 7 — Answers

**Lesson:** What Does the Lab Cost to Run? · **Expectations:** A1.6, A2.3, A4.1, A4.4, D1.1, D1.2

Teacher-only. Do not publish or link from the site. Every output was produced by running the code with Python 3.11, on a sample folder built with the default seed (2026). A folder listing's **order** depends on the operating system; don't mark order.

The watts and hours here are **made up and rough**, and `RATE = 0.12` is an example. Accept any answer that shows its assumptions.

## Review

1. A 2 MB file is 16 megabits (8 bits per byte); 16 ÷ 4 s = 4 megabits per second.
2. Text (strings). `float("95")` or `int("95")`.
3. It adds `sizes[i]` to `total`, so `total` grows by that file's size each time round.

## Teach

95 W × 6 h ÷ 1000 = 0.57 kWh a day; at $0.12, about $0.07 a day (0.0684), and about $13 for the 190 school days (0.57 × 190 × 0.12 = $12.99). Thirty desktops: about $390 (3249 kWh × 0.12 = $389.88).

`l07_lab_bill.py` (after `l07_make_lab_csv.py`):

```text
Desktop computer       3249 kWh  $  389.88
Monitor                 855 kWh  $  102.60
Laptop                  513 kWh  $   61.56
Projector               238 kWh  $   28.50
Network switch          701 kWh  $   84.10
Printer (idle)          140 kWh  $   16.82
Total                  5695 kWh  $  683.46
```

The desktops cost the most (there are 30 of them). The network switches ($84.10) cost *more* than the projector ($28.50) because they are on 24 hours a day, 365 days a year.

## Predict, Then Step

**`l07_kwh.py`**

```text
0.57 kWh per day
Cost per day: $0.07
```

1. `kwh` is 0.57 kWh; cost is $0.07. 2. Two lines because there are two `print`s; `round(..., 2)` keeps cents.

**`l07_lab_cost.py`**

```text
Desktop computer 3249 kWh
Monitor 855 kWh
Projector 238 kWh
Network switch 701 kWh
Total: 5042 kWh
Cost: $605.08
```

1. The line `kwh = watts[i] * counts[i] * hours[i] * days[i] / 1000`, which multiplies four numbers. 2. They are on all day (24) and all year (365). 3. 5042 kWh and $605.08.

## Investigate

**Sleep mode** (`l07_sleep.py`)

```text
1573 kWh saved per year
$188.78 saved per year
```

1. `(watts_on - watts_sleep)` is the power *saved* while asleep. 2. 1573 kWh and $188.78 a year. 3. Assumes 3 idle hours a day, 30 computers, 190 school days, and 3 W asleep. The idle hours matter most; if they are really 1 hour, the savings drop to about a third.

**Reduce the impact** (accept reasonable answers; D1.1, D1.2): sleep settings, shutting down at night, power bars, turning off monitors, efficient hardware, lab rules. Negative effect: electricity use means generating power, which can add greenhouse gas and air pollution depending on the source, and building and maintaining generation has its own impact. Ontario's mix has a lot of low-carbon power, so the effect depends on where and when. No, saving money is not the only reason.

**Spot the problem**

*Program A* (`l07_mistake_units.py`)

```text
570 kWh per day
Cost per day: $68.4
```

1. It forgot to divide by 1000 (watts to kilowatts). Fix: `watts * hours / 1000`. 

*Program B* (`l07_mistake_text.py`)

```text
```

Then it stops with `TypeError: unsupported operand type(s) for /: 'str' and 'int'` on line 3.

2. `TypeError` on line 3: `row[1]` is the text `"95"`, and text can't be divided. Fix: `float(row[1])`.
3. A is a logic error, B is a run-time error. A is more dangerous, because it gives a number that looks like a bill.

## Modify

```python
RATE = 0.15

devices = ["Desktop computer", "Monitor", "Projector", "Network switch", "Laptop cart"]
watts = [95, 25, 250, 40, 45]
counts = [30, 30, 1, 2, 15]
hours = [6, 6, 5, 24, 4]
days = [190, 190, 190, 365, 190]

total_kwh = 0
for i in range(len(devices)):
    kwh = watts[i] * counts[i] * hours[i] * days[i] / 1000
    total_kwh += kwh
    print(devices[i], round(kwh), "kWh")
print("Total:", round(total_kwh), "kWh")
print("Cost: $" + str(round(total_kwh * RATE, 2)))
```

```text
Desktop computer 3249 kWh
Monitor 855 kWh
Projector 238 kWh
Network switch 701 kWh
Laptop cart 513 kWh
Total: 5555 kWh
Cost: $833.29
```

Rate $0.12 → $0.15 raises the cost by 25% (every cost is multiplied by 1.25). With four idle hours (`l07_sleep.py`), the savings rise from 1573 kWh to 2097.6 kWh (about $251.71 a year at $0.12).

## Make

Marking: reads `lab_devices.csv` into lists (heading skipped, `float()`), a table with a total, one rule with its assumptions in a comment, and a three-sentence recommendation that says why it matters beyond money. On the classroom data: total 5695 kWh, $683.46 a year at $0.12; sleep mode saves about 1573 kWh and $188.78.

## Exit ticket

```text
1.0
0.1
10
```

`1.0`, `0.1`, `10`. Common wrong answers: `1000` (no division), `0.1` for the third line (no multiplication by 100).

## Practice programs

See `practice-answers.md`.
