import shutil

GB = 1000 ** 3
free_gb = shutil.disk_usage("/").free / GB
download_gb = 70
has_room = download_gb <= free_gb
print(f"Free: {free_gb:.1f} GB")
print("Room for the download:", has_room)
if has_room:
    print("Go ahead.")
else:
    print("Free up some space first.")
