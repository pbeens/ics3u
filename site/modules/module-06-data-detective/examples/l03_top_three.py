# Six files from the sample folder, in the order a scan found them.
names = ["setup-installer.bin", "track-05.wav", "game-patch.bin",
         "track-08.wav", "driver-update.bin", "track-01.wav"]
sizes = [452161, 381996, 1583269, 368100, 855922, 348706]

top_names = []
top_sizes = []
for i in range(len(sizes)):
    spot = 0
    while spot < len(top_sizes) and top_sizes[spot] >= sizes[i]:
        spot += 1
    top_names.insert(spot, names[i])
    top_sizes.insert(spot, sizes[i])
    if len(top_sizes) > 3:
        top_names.pop()
        top_sizes.pop()

for i in range(len(top_names)):
    print(i + 1, top_names[i], top_sizes[i])
