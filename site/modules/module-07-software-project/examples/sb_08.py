shift = 3
text = "abc"
out = ""
for letter in text:
    n = ord(letter) - ord("a")
    n = (n + shift) % 26
    out += chr(n + ord("a"))
print(out)
print(len(out) == len(text))
