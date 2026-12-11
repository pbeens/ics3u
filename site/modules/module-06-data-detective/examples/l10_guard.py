def biggest_index(sizes):
    """
    Return the index of the biggest size, or -1 if the list is empty.
    """
    if len(sizes) == 0:
        return -1
    biggest = 0
    for i in range(len(sizes)):
        if sizes[i] > sizes[biggest]:
            biggest = i
    return biggest


for names, sizes in [(["a.txt", "b.txt"], [10, 30]), ([], [])]:
    where = biggest_index(sizes)
    if where == -1:
        print("No files to compare")
    else:
        print("Biggest:", names[where])
