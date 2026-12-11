# Quick Build: Username Maker — Marking Notes

**Module 4, after Lesson 4** · **Expectations:** A3.1

Teacher-only. Do not publish or link from the site.

## Quick checklist

| Requirement | Look for |
|---|---|
| Header | Name, date, purpose |
| Clean input | `.strip()` on each input |
| Punctuation | `.replace()` removes spaces, hyphens, and apostrophes from the last name |
| Username | First initial + `[:6]` of the cleaned last name + `year[-2:]`, all `.lower()` |
| Year check | `.isdigit()` and `len(year) == 4`, with a friendly message |
| Name check | `.isalpha()` on the first name and cleaned last name, with a friendly message |
| Test table | Planned first, with expected and actual columns, pasted at the bottom |

## Check values

| First | Last | Year | Output |
|---|---|---|---|
| Ada | Lovelace | 2029 | `alovela29` |
| `  grace` | O'Brien-Hopper | 2028 | `gobrien28` |
| Sam | Li | 2027 | `sli27` |
| Sam | Li | twenty | year message |
| R2 | D2 | 2030 | name message |

## Sample solution

`solutions/username_maker.py`:

```python
first = input("First name: ").strip()
last = input("Last name: ").strip()
year = input("Graduation year: ").strip()

clean_last = last.replace(" ", "").replace("-", "").replace("'", "")

if not (year.isdigit() and len(year) == 4):
    print("The year must be four digits, like 2029.")
elif not (first.isalpha() and clean_last.isalpha()):
    print("Names can only have letters, spaces, hyphens, and apostrophes.")
else:
    username = (first[0] + clean_last[:6] + year[-2:]).lower()
    print("Your username is: " + username)
```

## Common problems

- `.upper()` or `.replace()` called without storing the result (Lesson 4's Program A).
- `first[0]` taken before `.strip()`, so the username starts with a space.
- An empty first name crashes on `first[0]` (`IndexError`). `.isalpha()` is `False` for `""`, so checking names *before* building the username prevents it; a Level 4 detail.
