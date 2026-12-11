arrived = ["NOON", "MEET", " AT "]
numbers = [2, 0, 1]
slots = ["", "", ""]
for i in range(len(arrived)):
    slots[numbers[i]] = arrived[i]
print(slots)
print("".join(slots))
