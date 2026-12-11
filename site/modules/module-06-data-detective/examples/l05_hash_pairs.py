# Runs on your own computer only: it needs your sample folder.
import hashlib
import os

photos = os.path.join(os.path.expanduser("~"), "ics3u", "sample-folder", "photos")
paths = [
    os.path.join(photos, "2025", "IMG_1534.png"),
    os.path.join(photos, "to-sort", "Copy of IMG_1534.png"),
    os.path.join(photos, "2025", "IMG_8956.png"),
    os.path.join(photos, "to-sort", "IMG_6286 (1).png"),
]

for path in paths:
    with open(path, "rb") as file:
        digest = hashlib.sha256(file.read()).hexdigest()
    print(digest[:12], os.path.getsize(path), os.path.basename(path))
