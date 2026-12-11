# Five files from sample-folder/music, copied from a real scan.
names = ["track-01.wav", "track-03.wav", "track-05.wav", "track-07.wav", "track-08.wav"]
sizes = [348706, 125814, 381996, 219646, 368100]
wanted = "track-05.wav"

found = -1
for i in range(len(names)):
    if names[i] == wanted:
        found = i
if found == -1:
    print(wanted, "is not in the list")
else:
    print(wanted, "is at index", found, "and is", sizes[found], "bytes")
