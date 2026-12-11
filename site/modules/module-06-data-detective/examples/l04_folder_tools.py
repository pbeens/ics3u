"""
folder_tools.py: functions for investigating a folder.

Every function only reads. Nothing here changes, moves, or deletes a file.
Save this file as folder_tools.py (or keep its name l04_folder_tools.py) in
the same folder as the program that imports it.
"""
import os


def scan_folder(root):
    """
    Return four parallel lists for every file under root: the names, the full
    paths, the sizes in bytes, and the modified times (seconds since 1970).
    Folders and files are visited in sorted order, so every computer gets the
    same lists, and ties are always broken the same way.
    """
    names = []
    paths = []
    sizes = []
    stamps = []
    for folder, subfolders, files in os.walk(root):
        subfolders.sort()                    # a fixed order on every computer
        for name in sorted(files):
            path = os.path.join(folder, name)
            names.append(name)
            paths.append(path)
            sizes.append(os.path.getsize(path))
            stamps.append(os.path.getmtime(path))
    return names, paths, sizes, stamps


def total_size(sizes):
    """
    Return the total of a list of sizes.
    """
    total = 0
    for size in sizes:
        total += size
    return total


def biggest_index(sizes):
    """
    Return the index of the biggest size in a list that isn't empty.
    """
    biggest = 0
    for i in range(len(sizes)):
        if sizes[i] > sizes[biggest]:
            biggest = i
    return biggest


def oldest_index(stamps):
    """
    Return the index of the oldest (smallest) timestamp in a list that isn't empty.
    """
    oldest = 0
    for i in range(len(stamps)):
        if stamps[i] < stamps[oldest]:
            oldest = i
    return oldest


def top_n(names, sizes, n):
    """
    Return two lists, the names and sizes of the n biggest files, biggest first.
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


def file_kind(name):
    """
    Return a file's type: its extension in lower case, or "(none)".
    """
    kind = os.path.splitext(name)[1].lower()
    if kind == "":
        kind = "(none)"
    return kind


def count_by_type(names):
    """
    Return two lists: the types found (sorted) and how many files have each.
    """
    kinds = []
    for name in names:
        kind = file_kind(name)
        if kind not in kinds:
            kinds.append(kind)
    kinds.sort()
    counts = []
    for kind in kinds:
        counts.append(0)
    for name in names:
        counts[kinds.index(file_kind(name))] += 1
    return kinds, counts
