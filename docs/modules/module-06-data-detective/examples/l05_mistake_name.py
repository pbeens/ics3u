import datetime

for day in [datetime.date(2026, 9, 14), datetime.date(2026, 9, 15)]:
    name = "sample-folder-backup.zip"
    print(day.strftime("%Y-%m-%d"), "saved as", name)
