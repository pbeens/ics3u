secret = "wkh vhfuhw phhwlqj lv dw wkh wuhh qhdu wkh ulyhu ehiruh wkh vxq vhwv"
best_letter = ""
best_count = 0
for ch in "abcdefghijklmnopqrstuvwxyz":
    count = secret.count(ch)
    if count > best_count:
        best_letter = ch
        best_count = count
print("Most common:", best_letter, best_count)
shift = (ord(best_letter) - ord("e")) % 26
print("Guess: shift", shift)
