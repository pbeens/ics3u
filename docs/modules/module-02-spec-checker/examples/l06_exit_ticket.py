free_gb = 30
total_gb = 250
percent_free = free_gb / total_gb * 100
if percent_free < 10:
    print("Critical")
elif percent_free < 25 and total_gb < 500:
    print("Low")
else:
    print("OK")
