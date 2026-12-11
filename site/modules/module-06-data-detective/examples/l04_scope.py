LIMIT = 300000    # a global: any function can read it


def count_big(sizes):
    """
    Return how many sizes are over LIMIT.
    """
    count = 0     # a local: it exists only inside this function
    for size in sizes:
        if size > LIMIT:
            count += 1
    return count


sizes = [348706, 125814, 381996, 219646, 368100]
print(count_big(sizes))
print(count_big([10, 20]))
print(LIMIT)
