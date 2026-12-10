total = 500
used = 125
percent = used / total * 100
print(f"{percent:.1f}%")
print(round(percent))
print("#" * int(percent // 10))
