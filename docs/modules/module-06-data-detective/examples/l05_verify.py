# Runs on your own computer only: it needs your sample folder and a backup.
# Reads the newest backup and checks every file against the original.
import hashlib
import os
import zipfile

course = os.path.join(os.path.expanduser("~"), "ics3u")
source = os.path.join(course, "sample-folder")
backups = os.path.join(course, "backups")

zips = []
for name in os.listdir(backups):
    if name.endswith(".zip"):
        zips.append(name)
zips.sort()
zip_path = os.path.join(backups, zips[-1])
print("Checking", zip_path)

checked = 0
bad = []
with zipfile.ZipFile(zip_path) as archive:
    for name in archive.namelist():
        if not name.endswith("/"):         # skip folder entries
            with open(os.path.join(source, name), "rb") as file:
                original = hashlib.sha256(file.read()).hexdigest()
            copy = hashlib.sha256(archive.read(name)).hexdigest()
            checked += 1
            if original != copy:
                bad.append(name)

print(checked, "files checked,", len(bad), "different")
if bad:
    print("Problems:", bad)
else:
    print("Every file in the backup is identical to the original.")
