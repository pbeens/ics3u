# Module 2, Lesson 9 — Answers

**Lesson:** Will This Game Run? · **Expectations:** A2.2, C1.1, C1.2

Teacher-only. Do not publish or link from the site.

## Review

1. The number of cores, as an `int` (or `None` if it can't tell, which is rare).
2. `free_gb = shutil.disk_usage("/").free / 1000 ** 3` (or `/ GB` with a constant).
3. Normal, boundary, and invalid.

## Teach: Reading Requirements

| Python can find this | We have to ask |
|---|---|
| Operating system (`platform.system()`, `platform.release()`) | Total RAM |
| Processor type (`platform.machine()`, `platform.processor()`) | Graphics card and its memory |
| Number of cores (`os.cpu_count()`) | Processor model and speed, in most cases |
| Free storage (`shutil.disk_usage()`) | DirectX or other software versions |

Accept reasonable placements, with a reason.

### `l09_requirements.py`

Browser:

```text
Cores: 1 (need 4)  FAIL
Free space: 2 GB (need 50)  FAIL
```

Classroom Mac:

```text
Cores: 10 (need 4)  PASS
Free space: 35 GB (need 50)  FAIL
```

## Predict, Then Step: Cleaning Up Answers

**`l09_mistake_case.py`** (typing `Yes`): `RAM: FAIL`. `"Yes" == "yes"` is `False`: capitals matter.

**`l09_clean_answer.py`**:

```text
[  Yes ]
False
[Yes]
[yes]
True
```

**`l09_graphics_card.py`** (typing `YES`): `Graphics card: PASS`. (` n ` gives `Graphics card: FAIL`; `maybe` gives `Please answer yes or no.`)

## Investigate: A Checklist Loop (`l09_checklist.py`)

```text
Cores                8 /   4  PASS
RAM in GB           16 /   8  PASS
Free space in GB    35 /  50  FAIL
2 of 3 requirements met
```

1. Three. Each is the requirement's name, what the computer has, and what the program needs.
2. First time: `"Cores"`, `8`, `4`. Third time: `"Free space in GB"`, `35`, `50`.
3. As above. `passed` is 2.

## Modify

1. Add the line inside the list (with a comma after the line before it). Output adds `Graphics memory in GB 4 /   2  PASS` (lined up), and `3 of 4 requirements met`.
2. Change `35` to `50` or more.
3. ```python
   if passed == len(checks):
       print("Will it run? YES")
   else:
       print("Will it run? NO")
   ```

## Make

`will_it_run_draft.py` with requirements as constants and a source link, checks for cores and free space, questions about RAM (`try`/`except`) and the graphics card (`.strip().lower()`), and PASS or FAIL for each. See `assignment-marking.md`.

## Exit Ticket

```text
no
FAIL
```

`answer` is `"no"`, but `6 >= 8` is `False`, so the `and` is `False`.
