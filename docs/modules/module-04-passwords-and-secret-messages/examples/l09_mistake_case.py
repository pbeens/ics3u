def encode(message, shift):
    result = ""
    for ch in message:
        if ch.isalpha():
            position = (ord(ch) - ord("a") + shift) % 26
            result += chr(position + ord("a"))
        else:
            result += ch
    return result


print(encode("hi", 3))
print(encode("Hi", 3))
