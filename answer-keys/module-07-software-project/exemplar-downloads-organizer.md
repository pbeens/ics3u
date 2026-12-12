# Module 7: Exemplar Project, Downloads Organizer

Teacher-only. A worked example of every deliverable at Level 3–4 for the running example. Use it to calibrate marking; don't hand it to students before they have drafted their own. The program is `solutions/downloads_organizer.py` (a dry run; it never moves a file).

## Specification

**Problem.** Mr. Ruiz needs to find files in his Downloads folder so that he can answer the accountant in minutes, not twenty.

**Questions I asked, and what I heard.**

1. "Tell me about the last time you couldn't find a file." *Tuesday; the accountant's receipt; twenty minutes.*
2. "What's in there?" *Phone photos, PDFs, installers.*
3. "What would you want a program to do?" *Sort it by type. But never delete.*
4. "Why not delete?" *Lost a tax form last time.*
5. "How would you want it to talk to you?" *Plain words. I don't read carefully.*

**The program must:**

1. Show which folder each file would go in (pictures, documents, music, other).
2. Show how many files would go in each folder.
3. Say "Nothing was moved." every time it shows a plan.
4. Tell the user what they typed when a menu choice is wrong.
5. Say so, in plain words, when a folder can't be read.

**The program must not:** delete, rename, or move any file.

**Not required:** actually moving the files (a later version, after Mr. Ruiz has seen the plan); subfolders; undo.

**Questions still open:** should the Documents folder include spreadsheets? (Decided: `.csv` yes, other types go to Other.)

## Design Page

```text
             main
            /    \
   plan_moves     show_plan      show_summary     show_menu
        |
  category_for      list_files
```

- `main`: asks for a folder, then runs the menu until the user quits.
- `list_files(folder)`: takes a folder path and returns the sorted file names, or `None` if it can't be read.
- `category_for(name)`: takes a file name and returns the folder name.
- `plan_moves(names)`: takes file names and returns a list of folders, one for each.
- `show_plan(names, destinations)`: prints the plan and "Nothing was moved."
- `show_summary(destinations)`: prints how many files each folder would get.
- `show_menu()`: prints the three choices.

**Screens.** Start: `Folder to look at (press Enter for your Downloads):`. Result: `trip.JPG -> Pictures`. Error: `Please type 1, 2, or 3. You typed '9'.`

## Test Plan, with Results

Expected results were written before the code (Lesson 6). Actual results are from running `category_for` on each input.

| ID | Scenario | Input | Expected | Actual | Result |
|---|---|---|---|---|---|
| 1 | ordinary picture | `holiday.jpg` | `Pictures` | `Pictures` | pass |
| 2 | capital letters | `TRIP.JPG` | `Pictures` | `Pictures` | pass |
| 3 | ordinary document | `essay.docx` | `Documents` | `Documents` | pass |
| 4 | pdf | `notes.pdf` | `Documents` | `Documents` | pass |
| 5 | music | `song.mp3` | `Music` | `Music` | pass |
| 6 | other type | `setup.exe` | `Other` | `Other` | pass |
| 7 | no extension | `README` | `Other` | `Other` | pass |
| 8 | two extensions | `archive.pdf.exe` | `Other` | `Other` | pass |
| 9 | empty name | *(empty)* | `Other` | `Other` | pass |
| 10 | folder that doesn't exist | `/no/such/folder` | `list_files` returns `None` and the program says it can't read it | as expected | pass |
| 11 | wrong menu choice | `9` | `Please type 1, 2, or 3. You typed '9'.` | as expected | pass |

**Bug record (Lesson 6 history).** Test 2 failed on the first version, which only matched lower-case endings. Fixed with `name = name.lower()`. Found by the edge test, not by the author's own typing. Test 8 failed when an early version used `".pdf" in name`; changed to `endswith`, then re-ran all tests (Lesson 10).

## Sample Status Report (Period 3)

**Project:** Downloads Organizer · **Period:** 3 · **Date:** (any)

**Milestones:** specification ✔ · design ✔ · all functions run ✔ · test plan finished → (moved to next period: needs tests 10 and 11 run)

**Work done:** wrote `list_files` and `show_summary`; the program runs from start to quit; tests 1 to 9 pass; renamed `f` to `list_files` and added docstrings.

**Work outstanding:** run tests 10 and 11; the user guide; ask Mr. Ruiz whether `.csv` should be in Documents.

**Problems:** `os.listdir` also lists folders; used `os.path.isfile` to keep only files (found it in the documentation).

**Plan for next period:** run the whole plan with a partner; write bug reports for anything that fails.

## User Guide (one page)

**What this program does.** It looks at a folder and shows where each file would go if you sorted it. It never moves, renames, or deletes anything.

**How to run it.**

1. Open `downloads_organizer.py` and click Run.
2. Type the folder to look at, or press Enter to use your Downloads folder.
3. Type 1, 2, or 3 and press Enter.

**What each choice means.** 1 shows every file and where it would go. 2 shows how many files would go in each folder. 3 quits.

**An example.** `Your choice: 2` shows `Pictures: 5`, `Documents: 3`, `Music: 2`, `Other: 2`.

**When something goes wrong.** *"I can't read that folder"*: check the folder name. *"Please type 1, 2, or 3"*: type one of those numbers.

**What it will not do.** Move or delete files.

**Known problems.** It doesn't look inside subfolders. It treats `.csv` as a document and every other spreadsheet type as Other.
