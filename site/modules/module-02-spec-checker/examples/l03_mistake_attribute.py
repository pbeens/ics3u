import shutil

usage = shutil.disk_usage("/")
print("Checking drive...")
print("Size:", usage.size)
