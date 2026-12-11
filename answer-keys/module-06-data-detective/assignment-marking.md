# Module 6 Assignment: Folder Detective — Marking Notes

Teacher-only. Sample solutions: `solutions/folder_detective.py` and `solutions/backup.py`. Total: 4 categories (Knowledge, Application, Thinking, Communication), levels 1–4, as in the table on the assignment page.

## Part A answers (`m06_assignment_read.py`)

```text
['c.txt', 'b.txt']
['x.txt']
[]
```

1. `top_names` and `top_sizes` hold the names and sizes of the biggest files so far, in the **same order** so index `i` describes one file in both. `spot` is where the new file goes: the loop on lines 5 to 7 moves past every size that is bigger than the new one.
2. Trace of the first call (`names` a, b, c, d; `sizes` 30, 50, 50, 10):

| `i` | `spot` | `top_names` | `top_sizes` after the pass |
|---|---|---|---|
| 0 | 0 | `['a.txt']` | `[30]` |
| 1 | 0 | `['b.txt', 'a.txt']` | `[50, 30]` |
| 2 | 0 | `['c.txt', 'b.txt']` (after the pop) | `[50, 50]` |
| 3 | 2 | `['c.txt', 'b.txt']` (inserted at 2, then popped) | `[50, 50]` |

3. `['c.txt', 'b.txt']`, `['x.txt']`, `[]`.
4. The **later** file, `c.txt`, comes first on a tie, because line 6 uses `>`: the test is false for an equal size, so the new file goes *before* the equal one. Changing `>` to `>=` (adding `=`) makes the *earlier* file stay first, which is what the assignment's `top_n` needs. Accept "one character" as adding `=`.
5. Line 10 keeps the list at two items: when a third arrives, the last (smallest) is dropped. With one file the list never exceeds two, so nothing is popped, and the program returns `['x.txt']`.
6. The `for` loop doesn't run for empty lists, so both lists stay empty and the function returns `[]`. It is Lesson 10's *empty folder* test.

## Part B: expected results

The skeleton's `scan_folder` is DONE. On the default sample folder (layout can differ):

Default folder (seed 2026): 157 files, 6945089 bytes; types as in the Extension Report; top ten: `game-patch.bin`, `driver-update.bin`, `setup-installer.bin`, `track-05.wav`, `track-08.wav`, `track-01.wav`, `track-06.wav`, `track-02.wav`, `track-04.wav`, `track-09.wav`; five oldest: `old-notes-9`, `-3`, `-5`, `-8`, `-1`; 10 copies and 198726 bytes; archive candidates `track-01`, `-02`, `-03`, `-06`, `-08`, `-09`.

### Seed 7 (`python3 make_sample_folder.py sample-folder-7 --seed 7`)

```text
Folder detective: /Users/sam/ics3u/sample-folder-7
147 files, 5170193 bytes

Files by type:
  (none)     1 files        59 bytes
  .bin       3 files   2513325 bytes
  .csv       8 files     18134 bytes
  .log       6 files     61243 bytes
  .md        1 files        54 bytes
  .png      56 files    989120 bytes
  .py       15 files      1015 bytes
  .txt      46 files     13328 bytes
  .wav       9 files   1523568 bytes
  .zip       2 files     50347 bytes

The 10 biggest files:
   1. game-patch.bin          1083705 bytes
   2. setup-installer.bin     1004730 bytes
   3. driver-update.bin        424890 bytes
   4. track-02.wav             397082 bytes
   5. track-09.wav             181404 bytes
   6. track-08.wav             172652 bytes
   7. track-05.wav             160570 bytes
   8. track-03.wav             159554 bytes
   9. track-04.wav             141556 bytes
  10. track-07.wav             122670 bytes

The 5 oldest files:
  1. old-notes-2.txt       2018-07-28
  2. old-notes-5.txt       2018-08-05
  3. old-notes-1.txt       2019-06-23
  4. old-notes-6.txt       2020-01-19
  5. old-notes-4.txt       2020-05-15

Exact copies:
  photos/to-sort/Copy of IMG_3597.png = photos/2023/IMG_3597.png
  photos/to-sort/Copy of IMG_4380.png = photos/2023/IMG_4380.png
  photos/to-sort/Copy of IMG_6004.png = photos/2023/IMG_6004.png
  photos/to-sort/IMG_1849 copy.png = photos/2024/IMG_1849.png
  photos/to-sort/IMG_2380 (1).png = photos/2025/IMG_2380.png
  photos/to-sort/IMG_4546 copy.png = photos/2025/IMG_4546.png
  photos/to-sort/IMG_4628 (1).png = photos/2023/IMG_4628.png
  photos/to-sort/IMG_9784 copy.png = photos/2024/IMG_9784.png
  projects/report-card/report_card.py = projects/report-card/report card FINAL.py
  projects/report-card/report_card_old.py = projects/report-card/report card FINAL.py
  10 copies; 134806 bytes could be freed

Worth archiving (not changed for 2 years and over 100 KB):
  Would archive track-02.wav
  Would archive track-03.wav
  Would archive track-06.wav
  Would archive track-08.wav
  Would archive track-09.wav
```

### Seed 42

```text
Folder detective: /Users/sam/ics3u/sample-folder-42
154 files, 6733843 bytes

Files by type:
  (none)     1 files        60 bytes
  .bin       3 files   4468087 bytes
  .csv       7 files     17048 bytes
  .log       6 files     51037 bytes
  .md        1 files        54 bytes
  .png      60 files   1063504 bytes
  .py       20 files      1363 bytes
  .txt      47 files     14455 bytes
  .wav       7 files   1067802 bytes
  .zip       2 files     50433 bytes

The 10 biggest files:
   1. driver-update.bin       1649419 bytes
   2. game-patch.bin          1614991 bytes
   3. setup-installer.bin     1203677 bytes
   4. track-02.wav             247164 bytes
   5. track-06.wav             199896 bytes
   6. track-01.wav             177058 bytes
   7. track-03.wav             145244 bytes
   8. track-05.wav             123660 bytes
   9. track-04.wav              95006 bytes
  10. track-07.wav              79774 bytes

The 5 oldest files:
  1. old-notes-4.txt       2018-06-27
  2. old-notes-5.txt       2018-08-04
  3. old-notes-6.txt       2018-12-10
  4. old-notes-7.txt       2019-09-06
  5. old-notes-3.txt       2020-03-02

Exact copies:
  photos/to-sort/Copy of IMG_2560.png = photos/2023/IMG_2560.png
  photos/to-sort/Copy of IMG_5155.png = photos/2025/IMG_5155.png
  photos/to-sort/Copy of IMG_8006.png = photos/2025/IMG_8006.png
  photos/to-sort/IMG_5923 (1).png = photos/2025/IMG_5923.png
  photos/to-sort/IMG_6751 copy.png = photos/2024/IMG_6751.png
  photos/to-sort/IMG_7117 (1).png = photos/2025/IMG_7117.png
  photos/to-sort/IMG_9056 (1).png = photos/2025/IMG_9056.png
  photos/to-sort/IMG_9114 copy.png = photos/2025/IMG_9114.png
  projects/report-card/report_card.py = projects/report-card/report card FINAL.py
  projects/report-card/report_card_old.py = projects/report-card/report card FINAL.py
  10 copies; 112518 bytes could be freed

Worth archiving (not changed for 2 years and over 100 KB):
  Would archive track-02.wav
  Would archive track-03.wav
```

Students should find their *own* seed's results match these only if they use these seeds. For any seed, check: the types' file counts add up to the folder's file count, the types' bytes to its total, and the copies' count is the same on every run.

## Part B: what to look for

- Every TODO done; `scan_folder` unchanged; docstrings kept; no dictionaries; nothing deleted, moved, or written.
- `count_by_type`: three parallel lists, lower case, `(none)`, sorted by type.
- `top_n` and `oldest_n`: insertion as in Lesson 3 (not `sorted()` or `.sort()` on the whole list); a tie keeps the file scanned first, first in both lists (`>=` in the biggest list's `while`, `<=` in the oldest list's).
- `find_copies`: files opened `"rb"`, SHA-256, two parallel lists, the earlier path is the original.
- `archive_candidates`: `now - stamp >= ARCHIVE_DAYS * SECONDS_PER_DAY` and size at least `ARCHIVE_BYTES`; the result is `track-01`, `-02`, `-03`, `-06`, `-08`, `-09` on the default folder.
- `main()`: reports the empty or missing folder with a message and stops; nothing crashes for an empty folder, a missing folder, or a path to a file.
- `backup.py` in the toolkit runs (the Lesson 5 program, at any level of the Modify and Make).

## Part C: structure chart and test plan

- **Chart:** `main()` at the top; boxes for `scan_folder`, `count_by_type`, `top_n`, `oldest_n`, `find_copies`, `archive_candidates` (and any helper such as `file_kind`); arrows labelled with what each takes and returns. Level 4: marks which functions print and which only return.
- **Test plan:** at least 8 tests, expected results **before** actual. Required: empty folder, one file, missing folder, a file path, a tie, two tests on made-up lists, another seed. Expected results for the made-up tests should be exact.
- A failed test should be investigated: look for the sentence saying whether the program or the expected value was wrong.

## Part D: report

- Findings correct for the student's seed (most space: `.bin` on the default folder, most files: `.png`; they differ because three large `.bin` files outweigh sixty-three small images).
- A dry-run archive plan that lists the candidates, says to **check the backup first** (Lesson 5's hash check), and moves or deletes nothing.
- Two honest limits (the program can't know if a file is still needed; two different files could be the same photo).
- One sentence on 3-2-1: three copies, two kinds of storage, one off-site; an archive is itself a copy and should be backed up.

## Levels

Use the table on the assignment page. Level 3 is the target. For Application, Level 2 is any crash on an empty or missing folder, or a missing TODO; Level 4 adds small functions with clear docstrings and no repeated code.
