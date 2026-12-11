def count_digits(text):
    count = 0
    for ch in text:
        if ch.isdigit():
            count += 1
    return count


print(count_digits("a1b22"), count_digits("none"))
