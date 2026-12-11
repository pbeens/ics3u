"""
backup.py: make a dated zip of the sample folder, check every file in it
against the original, and add a line to a log.

Sample solution for the Module 6 Lesson 5 Make and Modify. It only writes new
files, inside ics3u/backups. It never changes the sample folder.
"""
import datetime
import hashlib
import os
import shutil
import zipfile

course = os.path.join(os.path.expanduser("~"), "ics3u")
source = os.path.join(course, "sample-folder")
backups = os.path.join(course, "backups")
os.makedirs(backups, exist_ok=True)


def sha256_of(data):
    """
    Return the SHA-256 hash (as text) of some bytes.
    """
    return hashlib.sha256(data).hexdigest()


def make_backup():
    """
    Make today's zip and return its path.
    """
    today = datetime.date.today().strftime("%Y-%m-%d")
    base = os.path.join(backups, "sample-folder-" + today)
    return shutil.make_archive(base, "zip", root_dir=source)


def verify(zip_path):
    """
    Return how many files were checked and a list of the ones that differ.
    """
    checked = 0
    bad = []
    with zipfile.ZipFile(zip_path) as archive:
        for name in archive.namelist():
            if not name.endswith("/"):           # skip folder entries
                with open(os.path.join(source, name), "rb") as file:
                    original = sha256_of(file.read())
                if original != sha256_of(archive.read(name)):
                    bad.append(name)
                checked += 1
    return checked, bad


zip_path = make_backup()
checked, bad = verify(zip_path)
if bad:
    result = "PROBLEM: " + ", ".join(bad)
else:
    result = "OK"
stamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
line = f"{stamp} {os.path.basename(zip_path)} {checked} files checked: {result}"
print(line)
with open(os.path.join(backups, "backup_log.txt"), "a") as log:
    log.write(line + "\n")
