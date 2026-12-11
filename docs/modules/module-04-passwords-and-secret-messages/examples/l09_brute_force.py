def encode(message, shift):
    result = ""
    for ch in message:
        if ch.islower():
            position = (ord(ch) - ord("a") + shift) % 26
            result += chr(position + ord("a"))
        else:
            result += ch
    return result


secret = "fdw"
for shift in range(26):
    print(shift, encode(secret, -shift))
