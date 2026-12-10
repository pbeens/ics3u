import shutil

print("Checking the USB key...")
usage = shutil.disk_usage("/no/such/drive")
print("Free:", usage.free)
