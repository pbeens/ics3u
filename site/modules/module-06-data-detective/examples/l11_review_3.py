def kb(size):
    return size // 1000


def label(size):
    print(kb(size), "KB")


x = kb(2500)
y = label(2500)
print(x, y)
