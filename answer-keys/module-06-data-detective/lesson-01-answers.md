# Module 6, Lesson 1 — Answers

**Lesson:** What's in This Folder? · **Expectations:** A1.6, A3.1, A4.1, A4.4, C2.1

Teacher-only. Do not publish or link from the site. Every output was produced with Python 3.11 on a sample folder built with the default seed (2026). A folder listing's **order** depends on the operating system; don't mark order.

## Review

1. `sizes[1]` is `0`; `len(sizes)` is `3`; `sizes[3]` stops with `IndexError: list index out of range` (the indexes are 0 to 2).
2. `"w"` empties the file first, so last week's lines are gone. `"a"` adds to the end.
3. Mac: `sample-folder/music`. Windows: `sample-folder\music`.

## Teach

**Building the folder:** `Made 156 files (6.9 MB) in ...` and `Seed: 2026. The same seed always makes the same folder.` If a `sample-folder` exists that the tool didn't make (no marker), it refuses and changes nothing.

**Reading the tool**

- The comment at the top: text notes, CSV data, Python programs, logs, PNG images, WAV sounds, zip archives, sub-folders, awkward names, duplicates, and old dates. It only ever deletes a folder that it made itself (one containing `.sample-folder`).
- `build()` makes: `documents`, `data`, `photos`, `music`, `projects`, `logs`, `downloads`, `old-stuff`, and `empty-folder`.
- `prepare()` checks for the marker file `.sample-folder` (`MARKER`). Without it, the folder is never deleted.
- Writing to a file changes its modified date to *now*, so the dates have to be set after all the writing is done.

**`l01_scan_folder.py`** (one `[file]` line, the hidden marker; order varies):

```text
Looking in /Users/sam/ics3u/sample-folder
[folder] music
[folder] empty-folder
[file]   .sample-folder
[folder] projects
[folder] logs
[folder] old-stuff
[folder] documents
[folder] photos
[folder] data
[folder] downloads
```

## Predict, Then Step

**Browser cell** (Chromium, Pyodide 0.28; checked 2026-12-11):

```text
Home folder: /home/pyodide
What's in it: ['.matplotlib', '.ipython']
Sample folder? False
```

On the classroom computer it shows the real home folder, its contents, and `Sample folder? True`.

**`l01_listing.py`**

1. `game-patch.bin` (1,583,269 bytes).
2. `165 // 1000` is `0`; `0 // 1000` is `0`.
3. Output:

```text
game-patch.bin 1583 KB
download (2).txt 0 KB
photos-backup.zip 0 KB
setup-installer.bin 452 KB
4 files
```

## Investigate

**`l01_file_details.py`** (every size and date matches; order varies):

```text
download (7).txt            0.2 KB   2026-03-24
game-patch.bin           1583.3 KB   2026-08-10
download (6).txt            0.4 KB   2026-06-01
driver-update.bin         855.9 KB   2025-08-22
download (1).txt            0.2 KB   2025-12-14
download (0).txt            0.4 KB   2026-07-25
download (3).txt            0.3 KB   2026-01-26
photos-backup.zip           0.0 KB   2026-07-24
setup-installer.bin       452.2 KB   2025-12-28
download (2).txt            0.2 KB   2026-07-17
download (5).txt            0.3 KB   2026-07-30
download (4).txt            0.4 KB   2026-07-06
download (8).txt            0.3 KB   2025-11-16
```

**`l01_file_age.py`**

```text
old-notes-9.txt is 2947 days old
track-03.wav is 792 days old
game-patch.bin is 21 days old
```

1. `now` is the bigger number (later), so `now - stamps[i]` is positive. The other way gives a negative age.
2. About 8 years (2947 ÷ 365 ≈ 8.1).
3. `game-patch.bin`: it's the biggest file in `downloads`, even though it's the newest. Age alone isn't enough: an old file may be important, and a new one may be a huge installer you no longer need. Size and purpose matter too.

**Organize the folder, on paper**

1. Yes: by size, `game-patch.bin`, `driver-update.bin`, `setup-installer.bin` are at the top; by date, `game-patch.bin` (2026-08-10) is newest. The file browser may show KiB (1024) or round differently.
2. Yes, after showing hidden files.
3. Any three of: `My Essay FINAL (2).txt`, `report card FINAL.py`, the `download (N).txt` files, the `IMG_....png` photos and their `Copy of ...` and `... copy.png` duplicates in `photos/to-sort`, and the files in `documents/` with spaces or capitals. Everyone with seed 2026 sees the same names.
4. Any sensible plan: installers (`.bin`) archived or removed after checking; `download (N).txt` renamed by topic or moved into `documents`; `photos/to-sort` checked for copies; `old-stuff` archived to a zip; music kept. Look for "plan, not move".

**Spot the problem**

- Program A (`l01_mistake_hours.py`):

  ```text
  track-08.wav is 33666 days old
  lab-pc-07.log is 50 days old
  ```

  1. No: 33,666 days is 92 years. Line 6 divides by `60 * 60`, the seconds in an *hour*, so it counts hours. Fix: `// (60 * 60 * 24)`, which gives `1402` and `2` days.
  2. A believable wrong answer gets trusted and acted on (someone might archive a log they think is 50 days old); an obviously wrong one gets noticed.
- Program B (`l01_mistake_wrong_folder.py`): `Looking in /home/pyodide/sample-folder`, then `FileNotFoundError: [Errno 44] No such file or directory: 'sample-folder'` on line 5. On a real computer started in the wrong folder, the path is that folder and the error says `[Errno 2]`. Started in `ics3u`, it lists the ten entries of `sample-folder`.
  3. A relative path is looked up from the current folder: from `ics3u` there's a `sample-folder`; from `lesson-01` there isn't (Module 1, Lesson 6). `l01_scan_folder.py` builds a full path from the home folder with `os.path.expanduser("~")`.
  4. A is a logic error (runs, wrong answer); B is a run-time error (crashes).

## Modify

All three changes together:

```python
names = ["game-patch.bin", "download (2).txt", "photos-backup.zip", "setup-installer.bin", "track-05.wav"]
sizes = [1583269, 165, 0, 452161, 381996]

for i in range(len(names)):
    if sizes[i] == 0:
        print(names[i], "(empty)")
    else:
        print(names[i], round(sizes[i] / 1000, 1), "KB")
print(len(names), "files")
```

```text
game-patch.bin 1583.3 KB
download (2).txt 0.2 KB
photos-backup.zip (empty)
setup-installer.bin 452.2 KB
track-05.wav 382.0 KB
5 files
```

`f"{sizes[i] / 1000:.1f}"` is also fine. For change 3, the size must be added to `sizes` too, in the same position; the last line needs no change, because `len(names)` counts it.

## Make

Sample solution: `solutions/list_folder.py`. Output on the three folders (order varies):

```text
Files in /Users/sam/ics3u/sample-folder/downloads
download (7).txt  0.2 KB  2026-03-24
game-patch.bin  1583.3 KB  2026-08-10
download (6).txt  0.4 KB  2026-06-01
driver-update.bin  855.9 KB  2025-08-22
download (1).txt  0.2 KB  2025-12-14
download (0).txt  0.4 KB  2026-07-25
download (3).txt  0.3 KB  2026-01-26
photos-backup.zip  0.0 KB  2026-07-24
setup-installer.bin  452.2 KB  2025-12-28
download (2).txt  0.2 KB  2026-07-17
download (5).txt  0.3 KB  2026-07-30
download (4).txt  0.4 KB  2026-07-06
download (8).txt  0.3 KB  2025-11-16
13 files
```

```text
Files in /Users/sam/ics3u/sample-folder/music
track-08.wav  368.1 KB  2022-10-29
track-09.wav  244.9 KB  2023-11-11
track-01.wav  348.7 KB  2023-08-01
track-02.wav  282.9 KB  2023-01-13
track-03.wav  125.8 KB  2024-07-01
track-07.wav  219.6 KB  2025-11-15
track-06.wav  292.6 KB  2023-05-20
track-04.wav  280.1 KB  2024-10-19
track-05.wav  382.0 KB  2025-05-26
9 files
```

```text
Files in /Users/sam/ics3u/sample-folder/projects
practice_01.py  0.1 KB  2026-06-19
practice_11.py  0.1 KB  2026-02-16
practice_05.py  0.1 KB  2026-03-05
practice_04.py  0.1 KB  2026-03-28
practice_10.py  0.1 KB  2025-09-21
practice_07.py  0.1 KB  2026-03-14
[folder] report-card
practice_03.py  0.1 KB  2025-09-03
practice_13.py  0.1 KB  2026-05-29
practice_02.py  0.1 KB  2026-05-22
practice_12.py  0.1 KB  2025-09-03
practice_06.py  0.1 KB  2026-01-04
practice_09.py  0.1 KB  2026-04-07
practice_08.py  0.1 KB  2026-01-02
13 files
```

Counts to check: `downloads` 13 files, `music` 9, `projects` 13 plus the `report-card` folder. Look for: one `folder =` (or `part =`) line to change; `.is_file()` or `.is_dir()` used; `names = []` before the loop and `.append()` inside the `if`; the count printed after the loop; nothing that writes, moves, or deletes. Most students pick `downloads` to tidy first (its three `.bin` files are 2.89 MB of the folder's 2.89 MB; the ten small files add up to under 3 KB).

**Extension (dry run):** files over 400 KB are `game-patch.bin` and `driver-update.bin` and `setup-installer.bin` in `downloads`; none in `music` (the biggest is 382.0 KB) or `projects`.

## Exit Ticket

```text
My Essay FINAL (2).txt 242 bytes
[folder] math
README.md 54 bytes
```

2. Any of: a program can delete or change hundreds of files in a second; there's no recycle bin or undo for Python; a bug could destroy real work; you always back up and do a dry run first.
