# Module 2 Test: Spec Checker

**Time:** 75 minutes · **Total:** 60 marks · **Expectations:** A1.3, A1.4, A2.1, A2.2, A4.1, A4.3, A4.5, B2.5, B3.2, B3.3, B4.4, C1.1, C1.2, C1.3

Teacher-only until the test is given. Answers: `module-02-test-answers.md`. To make an editable copy, paste into a Google Doc and add your school's header.

---

**Name:** ______________________ **Date:** ____________

Answer without running any code. When a question asks for output, write it **exactly**: spaces, capitals, and decimal points count. `5` and `5.0` are different answers.

## Part 1: Reading and Tracing (30 marks)

**1.** Write the exact output. **(3)**

```python
drive_bytes = 256 * 1000 ** 3
print(drive_bytes // 1024 ** 3)
print(17 // 5, 17 % 5)
print(2 + 3 * 2 ** 3)
```

**2.** Write the exact output. **(3)**

```python
free = 34.786
total = 494.4
print(f"Free: {free:.1f} GB")
print(f"{free / total * 100:.0f}% free")
print(round(free), int(free))
```

**3.** The user types `12`, then `4.5`. Complete the trace table, then write the output (not including the prompts). **(6)**

```python
1  a = input("Cores? ")
2  b = input("RAM? ")
3  total = int(a) * 2
4  ram = float(b)
5  print(a * 2)
6  print(total, ram)
```

| Line | `a` | `b` | `total` | `ram` | Output |
|---|---|---|---|---|---|
| 1 | | | | | |
| 2 | | | | | |
| 3 | | | | | |
| 4 | | | | | |
| 5 | | | | | |
| 6 | | | | | |

**4.** Write what this program prints (not including the prompt) for each input. **(4)**

```python
percent = float(input("Percent used? "))
if percent >= 90:
    print("CRITICAL")
elif percent >= 75:
    print("LOW")
else:
    print("OK")
print("Done")
```

| Input | Output |
|---|---|
| `75` | |
| `90` | |
| `74.9` | |
| `89.9` | |

**5.** Write the exact output. **(4)**

```python
cores = 6
ram_gb = 8
gpu = "yes"
print(cores >= 4 and ram_gb >= 16)
print(cores >= 8 or gpu == "yes")
print(not ram_gb == 8)
print(cores > 4 and not gpu == "no")
```

**6.** Write what this program prints (not including the prompt) for each input. **(5)**

```python
try:
    free = float(input("Free GB? "))
    movies = int(free // 4)
    print(movies, "movies")
    print(free / movies)
except ValueError:
    print("Numbers only")
except ZeroDivisionError:
    print("Not enough space")
print("Bye")
```

a. `lots`  b. `3`  c. `40`

**7.** Each program has one mistake. For each, name the kind of error (syntax, run-time, or logic), give the line number, and write the corrected line. **(5)**

a. **(2)**

```python
1  import os
2  cores = os.cpu_count()
3  print("Cores: " + cores)
```

b. **(2)** The user types `Yes`, but nothing prints.

```python
1  answer = input("Graphics card? ").lower()
2  if answer == "Yes":
3      print("PASS")
```

c. **(1)**

```python
1  size = float(input("Size? "))
2  if size = 0:
3      print("Empty")
```

## Part 2: Specifications, Peripherals, and Testing (16 marks)

**8.** A drive's box says 1 TB. The computer says 931 GB. Explain why, with a calculation. **(3)**

**9.** A program checks this rule: *"A game needs 8 GB of RAM or more. RAM of 0 or less is impossible."* It prints `PASS`, `FAIL`, or `Impossible`. Write four test cases: one normal, two boundary, and one invalid. For each, give the input and the expected output. **(4)**

**10.** A game's minimum requirements: 4-core processor, 8 GB RAM, 60 GB free storage, a graphics card with 2 GB of memory. A student's laptop: 6 cores, 8 GB RAM, 45 GB free storage, graphics built into the processor (no separate card). **(4)**

a. Which requirements does the laptop meet, and which does it fail? **(2)**
b. Recommend what the student should do, and explain why, using the correct names of the specifications. **(2)**

**11.** A video editor is setting up a new desk. Name three peripherals they should choose carefully, and for each, the specification that matters most and why. **(3)**

**12.** Write one line of Python that calculates the pixels per inch of a 1920 × 1080 monitor with a 21.5-inch diagonal, and store it in `ppi`. About what is the answer? **(2)**

## Part 3: Basics (14 marks)

**13.** Write a program that asks for the size of a download in GB and the free space in GB, then prints `There's room` or how many GB need to be freed. If the user types something that isn't a number, print a friendly message instead of crashing. **(6)**

**14.** `usage = shutil.disk_usage("/")` has already run. Write lines of code that print the percentage of the drive used, with no decimal places and a `%` sign, and then print `Warning: almost full` if 90% or more is used. **(4)**

**15.** Rewrite this program so that it accepts `Y`, ` yes `, and `YES` as yes, accepts `n` and `no` as no, and prints a friendly message for any other answer. **(4)**

```python
answer = input("Is it plugged in? ")
if answer == "yes":
    print("Starting the update")
else:
    print("Plug it in first")
```
