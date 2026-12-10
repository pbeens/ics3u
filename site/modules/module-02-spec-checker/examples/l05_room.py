free_gb = float(input("Free space in GB? "))
download_gb = float(input("Download size in GB? "))
if download_gb <= free_gb:
    print("There's room. Go ahead.")
    print(f"You'll have {free_gb - download_gb:.1f} GB left.")
else:
    print("Not enough space.")
    print(f"Free up {download_gb - free_gb:.1f} GB first.")
print("Check complete.")
