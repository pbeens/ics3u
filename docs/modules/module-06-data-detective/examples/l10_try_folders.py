# Runs on your own computer only. Needs l04_folder_tools.py in the same folder.
import os

import l04_folder_tools as tools

sample = os.path.join(os.path.expanduser("~"), "ics3u", "sample-folder")
folders = [
    sample,
    os.path.join(sample, "empty-folder"),
    os.path.join(sample, "downloads", "photos-backup.zip"),    # a file, not a folder
    os.path.join(sample, "no-such-folder"),
]

for folder in folders:
    name = os.path.basename(folder)
    if not os.path.isdir(folder):
        print(name + ": not a folder, so there is nothing to scan")
    else:
        names, paths, sizes, stamps = tools.scan_folder(folder)
        if len(names) == 0:
            print(name + ": no files")
        else:
            print(name + ":", len(names), "files,", tools.total_size(sizes), "bytes")
