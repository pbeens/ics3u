LIMIT = 8


def count_over(values, limit):
    """
    Return how many of the values are greater than the limit.
    """
    count = 0
    for value in values:
        if value > limit:
            count += 1
    return count


print(count_over([3, 9, 5, 12], LIMIT))
