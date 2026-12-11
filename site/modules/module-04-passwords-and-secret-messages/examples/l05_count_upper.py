def count_upper(text):
    count = 0
    for ch in text:
        if ch.isupper():
            count += 1
    return count


print(count_upper("PassWord"))
print(count_upper("abc") + 1)
