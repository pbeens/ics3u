"""
list_folder.py: list the files in one folder of the sample folder.

Sample solution for Module 6, Lesson 1 (Make). Read-only: it never changes,
moves, or deletes anything.
"""
import datetime
import os

# Change this one line to list a different folder.
part = "downloads"

home = os.path.expanduser("~")
folder = os.path.join(home, "ics3u", "sample-folder", part)
print("Files in", folder)

names = []
with os.scandir(folder) as entries:
    for entry in entries:
        if entry.is_file():
            info = entry.stat()
            kb = info.st_size / 1000
            date = datetime.datetime.fromtimestamp(info.st_mtime)
            print(f"{entry.name}  {kb:.1f} KB  {date.strftime('%Y-%m-%d')}")
            names.append(entry.name)
        else:
            print("[folder]", entry.name)

print(len(names), "files")
