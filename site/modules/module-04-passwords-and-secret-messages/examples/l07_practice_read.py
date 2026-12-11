tries_per_minute = 3
combinations = 10 ** 4
minutes = combinations / tries_per_minute
print(f"{combinations:,} PINs")
print(f"{minutes / 60:.1f} hours to try them all")
