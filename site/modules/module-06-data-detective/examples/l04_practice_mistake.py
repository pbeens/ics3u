def to_kb(size):
    """
    Return a size in bytes as whole kilobytes.
    """
    return size // 1000


print(to_kb(7895))
print(to_kb())
