def to_kb(size):
    """
    Return a size in bytes as whole kilobytes.
    """
    return size // 1000


sizes = [1308, 7895, 692]
total = 0
for size in sizes:
    total += to_kb(size)
print(total, "KB")
print(to_kb(total * 1000))
