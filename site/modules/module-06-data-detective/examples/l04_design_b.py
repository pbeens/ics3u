# Design B: one small function for each job.
def total_size(sizes):
    """
    Return the total of a list of sizes.
    """
    total = 0
    for size in sizes:
        total += size
    return total


def biggest_name(names, sizes):
    """
    Return the name of the file with the biggest size.
    """
    biggest = 0
    for i in range(len(sizes)):
        if sizes[i] > sizes[biggest]:
            biggest = i
    return names[biggest]


names = ["track-01.wav", "track-03.wav", "track-05.wav", "track-07.wav", "track-08.wav"]
sizes = [348706, 125814, 381996, 219646, 368100]
print(len(names), "files,", total_size(sizes), "bytes")
print("Biggest:", biggest_name(names, sizes))
