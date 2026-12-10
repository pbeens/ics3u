import math

pages = int(input("Pages to print? "))
pages_per_minute = 20
minutes = math.ceil(pages / pages_per_minute)
print(f"{pages} pages take about {minutes} minutes")
if minutes > 5:
    print("Send it to the faster office printer")
