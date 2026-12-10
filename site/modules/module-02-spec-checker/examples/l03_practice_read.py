import shutil

MB = 1000 ** 2
usage = shutil.disk_usage("/")
free_mb = usage.free // MB
print("Free MB:", free_mb)
print("Songs that fit (5 MB each):", free_mb // 5)
print(f"Used: {usage.used / usage.total * 100:.0f}%")
