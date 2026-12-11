def encode(message, shift):
    result = ""
    for ch in message:
        result += chr(ord(ch) + shift)
    return result


print(encode("abc", 3))
print(encode("xyz", 3))
