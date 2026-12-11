letter = "z"
shift = 3
position = ord(letter) - ord("a")
new_position = (position + shift) % 26
print(position, new_position)
print(chr(new_position + ord("a")))
