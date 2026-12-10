percent_used = 72
filled = percent_used // 5
empty = 20 - filled
bar = "#" * filled + "-" * empty
print(f"[{bar}] {percent_used}%")
