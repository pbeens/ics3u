# Module 3 Test: Benchmark Lab

**Time:** 75 minutes · **Total:** 60 marks · **Expectations:** A2.2, A2.3, A3.1, A3.2, A4.1, A4.4, B1.1, B2.4, B3.2, B4.5, C1.2, C1.4

Teacher-only until the test is given. Answers: `module-03-test-answers.md`. To make an editable copy, paste into a Google Doc and add your school's header.

---

**Name:** ______________________ **Date:** ____________

Answer without running any code. When a question asks for output, write it **exactly**: spaces, line breaks, and decimal points count. `5` and `5.0` are different answers.

## Part 1: Reading and Tracing (30 marks)

**1.** Write the exact output. **(3)**

```python
for n in range(3):
    print(n, end=" ")
print()
for n in range(5, 0, -2):
    print(n, end=" ")
print()
print(len(range(2, 12, 3)))
```

**2.** Complete the trace table, one row per pass of the loop, then write the output. **(6)**

```python
1  total = 0
2  count = 0
3  for n in [4, 9, 2, 7]:
4      total += n
5      if n > 5:
6          count += 1
7  print(total, count)
```

| Pass | `n` | `total` | `count` |
|---|---|---|---|
| 1 | | | |
| 2 | | | |
| 3 | | | |
| 4 | | | |

Output: ______________________

**3.** Write the exact output. Then say how many times line 4 runs altogether. **(4)**

```python
1  for a in range(1, 4):
2      line = ""
3      for b in range(a):
4          line += "*"
5      print(a, line)
```

**4.** **(4)**

```python
n = 40
steps = 0
while n > 5:
    n = n // 2
    steps += 1
print(n, steps)
```

a. Write the exact output. **(2)**
b. The condition is changed to `while n != 3:`. What happens now? Explain. **(2)**

**5.** Write the exact output. **(4)**

```python
def speed(mb, seconds):
    rate = mb / seconds
    return rate


rate = 0
fast = speed(300, 2)
print(fast)
print(speed(100, 4) * 2)
print(rate)
```

(One mark is for explaining the last line.)

**6.** Write the exact output. **(4)**

```python
counts = [0, 0, 0, 0]
rolls = [3, 1, 3, 0, 3, 1]
for r in rolls:
    counts[r] += 1
print(counts)
print(counts.index(max(counts)))
for i in range(4):
    print(i, "#" * counts[i])
```

**7.** Each program has one mistake. For each, name the kind of error (syntax, run-time, or logic), give the line number, and write the corrected line. **(5)**

a. **(2)**

```python
1  # Print the numbers 1 to 10
2  for n in range(1, 10):
3      print(n)
```

b. **(2)**

```python
1  times = [0.3, 0.2, 0.4]
2  for i in range(4):
3      print(times[i])
```

c. **(1)**

```python
1  count = 0
2  while count < 5
3      count += 1
```

## Part 2: Benchmarks, Planning, and Computers (16 marks)

**8.** A benchmark runs three times and takes 0.21 s, 0.19 s, and 0.95 s. **(3)**

a. What are the median and the mean? **(2)**
b. Which better describes how fast the computer is, and why? **(1)**

**9.** The same benchmark takes 0.02 s on the classroom computer, 0.08 s in the browser, and 0.03 s on Google Colab. **(3)**

a. How many times as long does the browser take as the classroom computer? **(1)**
b. Give two reasons the browser is slower, even on the same computer. **(2)**

**10.** An 8-core computer and a 4-core computer have cores of the same speed. The benchmark from question 9 takes the same time on both. Explain why the extra cores didn't help. **(2)**

**11.** Draw a flow chart for this program: *ask for the password until the user types `open`, counting the attempts; then print the number of attempts.* Use the correct shapes. **(4)**

**12.** You need the total of 1 + 2 + 3 + … + 10,000,000. You can use a loop, or the formula *n*(*n* + 1) ÷ 2. Which is faster, and why? **(2)**

**13.** **(2)**

a. Why would someone testing a dice game put `random.seed(5)` at the top of the program? **(1)**
b. What does `random.shuffle(songs)` return, and what does it do to `songs`? **(1)**

## Part 3: Basics (14 marks)

**14.** Write a program that uses a `for` loop to add up the multiples of 5 from 5 to 50, prints the total, and uses `time.perf_counter()` to print how long the loop took, to three decimal places. **(4)**

**15.** Write a program that asks how many laps to run, and keeps asking until the user types a number from 1 to 10. Then it prints `Lap 1`, `Lap 2`, and so on, up to the number of laps. (Assume the user always types a whole number.) **(5)**

**16.** Write a function `is_prime(n)` that returns `True` if `n` is prime and `False` if it isn't. Then write a loop that uses it to print every prime from 2 to 30. **(5)**
