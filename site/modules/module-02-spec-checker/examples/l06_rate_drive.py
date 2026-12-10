percent_used = float(input("Percent of the drive used? "))
if percent_used >= 90:
    print("CRITICAL: free up space now")
elif percent_used >= 75:
    print("Getting full")
else:
    print("Plenty of space")
print("Rating done")
