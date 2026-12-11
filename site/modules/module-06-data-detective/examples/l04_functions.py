# Five files from sample-folder/music, copied from a real scan.
def total_size(sizes):
    """
    Return the total of a list of sizes.
    """
    total = 0
    for size in sizes:
        total += size
    return total


def biggest_index(sizes):
    """
    Return the index of the biggest size.
    """
    biggest = 0
    for i in range(len(sizes)):
        if sizes[i] > sizes[biggest]:
            biggest = i
    return biggest


names = ["track-01.wav", "track-03.wav", "track-05.wav", "track-07.wav", "track-08.wav"]
sizes = [348706, 125814, 381996, 219646, 368100]

print("Total:", total_size(sizes))
where = biggest_index(sizes)
print("Biggest:", names[where])
