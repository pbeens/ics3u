# Runs on your own computer only: the browser can't see your sample folder.
import os

root = os.path.join(os.path.expanduser("~"), "ics3u", "sample-folder")
SHOW = 10

top_names = []
top_sizes = []
for folder, subfolders, files in os.walk(root):
    for name in files:
        size = os.path.getsize(os.path.join(folder, name))
        spot = 0
        while spot < len(top_sizes) and top_sizes[spot] >= size:
            spot += 1
        top_names.insert(spot, name)
        top_sizes.insert(spot, size)
        if len(top_sizes) > SHOW:
            top_names.pop()
            top_sizes.pop()

print("The", SHOW, "biggest files:")
for i in range(len(top_names)):
    print(f"{i + 1:>2}. {top_names[i]:<22}{top_sizes[i]:>9} bytes")
