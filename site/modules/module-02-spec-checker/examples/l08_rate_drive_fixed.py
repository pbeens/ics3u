# Rule: 90% or more used is CRITICAL, 75% or more is LOW,
# anything less is OK. Below 0 or above 100 is impossible.
try:
    percent_used = float(input("Percent used? "))
    if percent_used < 0 or percent_used > 100:
        print("Impossible: a drive is 0 to 100% used.")
    elif percent_used >= 90:
        print("CRITICAL")
    elif percent_used >= 75:
        print("LOW")
    else:
        print("OK")
except ValueError:
    print("Please type a number.")
