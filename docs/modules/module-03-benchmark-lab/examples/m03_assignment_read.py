def accuracy(target, typed):
    correct = 0
    for i in range(len(target)):
        if i < len(typed) and typed[i] == target[i]:
            correct += 1
    return correct / len(target) * 100


print(f"{accuracy('fast cpu', 'fast cpu'):.0f}%")
print(f"{accuracy('fast cpu', 'fast cup'):.0f}%")
print(f"{accuracy('fast cpu', 'fast'):.0f}%")
