def biggest_index(sizes):
    """
    Return the index of the biggest size.
    """
    biggest = 0
    for i in range(len(sizes)):
        if sizes[i] > sizes[biggest]:
            biggest = i
    return biggest


names = []
sizes = []
where = biggest_index(sizes)
print("Biggest:", names[where])
