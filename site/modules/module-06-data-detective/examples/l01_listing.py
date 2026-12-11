# Four files from sample-folder/downloads, copied from a real listing.
names = ["game-patch.bin", "download (2).txt", "photos-backup.zip", "setup-installer.bin"]
sizes = [1583269, 165, 0, 452161]

for i in range(len(names)):
    print(names[i], sizes[i] // 1000, "KB")
print(len(names), "files")
