# Modified times from the sample folder, in seconds since January 1, 1970.
names = ["old-notes-9.txt", "track-03.wav", "game-patch.bin"]
stamps = [1533605289, 1719819090, 1786419767]
now = 1788278400    # the sample folder's "today": September 1, 2026

for i in range(len(names)):
    days = (now - stamps[i]) // (60 * 60 * 24)
    print(names[i], "is", days, "days old")
