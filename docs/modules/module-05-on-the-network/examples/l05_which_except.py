for text in ["25", "abc", "0"]:
    try:
        print(100 / int(text))
    except ValueError:
        print(text, "isn't a number")
    except ZeroDivisionError:
        print("can't divide by zero")
