short_complex = 94 ** 8     # 8 characters, every key
long_simple = 26 ** 16      # 16 lowercase letters
print(f"{short_complex:,}")
print(f"{long_simple:,}")
print("Longer wins:", long_simple > short_complex)
print(f"{long_simple / short_complex:,.0f} times as many")
