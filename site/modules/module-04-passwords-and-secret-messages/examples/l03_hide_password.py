secret = "tiger42"    # a made-up password
hidden = "*" * (len(secret) - 2) + secret[-2:]
print("You typed:", hidden)
print("Length:", len(secret))
