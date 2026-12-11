MIN_LENGTH = 8
count = 0


def long_enough(text):
    return len(text) >= MIN_LENGTH


def add_one():
    count = 1
    return count


print(long_enough("tiger42"), long_enough("purple-ocean"))
print(add_one())
print(count)
