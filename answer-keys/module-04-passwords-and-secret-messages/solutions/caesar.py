# caesar.py: Caesar cipher with a menu (Module 4, Lesson 9)
# Sample solution.


def encode(message, shift):
    """
    Return message with every letter shifted along the alphabet.
    Capitals stay capitals; anything else is unchanged.
    """
    result = ""
    for ch in message:
        if ch.islower():
            result += chr((ord(ch) - ord("a") + shift) % 26 + ord("a"))
        elif ch.isupper():
            result += chr((ord(ch) - ord("A") + shift) % 26 + ord("A"))
        else:
            result += ch
    return result


def decode(message, shift):
    """
    Return message shifted back by shift.
    """
    return encode(message, -shift)


choice = ""
while choice != "q":
    choice = input("(e)ncode, (d)ecode, (b)reak, or (q)uit? ").strip().lower()
    if choice == "e" or choice == "d":
        message = input("Message: ")
        shift = int(input("Shift: "))
        if choice == "e":
            print(encode(message, shift))
        else:
            print(decode(message, shift))
    elif choice == "b":
        message = input("Message: ")
        for shift in range(26):
            print(shift, decode(message, shift))
