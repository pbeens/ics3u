# Rule: hours = battery capacity (Wh) / power draw (W).
# A draw of 0 or less is impossible.
try:
    capacity_wh = float(input("Battery capacity in Wh? "))
    draw_w = float(input("Power draw in W? "))
    if draw_w < 0:
        print("Power draw must be more than 0 W.")
    else:
        print(f"About {capacity_wh / draw_w:.1f} hours")
except ValueError:
    print("Numbers only.")
