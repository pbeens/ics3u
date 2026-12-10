ram_gb = int(input("RAM in GB? "))
needed_gb = 16
print(ram_gb >= needed_gb)
if ram_gb >= needed_gb:
    print("Enough memory")
else:
    print(f"Add {needed_gb - ram_gb} GB")
print("Memory check done")
