size_mb = 1
steps = 0
while size_mb < 1000:
    size_mb = size_mb * 2
    steps += 1
print(steps, "doublings to reach", size_mb, "MB")
