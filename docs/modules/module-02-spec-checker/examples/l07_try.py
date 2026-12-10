try:
    gb = float(input("Size in GB? "))
    print(f"That's {gb * 1000:.0f} MB.")
except ValueError:
    print("Please type a number, like 4.7")
print("Done")
