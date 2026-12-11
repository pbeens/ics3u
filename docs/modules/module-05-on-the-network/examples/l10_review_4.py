for v in ["8", "0", "x"]:
    try:
        print(24 / int(v))
    except ZeroDivisionError:
        print("zero")
    except ValueError:
        print("bad")
