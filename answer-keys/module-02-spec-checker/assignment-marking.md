# Module 2 Assignment: Will It Run? — Marking Notes

**Expectations:** A1.1, A2.1, A2.2, A4.1, A4.5, B2.5, B3.3, B4.4, C1.1, C1.2

Teacher-only. Do not publish or link from the site.

## Part A (`m02_assignment_read.py`)

1. ```text
   RAM in GB? 16
   Free space in GB? 25.5
   Free up 14.5 GB
   ```
2. ```text
   RAM in GB? 8
   Free space in GB? 40
   Both requirements met
   ```
   A boundary test: both values are exactly the requirements.
3. ```text
   RAM in GB? 4
   Free space in GB? 100
   Not enough RAM
   ```
4. Line 4: `int("8 GB")` raises a `ValueError`. The program prints `Numbers only`. Line 5 doesn't run: the `try` block stops at the error.
5. They're constants: values set once that don't change while the program runs. Capitals make them stand out, and changing a requirement means changing one line.
6. `Free up 60.0 GB`. A negative free space is impossible, so the program gives advice based on nonsense. Fix, after line 5:

   ```python
   if ram_gb <= 0 or free_gb < 0:
       print("RAM must be more than 0 and free space can't be negative.")
   elif ram_gb >= NEED_RAM_GB and free_gb >= NEED_FREE_GB:
   ```

   (and the original `if` becomes the `elif`). Accept any working check placed before the decision.

## Part B checklist

| Requirement | Look for |
|---|---|
| Header comment | Name, date, purpose, the program checked, and a source link |
| Constants | One per requirement, in capitals, near the top |
| From the computer | `platform.system()`, `platform.machine()` or `platform.processor()`, `os.cpu_count()`, `shutil.disk_usage()` converted to GB with `1000 ** 3` |
| From the user | RAM as a number; graphics card as yes or no |
| Bad input | `try`/`except ValueError` around the number; `.strip().lower()` on yes or no; an `if` for impossible values; an `else` for answers that aren't yes or no |
| Friendly messages | Says what went wrong and what to type; never a traceback |
| PASS or FAIL | One line per requirement, showing have and need, lined up |
| Summary | Count of requirements met and a clear verdict |

The program must not crash on any input. Run it with `16`/`yes`, then `lots`/`maybe`, then `0`/`no`.

## Part C checklist

- Ten or more tests: at least three normal, three boundary, three invalid.
- Boundaries **exactly at** each asked-for number requirement, and one below.
- Invalid tests include a word, an empty answer, an impossible number, and an unexpected yes-or-no answer.
- Expected filled in before running: look for Expected values that match the **rules**, not suspiciously copied Actual values (a failed test is a good sign).
- Fixes described and everything retested.
- Tests of the `os` and `shutil` checks done by changing the constants (as the tip suggests) are fine.

## Part D

Five to seven sentences, addressed to the owner, naming at least three specifications correctly (processor, cores, RAM or memory, storage capacity, graphics card), and comparing with both minimum and recommended requirements. Level 4 recommendations give a specific upgrade (for example, "add 8 GB of RAM to reach 16 GB") with a reason.

## Levels

- **Level 3:** Part A correct; Part B meets every checklist item and never crashes; ten tests of all three kinds with correct boundaries; a recommendation naming three specifications.
- **Level 4:** also neat, helpful output; a test plan that finds and fixes a real problem, explaining what each test checks; a recommendation that uses evidence from the program's output.
- **Level 1–2:** missing requirements, crashes on bad input, few or untyped tests, or vague specifications.

## Common slips

- Comparing `"Windows"` with `platform.system()` on a Mac or Linux computer and calling it a bug: it's a correct FAIL. (`platform.system()` gives `"Darwin"` on macOS.)
- Using `1024 ** 3` for storage, so free space looks smaller than the store's numbers.
- A `try` around the whole program, so one bad answer skips every later check. Accept it if the message is friendly, but Level 4 keeps the `try` short.
- Testing only with their own computer's real values: boundaries need the constants changed.
- Copying the Lesson 9 checklist loop is fine; it's the clearest Level 4 structure.

## Sample solution

Uses only what Module 2 teaches (no functions or loops). Requirements are examples.

```python
# Will It Run? (Module 2 Assignment)
# Name: Sample Solution
# Date: 2026-12-10
# Checks whether this computer meets a program's minimum requirements.
# Program I'm checking: Example Game (sample requirements)
# Source: (the student's link to the requirements page goes here)

import os
import platform
import shutil

GB = 1000 ** 3

# Minimum requirements, from the source above
NEED_OS = "Windows"
NEED_CORES = 4
NEED_FREE_GB = 50
NEED_RAM_GB = 8
TOTAL_REQUIREMENTS = 5

passed = 0     # requirements met
checked = 0    # requirements we could check

print("=== Will It Run? Checking: Example Game ===")
print(f"{'':<18}{'This computer':<15}{'Needs':<10}")

# ----- From the computer -----
system = platform.system()
checked = checked + 1
if system == NEED_OS:
    print(f"{'Operating system:':<18}{system:<15}{NEED_OS:<10}PASS")
    passed = passed + 1
else:
    print(f"{'Operating system:':<18}{system:<15}{NEED_OS:<10}FAIL")

print(f"{'Processor:':<18}{platform.machine()}")

cores = os.cpu_count()
checked = checked + 1
if cores >= NEED_CORES:
    print(f"{'Cores:':<18}{cores:<15}{NEED_CORES:<10}PASS")
    passed = passed + 1
else:
    print(f"{'Cores:':<18}{cores:<15}{NEED_CORES:<10}FAIL")

free_gb = shutil.disk_usage("/").free / GB
free_text = f"{free_gb:.1f} GB"
need_free_text = f"{NEED_FREE_GB} GB"
checked = checked + 1
if free_gb >= NEED_FREE_GB:
    print(f"{'Free space:':<18}{free_text:<15}{need_free_text:<10}PASS")
    passed = passed + 1
else:
    print(f"{'Free space:':<18}{free_text:<15}{need_free_text:<10}FAIL")

# ----- From the user -----
print()
try:
    ram_gb = float(input("How much RAM does this computer have, in GB? "))
    ram_text = f"{ram_gb:.0f} GB"
    need_ram_text = f"{NEED_RAM_GB} GB"
    if ram_gb <= 0 or ram_gb > 1024:
        print("That can't be right: RAM is usually between 2 and 128 GB. RAM not checked.")
    elif ram_gb >= NEED_RAM_GB:
        print(f"{'RAM:':<18}{ram_text:<15}{need_ram_text:<10}PASS")
        checked = checked + 1
        passed = passed + 1
    else:
        print(f"{'RAM:':<18}{ram_text:<15}{need_ram_text:<10}FAIL")
        checked = checked + 1
except ValueError:
    print("Please type the RAM as a number, like 8 or 16. RAM not checked.")

answer = input("Does it have a graphics card with 2 GB or more (yes or no)? ")
answer = answer.strip().lower()
if answer == "yes" or answer == "y":
    print(f"{'Graphics:':<18}{'yes':<15}{'yes':<10}PASS")
    checked = checked + 1
    passed = passed + 1
elif answer == "no" or answer == "n":
    print(f"{'Graphics:':<18}{'no':<15}{'yes':<10}FAIL")
    checked = checked + 1
else:
    print("Please answer yes or no next time. Graphics not checked.")

# ----- Summary -----
print()
print(f"{passed} of {checked} requirements met.")
if passed == checked and checked == TOTAL_REQUIREMENTS:
    print("Will it run? YES")
elif passed == checked:
    print("Will it run? MAYBE: some requirements couldn't be checked. Try again.")
else:
    print(f"Will it run? NO: {checked - passed} requirement(s) not met.")
```

Output on a Mac with 34 GB free (typing `16`, then `yes`):

```text
=== Will It Run? Checking: Example Game ===
                  This computer  Needs     
Operating system: Darwin         Windows   FAIL
Processor:        arm64
Cores:            10             4         PASS
Free space:       34.4 GB        50 GB     FAIL

How much RAM does this computer have, in GB? 16
RAM:              16 GB          8 GB      PASS
Does it have a graphics card with 2 GB or more (yes or no)? yes
Graphics:         yes            yes       PASS

3 of 5 requirements met.
Will it run? NO: 2 requirement(s) not met.
```
