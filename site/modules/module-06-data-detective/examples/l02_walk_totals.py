# Runs on your own computer only: the browser can't see your sample folder.
import datetime
import os

root = os.path.join(os.path.expanduser("~"), "ics3u", "sample-folder")

names = []
sizes = []
stamps = []
for folder, subfolders, files in os.walk(root):
    for name in files:
        path = os.path.join(folder, name)
        names.append(name)
        sizes.append(os.path.getsize(path))
        stamps.append(os.path.getmtime(path))

print(len(names), "files,", sum(sizes), "bytes")

biggest = 0
oldest = 0
for i in range(len(names)):
    if sizes[i] > sizes[biggest]:
        biggest = i
    if stamps[i] < stamps[oldest]:
        oldest = i
print("Biggest:", names[biggest], sizes[biggest], "bytes")
date = datetime.datetime.fromtimestamp(stamps[oldest])
print("Oldest:", names[oldest], date.strftime("%Y-%m-%d"))
