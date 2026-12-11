def count_big(sizes):
    """
    Return how many sizes are over 300000.
    """
    count = 0
    for size in sizes:
        if size > 300000:
            count += 1
    return count


sizes = [348706, 125814, 381996, 219646, 368100]
count_big(sizes)
print("Big files:", count)
