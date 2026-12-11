# Five files from sample-folder/music, copied from a real scan.
names = ["track-01.wav", "track-03.wav", "track-05.wav", "track-07.wav", "track-08.wav"]
sizes = [348706, 125814, 381996, 219646, 368100]

count = 0
total = 0
for size in sizes:
    count += 1
    total += size
print(count, "files,", total, "bytes")
print("Average:", total // count, "bytes")
