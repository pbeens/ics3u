"""
extension_report.py: count the sample folder's files by type and save a CSV.

Sample solution for the Module 6 Quick Build (Lesson 2). Read-only except for
the new report file it writes.
"""
import csv
import os

home = os.path.expanduser("~")
root = os.path.join(home, "ics3u", "sample-folder")
folder = os.path.join(home, "ics3u", "module-06", "lesson-02")
os.makedirs(folder, exist_ok=True)
report_path = os.path.join(folder, "extension_report.csv")

kinds = []
counts = []
byte_totals = []
for place, subfolders, files in os.walk(root):
    for name in files:
        kind = os.path.splitext(name)[1].lower()
        if kind == "":
            kind = "(none)"
        if kind not in kinds:
            kinds.append(kind)
            counts.append(0)
            byte_totals.append(0)
        where = kinds.index(kind)
        counts[where] += 1
        byte_totals[where] += os.path.getsize(os.path.join(place, name))

# Sort by type: sort a list of the types, then look each one up.
order = sorted(kinds)

with open(report_path, "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["type", "files", "bytes"])
    for kind in order:
        where = kinds.index(kind)
        writer.writerow([kind, counts[where], byte_totals[where]])
        print(f"{kind:<8}{counts[where]:>4}{byte_totals[where]:>10}")

print(len(kinds), "types,", sum(counts), "files, saved to", report_path)
