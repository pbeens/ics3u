try:
    ram_gb = int(input("RAM in GB? "))
except ValueError:
    print("Whole numbers only.")
print(f"Double it: {ram_gb * 2} GB")
