with open("t.txt", "w") as f:
    f.write("a\n")
with open("t.txt", "a") as f:
    f.write("b\n")
with open("t.txt", "w") as f:
    f.write("c\n")
print(open("t.txt").read().split())
