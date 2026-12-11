"""
duplicate_finder.py: list every file that is an exact copy of another.

Sample solution for the Module 6 Quick Build (Lesson 5). Read-only.
"""
import hashlib
import os

root = os.path.join(os.path.expanduser("~"), "ics3u", "sample-folder")

paths = []
for place, subfolders, files in os.walk(root):
    for name in files:
        paths.append(os.path.join(place, name))
paths.sort()          # a fixed order, so the same file is always the "original"

seen = []             # one hash for each different file
originals = []        # the path of the first file with that hash
copies = 0
wasted = 0
for path in paths:
    with open(path, "rb") as file:
        digest = hashlib.sha256(file.read()).hexdigest()
    if digest in seen:
        original = originals[seen.index(digest)]
        size = os.path.getsize(path)
        copies += 1
        wasted += size
        print(os.path.relpath(path, root), "=", os.path.relpath(original, root), f"({size} bytes)")
    else:
        seen.append(digest)
        originals.append(path)

print(copies, "copies;", wasted, "bytes could be freed")
