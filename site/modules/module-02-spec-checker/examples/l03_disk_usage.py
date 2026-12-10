import shutil

usage = shutil.disk_usage("/")
print(usage)
print("Total bytes:", usage.total)
print("Free bytes:", usage.free)
