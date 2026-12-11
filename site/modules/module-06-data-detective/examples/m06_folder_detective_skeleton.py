# folder_detective.py: Folder Detective (Module 6 Assignment)
# Name:
# Date:
#
# ===== Part A: Read =====
# Answer the Part A questions here, in comments.
# 1.
# 2.
# 3.
# 4.
# 5.
# 6.
#
# ===== Part B: Write =====
# Complete every TODO, then delete the word TODO.
# Don't change the function marked DONE.
# Read-only: this program must never change, move, or delete a file.
# Runs on your own computer only: the browser can't see your sample folder.

import datetime
import hashlib
import os

ROOT = os.path.join(os.path.expanduser("~"), "ics3u", "sample-folder")    # change for your seed's folder
NOW = datetime.datetime(2026, 9, 1, 12, 0).timestamp()    # the sample folder's pretend "today"
SHOW = 10               # how many of the biggest files to list
OLDEST = 5              # how many of the oldest files to list
ARCHIVE_DAYS = 730      # not changed for about two years...
ARCHIVE_BYTES = 100000  # ...and at least this big: worth archiving
SECONDS_PER_DAY = 60 * 60 * 24


def scan_folder(root):
    """
    DONE. Return four parallel lists for every file under root: names, full
    paths, sizes in bytes, and modified times. Visited in sorted order.
    """
    names = []
    paths = []
    sizes = []
    stamps = []
    for folder, subfolders, files in os.walk(root):
        subfolders.sort()
        for name in sorted(files):
            path = os.path.join(folder, name)
            names.append(name)
            paths.append(path)
            sizes.append(os.path.getsize(path))
            stamps.append(os.path.getmtime(path))
    return names, paths, sizes, stamps


def count_by_type(names, sizes):
    """
    TODO: Return three lists, sorted by type: the types (such as ".png"), how
    many files of each type, and their total bytes. A file with no extension
    has the type "(none)". Types are lower case.
    """
    return [], [], []


def top_n(names, sizes, n):
    """
    TODO: Return two lists, the names and sizes of the n biggest files,
    biggest first. Keep the list in order as you go (insert each file where it
    belongs, drop the extra one), the way Lesson 3 did. When two files tie,
    the one scanned first stays first.
    """
    return [], []


def oldest_n(names, stamps, n):
    """
    TODO: Return two lists, the names and timestamps of the n oldest files,
    oldest first. Same method as top_n.
    """
    return [], []


def find_copies(paths):
    """
    TODO: Return two parallel lists: the path of each file that is an exact
    copy (same SHA-256 hash) of an earlier file in paths, and the path of the
    earlier file. Open each file in "rb" mode.
    """
    return [], []


def archive_candidates(names, sizes, stamps, now):
    """
    TODO: Return a list of the names of files that haven't changed for at
    least ARCHIVE_DAYS days (compare with now) and are at least ARCHIVE_BYTES
    big.
    """
    return []


def main():
    """
    TODO: Print the report. If ROOT isn't a folder, or has no files, say so
    and stop. Otherwise show: the number of files and total bytes; files by
    type; the SHOW biggest files; the OLDEST oldest files (with dates); every
    exact copy and how many bytes they waste; and "Would archive ..." for each
    candidate. Print only. Never change a file.
    """
    names, paths, sizes, stamps = scan_folder(ROOT)
    print(len(names), "files")


main()
