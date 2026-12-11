# Module 6 Test: Data Detective

**Time:** 75 minutes · **Total:** 60 marks · **Expectations:** A1.5, A1.6, A2.3, A3.1, A3.2, A4.1, A4.5, B2.4, C2.3, D1.1, D1.2

Teacher-only until the test is given. Answers: `module-06-test-answers.md`. To make an editable copy, paste into a Google Doc and add your school's header.

---

**Name:** ______________________ **Date:** ____________

Answer without running any code. When a question asks for output, write it **exactly**: spaces, capitals, brackets, quotation marks, and line breaks count.

## Part 1: Reading and Tracing (30 marks)

**1.** **(5)**

```python
1   names = ["a.txt", "b.png", "c.txt", "d.wav"]
2   sizes = [120, 80, 300, 300]
3   total = 0
4   best = 0
5   for i in range(len(sizes)):
6       total += sizes[i]
7       if sizes[i] > sizes[best]:
8           best = i
9   print(best, total)
10   print(names[best])
```

a) Trace the loop in a table with columns `i`, `sizes[i]`, `total`, and `best`. **(3)**

b) Write the exact output. **(1)**

c) Two files are 300 bytes. Explain why the program reports `c.txt` and not `d.wav`. **(1)**

**2.** Write the exact output, and trace `top` after each pass in your notes. **(4)**

```python
sizes = [40, 90, 40, 70]
top = []
for size in sizes:
    spot = 0
    while spot < len(top) and top[spot] > size:
        spot += 1
    top.insert(spot, size)
    if len(top) > 3:
        top.pop()
print(top)
```

**3.** Write the exact output. **(4)**

```python
def half(n):
    return n // 2


def show(n):
    print(n)


a = half(9)
b = show(a)
print(a, b)
print(half(half(20)))
```

**4.** Write the exact output. **(4)**

```python
rows = [["time", "ms"], ["07:00", "20"], ["19:00", "-1"], ["19:00", "80"], ["21:00", "50"]]
total = 0
count = 0
for row in rows:
    if row[0] != "time" and float(row[1]) >= 0:
        total += float(row[1])
        count += 1
print(count, total / count)
print(rows[2][1] + rows[3][1])
```

**5.** Write the exact output. **(3)**

```python
watts = [100, 50]
hours = [4, 10]
total = 0
for i in range(len(watts)):
    total += watts[i] * hours[i] / 1000
print(total)
print(round(total * 0.12, 2))
```

**6.** **(4)**

```python
import hashlib

files = ["a.txt", "b.txt", "c.txt", "d.txt"]
data = [b"hi", b"yo", b"hi", b"Hi"]
seen = []
copies = []
for i in range(len(files)):
    h = hashlib.sha256(data[i]).hexdigest()
    if h in seen:
        copies.append(files[i])
    else:
        seen.append(h)
print(copies)
print(len(seen), len(h))
```

a) Write the exact output. **(3)**

b) `d.txt` holds `b"Hi"`, which looks almost like `b"hi"`. Why isn't `d.txt` reported as a copy? **(1)**

**7.** Write what this program prints before it stops, then the type of error and the line it happens on. Explain the error and fix it. **(3)**

```python
1   days = ["Mon", "Tue", "Wed"]
2   minutes = [60, 90, 120]
3   for i in range(len(days) + 1):
4       print(days[i], minutes[i] // 60)
```

**8.** Write the exact output. **(3)**

```python
def check(label, actual, expected):
    if actual == expected:
        print("PASS", label)
    else:
        print("FAIL", label, actual)


check("empty", len([]), 0)
check("last", [4, 5, 6][2], 5)
check("sum", sum([1, 2, 3]), 6)
```

## Part 2: Concepts (16 marks)

**9.** **(3)** A student keeps all their work in one folder on one laptop. Explain the **3-2-1 backup rule** and say how it would protect them. Then say why a backup needs to be *checked*, and what a program can compare to check it.

**10.** **(3)** What is a watt? What is a kilowatt-hour? A projector uses 250 watts and is on for 4 hours a day for 100 days; the electricity costs $0.12 per kWh. Calculate how many kWh it uses and what it costs.

**11.** **(3)** List *reduce*, *reuse*, *refurbish*, and *recycle* in the order a school should prefer them. Name one negative effect of e-waste on the environment. Name one kind of community partner or government agency that helps with old computers.

**12.** **(3)** Name two negative effects of heavy computer use on human health, and two ergonomic measures that reduce them. What does the 20-20-20 rule say?

**13.** **(2)** A function `biggest_index(sizes)` returns the index of the biggest size. Write **two rows** of a test plan for it: one *edge* test and one *tie* test. Use the columns *scenario*, *input*, *expected*, *actual*, *pass or fail*. Write the expected result before running anything.

**14.** **(2)** Draw a **structure chart** for a program `folder_detective.py` that uses the functions `scan_folder`, `count_by_type`, `top_n`, and `find_copies`. Show which one is the main program, and label what each function takes and returns.

## Part 3: Writing Code (14 marks)

**15.** Write a function `count_over(sizes, limit)` with a docstring that returns how many sizes are greater than `limit`. For example, `count_over([500, 1200, 3000], 1000)` returns `2`. **(4)**

**16.** Write a function `biggest_name(names, sizes)` that returns the name of the biggest file. `names` and `sizes` are parallel lists. Use your own loop, not `max()`. It must return `None` for an empty list instead of crashing. For example, `biggest_name(["a.txt", "b.png"], [120, 80])` returns `"a.txt"`. **(4)**

**17.** A file `devices.csv` has a heading row, `device,watts,hours`, then one row per device. Write a complete program that: **(6)**

- reads the file into three parallel lists (skipping the heading row, and converting the numbers);
- prints the total energy per day in kWh (watts × hours ÷ 1000, added up for every device);
- prints the name of the device that uses the most energy per day (found with your own loop), or *No devices.* if there are no data rows.
