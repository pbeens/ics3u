import shutil

usage = shutil.disk_usage("/")
percent_free = usage.free / usage.total
print(f"Free: {percent_free:.1f}%")
