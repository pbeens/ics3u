# password_mask.py: shows a made-up password as stars (Module 4, Lesson 3)
# Sample solution. Never type a real password.

secret = input("Make up a password: ")
if len(secret) < 4:
    hidden = "*" * len(secret)
else:
    hidden = "*" * (len(secret) - 2) + secret[-2:]
print("Shown as:", hidden)
print("Length:", len(secret))
print("First and last:", secret[0], secret[-1])
print("Backwards:", secret[::-1])
