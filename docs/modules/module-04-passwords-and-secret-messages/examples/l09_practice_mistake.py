def decode(message, shift):
    return encode(message, -shift)


print(decode("khoor", 3))


def encode(message, shift):
    result = ""
    for ch in message:
        result += chr((ord(ch) - ord("a") + shift) % 26 + ord("a"))
    return result
