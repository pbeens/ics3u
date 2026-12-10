NEED_RAM_GB = 8
NEED_FREE_GB = 40
try:
    ram_gb = int(input("RAM in GB? "))
    free_gb = float(input("Free space in GB? "))
    if ram_gb >= NEED_RAM_GB and free_gb >= NEED_FREE_GB:
        print("Both requirements met")
    elif ram_gb >= NEED_RAM_GB:
        print(f"Free up {NEED_FREE_GB - free_gb:.1f} GB")
    else:
        print("Not enough RAM")
except ValueError:
    print("Numbers only")
