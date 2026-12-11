# Quick Build: File Name Cleaner — Marking Notes

**Module 4, after Lesson 5** · **Expectations:** A3.2

Teacher-only. Do not publish or link from the site.

## Quick checklist

| Requirement | Look for |
|---|---|
| Header | Name, date, purpose |
| `keep_char(ch)` | Returns `True` for letters, digits, `-`, and `.`; `False` otherwise |
| `clean_name(filename)` | Lowercase; spaces to hyphens; calls `keep_char()`; builds a new string; **returns** it and prints nothing |
| Constant | For example `SPACE_REPLACEMENT = "-"` at the top |
| Tests | Five or more names, printed before and after, lined up |
| Scope | No local variable used outside its function |
| Output comment | Expected results and actual output, with differences explained |

## Check values

| Before | After |
|---|---|
| `My Essay FINAL (2).docx` | `my-essay-final-2.docx` |
| `IMG_2041 copy.JPG` | `img2041-copy.jpg` |
| `budget!!.xlsx` | `budget.xlsx` |
| `notes.txt` | `notes.txt` |
| `Report - Draft.pdf` | `report---draft.pdf` without the stretch; `report-draft.pdf` with it |
| `  Two  Spaces.txt` | `--two--spaces.txt` without `.strip()` or the stretch; `two-spaces.txt` with both |

## Sample solution

`solutions/file_name_cleaner.py` (includes the stretch). Its output:

```text
Before                       After
My Essay FINAL (2).docx      my-essay-final-2.docx
IMG_2041 copy.JPG            img2041-copy.jpg
budget!!.xlsx                budget.xlsx
notes.txt                    notes.txt
Report - Draft.pdf           report-draft.pdf
  Two  Spaces.txt            two-spaces.txt
```

## Common problems

- `clean_name()` prints instead of returning, so the before-and-after table can't be built.
- `keep_char()` copied into `clean_name()` instead of called.
- Spaces dropped instead of turned into hyphens, because the space check comes after `keep_char()`.
