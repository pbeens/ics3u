for ch in ["A", "é", "€", "😀"]:
    size = len(ch.encode("utf-8"))
    print(ch, ord(ch), size, "bytes")
