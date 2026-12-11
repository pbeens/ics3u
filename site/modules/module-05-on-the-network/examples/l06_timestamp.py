# Runs anywhere, but the time is different every run.
import datetime

now = datetime.datetime.now()
print(now)
print(now.strftime("%Y-%m-%d %H:%M"))
