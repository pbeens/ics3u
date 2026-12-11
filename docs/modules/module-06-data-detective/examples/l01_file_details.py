# Runs on your own computer only: the browser can't see your sample folder.
import datetime
import os

home = os.path.expanduser("~")
folder = os.path.join(home, "ics3u", "sample-folder", "downloads")

with os.scandir(folder) as entries:
    for entry in entries:
        if entry.is_file():
            info = entry.stat()
            kb = info.st_size / 1000
            date = datetime.datetime.fromtimestamp(info.st_mtime)
            print(f"{entry.name:<22}{kb:>9.1f} KB   {date.strftime('%Y-%m-%d')}")
