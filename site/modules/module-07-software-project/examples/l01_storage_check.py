# One piece of the Lab Health Check, written and tested with fake numbers.
total_gb = 500
free_gb = 60

percent_free = free_gb / total_gb * 100
print("Free space:", round(percent_free), "percent")

if percent_free < 10:
    rating = "FAIL"
elif percent_free < 20:
    rating = "WARN"
else:
    rating = "OK"
print("Storage:", rating)
