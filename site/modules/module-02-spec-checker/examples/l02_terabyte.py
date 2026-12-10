drive_bytes = 1000 ** 4
print("Bytes on the box:", drive_bytes)
print("GB, the box's way:", drive_bytes / 1000 ** 3)
print("GB, Windows' way:", drive_bytes / 1024 ** 3)
print(f"GB, Windows' way: {drive_bytes / 1024 ** 3:.0f}")
