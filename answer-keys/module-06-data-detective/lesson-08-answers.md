# Module 6, Lesson 8 — Answers

**Lesson:** Where Old Computers Go · **Expectations:** A1.6, A2.3, A4.1, A4.4, D1.1, D1.3, D1.4

Teacher-only. Do not publish or link from the site. Every output was produced by running the code with Python 3.11, on a sample folder built with the default seed (2026). A folder listing's **order** depends on the operating system; don't mark order.

The device list is **made up** (seed 8), not real data. Local programs change; check the current names before you teach it.

## Review

1. Kilowatt-hours (the energy used): watts × hours ÷ 1000.
2. It becomes `ValueError`: `int("year")` can't be converted.
3. Keep the index of the biggest so far; replace it when a bigger value comes.

## Teach

Reduce, reuse, refurbish, recycle, in that order. E-waste: electronics that have been thrown away. A negative effect (D1.1): harmful materials can leak into soil and water if devices are dumped or taken apart carelessly; making new devices uses energy and materials, so using a device longer is often best. A way computers help the environment (D1.3): models of weather, climate and water, tracking forests, route planning that cuts trips. D1.4 depends on your area: check the current names of your board's process, municipal drop-off, and refurbishing partners. **Wipe the data first.**

## Predict, Then Step

**`l08_condition.py`**

```text
broken 3 30%
works 5 50%
repairable 2 20%
```

1. `kinds` holds each *different* condition once. 2. `kinds[i]` and `counts[i]` line up. 3. Order of first appearance: broken, works, repairable.

**`l08_age.py`**

```text
Average age: 8.6 years
Oldest: Monitor 13 years
```

Ages are 12, 5, 10, 13, 3 (total 43, average 8.6); the oldest is the Monitor, 13 years.

## Investigate

**`l08_analyze_devices.py`** (after `l08_make_devices_csv.py`):

```text
40 devices
  broken      16  40%
  repairable  15  38%
  works        9  22%
Average age: 7.9 years
Oldest: Projector 13 years
Working and 8 years old or less (could be passed on): 7
```

1. 40% are broken; check that the list is complete, who judged the condition, and how old the data is. 2. Changing `8` changes how many can be passed on. 3. Works → reuse; repairable → refurbish; broken → recycle.

**Match the choice**: accept reasoned rules, such as works and 8 years or less: reuse after wiping; repairable: refurbish if a partner takes it, else recycle; broken: recycle at a certified depot.

**Spot the problem**

*Program A* (`l08_mistake_header.py`)

```text
```

Then it stops with `ValueError: invalid literal for int() with base 10: 'year'` on line 7.

1. `ValueError` on line 7: `int("year")`. Fix: skip the heading row (`if row[0] != "device"`).

*Program B* (`l08_mistake_empty.py`)

```text
```

Then it stops with `ZeroDivisionError: division by zero` on line 10.

2. `ZeroDivisionError` on line 10: `len(broken_years)` is 0 (nothing is older than 2010). Fix: `if len(broken_years) == 0: print("none")` before dividing.
3. Test with empty lists and unusual data first (Lesson 10).

## Modify

```python
devices = ["Desktop", "Laptop", "Desktop", "Monitor", "Laptop",
           "Projector", "Desktop", "Printer", "Monitor", "Laptop"]
years = [2014, 2021, 2016, 2013, 2023, 2015, 2019, 2012, 2018, 2024]
conditions = ["broken", "works", "repairable", "broken", "works",
              "repairable", "works", "broken", "works", "works"]
THIS_YEAR = 2026

for limit in [8, 5]:
    reuse = 0
    for i in range(len(devices)):
        age = THIS_YEAR - years[i]
        if conditions[i] == "works" and age <= limit:
            reuse += 1
    print("Age", limit, "or less:", reuse, "of", len(devices))

bad = 0
for condition in conditions:
    if condition != "works":
        bad += 1
print("Broken or repairable:", round(bad / len(conditions) * 100), "%")
```

```text
Age 8 or less: 5 of 10
Age 5 or less: 3 of 10
Broken or repairable: 50 %
```

A new condition (`"donated"`) works: the `kinds` list simply gets a fourth item.

## Make

Marking: heading skipped, three plans counted with percentages, three sentences naming a real current partner or agency and the data wipe. On the made-up list: reuse 7 (works and 8 years or less); refurbish (repairable) 15; recycle (everything else) 18.

## Exit ticket

```text
2 of 4
50 %
```

`2 of 4` then `50 %`. (`print` puts a space between its arguments.)

## Practice programs

See `practice-answers.md`.
