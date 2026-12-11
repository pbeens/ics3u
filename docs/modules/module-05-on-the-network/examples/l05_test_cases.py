def parse_ms(text):
    try:
        ms = float(text)
    except ValueError:
        return -1
    if ms < 0:
        return -1
    return ms


for test in ["25.5", "0", "-3", "fast", ""]:
    print(repr(test), parse_ms(test))
