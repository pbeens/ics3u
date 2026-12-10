import shutil

GB = 1000 ** 3
usage = shutil.disk_usage("/")
total_gb = usage.total / GB
used_gb = usage.used / GB
free_gb = usage.free / GB
percent_used = usage.used / usage.total * 100

print(f"Total: {total_gb:8.1f} GB")
print(f"Used:  {used_gb:8.1f} GB")
print(f"Free:  {free_gb:8.1f} GB")
print(f"Full:  {percent_used:8.1f} %")
