# The same five files, with their modified times (seconds since 1970).
names = ["track-01.wav", "track-03.wav", "track-05.wav", "track-07.wav", "track-08.wav"]
stamps = [1690910379, 1719819090, 1748251715, 1763249806, 1667078190]

oldest = 0
for i in range(len(stamps)):
    if stamps[i] < stamps[oldest]:
        oldest = i
print("Oldest:", names[oldest])
print("Its timestamp:", stamps[oldest])
