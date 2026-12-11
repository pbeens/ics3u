# Runs on your own computer only: it needs your sample folder.
# Makes a NEW zip file in ics3u/backups. It never changes the sample folder.
import datetime
import os
import shutil

course = os.path.join(os.path.expanduser("~"), "ics3u")
source = os.path.join(course, "sample-folder")
backups = os.path.join(course, "backups")
os.makedirs(backups, exist_ok=True)

today = datetime.date.today().strftime("%Y-%m-%d")
base = os.path.join(backups, "sample-folder-" + today)
zip_path = shutil.make_archive(base, "zip", root_dir=source)

print("Made", zip_path)
print("Size:", os.path.getsize(zip_path), "bytes")
