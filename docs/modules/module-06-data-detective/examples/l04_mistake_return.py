def total_size(sizes):
    """
    Return the total of a list of sizes.
    """
    total = 0
    for size in sizes:
        total += size
    print(total)


sizes = [348706, 125814, 381996]
megabytes = total_size(sizes) / 1000000
print("About", megabytes, "MB")
