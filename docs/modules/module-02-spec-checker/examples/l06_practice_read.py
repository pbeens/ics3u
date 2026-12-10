battery = int(input("Battery percent? "))
plugged_in = input("Plugged in (y/n)? ") == "y"
if plugged_in and battery < 100:
    print("Charging")
elif not plugged_in and battery <= 10:
    print("Plug in now")
elif battery <= 30:
    print("Low battery")
else:
    print("Battery fine")
