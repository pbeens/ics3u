try:
    songs = int(input("Songs? "))
    minutes = songs * 3.5
    print(f"About {minutes / 60:.1f} hours of music")
    print(f"{minutes / songs:.1f} minutes per song")
except ValueError:
    print("Type a whole number of songs.")
except ZeroDivisionError:
    print("No songs, no music.")
