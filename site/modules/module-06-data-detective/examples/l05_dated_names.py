import datetime

day = datetime.date(2026, 9, 14)
for _ in range(3):
    print("sample-folder-" + day.strftime("%Y-%m-%d") + ".zip")
    day = day + datetime.timedelta(days=1)
