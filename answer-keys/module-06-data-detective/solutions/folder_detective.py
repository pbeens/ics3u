"""
folder_detective.py: investigate a folder and report what is in it.

Sample solution for the Module 6 assignment. Read-only: it never changes,
moves, or deletes anything. Change ROOT to investigate a different folder.
"""
import datetime
import hashlib
import os

ROOT = os.path.join(os.path.expanduser("~"), "ics3u", "sample-folder")
NOW = datetime.datetime(2026, 9, 1, 12, 0).timestamp()    # the sample folder's pretend "today"
SHOW = 10               # how many of the biggest files to list
OLDEST = 5              # how many of the oldest files to list
ARCHIVE_DAYS = 730      # not changed for about two years...
ARCHIVE_BYTES = 100000  # ...and at least this big: worth archiving
SECONDS_PER_DAY = 60 * 60 * 24


def scan_folder(root):
    """
    Return four parallel lists for every file under root: names, full paths,
    sizes in bytes, and modified times. Visited in sorted order.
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
    Return three lists, sorted by type: the types, how many files of each, and
    their total bytes. A file with no extension has the type "(none)".
    """
    kinds = []
    for name in names:
        kind = os.path.splitext(name)[1].lower()
        if kind == "":
            kind = "(none)"
        if kind not in kinds:
            kinds.append(kind)
    kinds.sort()
    counts = []
    totals = []
    for kind in kinds:
        counts.append(0)
        totals.append(0)
    for i in range(len(names)):
        kind = os.path.splitext(names[i])[1].lower()
        if kind == "":
            kind = "(none)"
        where = kinds.index(kind)
        counts[where] += 1
        totals[where] += sizes[i]
    return kinds, counts, totals


def top_n(names, sizes, n):
    """
    Return the names and sizes of the n biggest files, biggest first. When two
    files tie, the one scanned first stays first.
    """
    top_names = []
    top_sizes = []
    for i in range(len(sizes)):
        spot = 0
        while spot < len(top_sizes) and top_sizes[spot] >= sizes[i]:
            spot += 1
        top_names.insert(spot, names[i])
        top_sizes.insert(spot, sizes[i])
        if len(top_sizes) > n:
            top_names.pop()
            top_sizes.pop()
    return top_names, top_sizes


def oldest_n(names, stamps, n):
    """
    Return the names and timestamps of the n oldest files, oldest first.
    """
    old_names = []
    old_stamps = []
    for i in range(len(stamps)):
        spot = 0
        while spot < len(old_stamps) and old_stamps[spot] <= stamps[i]:
            spot += 1
        old_names.insert(spot, names[i])
        old_stamps.insert(spot, stamps[i])
        if len(old_stamps) > n:
            old_names.pop()
            old_stamps.pop()
    return old_names, old_stamps


def find_copies(paths):
    """
    Return two parallel lists: the path of each file that is an exact copy of
    an earlier one, and the path of the earlier file (the original).
    """
    seen = []
    originals = []
    copies = []
    copy_of = []
    for path in paths:
        with open(path, "rb") as file:
            digest = hashlib.sha256(file.read()).hexdigest()
        if digest in seen:
            copies.append(path)
            copy_of.append(originals[seen.index(digest)])
        else:
            seen.append(digest)
            originals.append(path)
    return copies, copy_of


def archive_candidates(names, sizes, stamps, now):
    """
    Return the names of files not changed for ARCHIVE_DAYS and at least
    ARCHIVE_BYTES big, as a list.
    """
    found = []
    for i in range(len(names)):
        age = (now - stamps[i]) / SECONDS_PER_DAY
        if age >= ARCHIVE_DAYS and sizes[i] >= ARCHIVE_BYTES:
            found.append(names[i])
    return found


def main():
    """
    Scan ROOT and print the whole report.
    """
    if not os.path.isdir(ROOT):
        print(ROOT, "is not a folder. Build the sample folder first.")
        return
    names, paths, sizes, stamps = scan_folder(ROOT)
    if len(names) == 0:
        print(ROOT, "has no files.")
        return

    print("Folder detective:", ROOT)
    print(len(names), "files,", sum(sizes), "bytes")

    print("\nFiles by type:")
    kinds, counts, totals = count_by_type(names, sizes)
    for i in range(len(kinds)):
        print(f"  {kinds[i]:<8}{counts[i]:>4} files{totals[i]:>10} bytes")

    print("\nThe", SHOW, "biggest files:")
    top_names, top_sizes = top_n(names, sizes, SHOW)
    for i in range(len(top_names)):
        print(f"  {i + 1:>2}. {top_names[i]:<22}{top_sizes[i]:>9} bytes")

    print("\nThe", OLDEST, "oldest files:")
    old_names, old_stamps = oldest_n(names, stamps, OLDEST)
    for i in range(len(old_names)):
        date = datetime.datetime.fromtimestamp(old_stamps[i])
        print(f"  {i + 1}. {old_names[i]:<22}{date.strftime('%Y-%m-%d')}")

    print("\nExact copies:")
    copies, copy_of = find_copies(paths)
    wasted = 0
    for i in range(len(copies)):
        wasted += os.path.getsize(copies[i])
        print(" ", os.path.relpath(copies[i], ROOT), "=", os.path.relpath(copy_of[i], ROOT))
    print(" ", len(copies), "copies;", wasted, "bytes could be freed")

    print("\nWorth archiving (not changed for", ARCHIVE_DAYS // 365, "years and over", ARCHIVE_BYTES // 1000, "KB):")
    for name in archive_candidates(names, sizes, stamps, NOW):
        print("  Would archive", name)


main()
