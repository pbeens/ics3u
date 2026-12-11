# Runs on your own computer only: the browser can't see your sample folder.
import os

home = os.path.expanduser("~")
folder = os.path.join(home, "ics3u", "sample-folder")
print("Looking in", folder)

with os.scandir(folder) as entries:
    for entry in entries:
        if entry.is_dir():
            print("[folder]", entry.name)
        else:
            print("[file]  ", entry.name)
