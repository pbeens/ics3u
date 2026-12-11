# Runs on your own computer only. Needs l04_folder_tools.py in the same folder.
import datetime
import os

import l04_folder_tools as tools

root = os.path.join(os.path.expanduser("~"), "ics3u", "sample-folder")

names, paths, sizes, stamps = tools.scan_folder(root)
print(len(names), "files,", tools.total_size(sizes), "bytes")

where = tools.biggest_index(sizes)
print("Biggest:", names[where], sizes[where], "bytes")

where = tools.oldest_index(stamps)
date = datetime.datetime.fromtimestamp(stamps[where])
print("Oldest:", names[where], date.strftime("%Y-%m-%d"))

kinds, counts = tools.count_by_type(names)
print("Types:")
for i in range(len(kinds)):
    print(f"  {kinds[i]:<8}{counts[i]:>4}")

top_names, top_sizes = tools.top_n(names, sizes, 3)
print("Top 3:")
for i in range(len(top_names)):
    print(" ", i + 1, top_names[i], top_sizes[i])
