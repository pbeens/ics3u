# Runs on your own computer only. A break reminder with short demo times.
import time

WORK_SECONDS = 5       # for real use: 20 * 60 (twenty minutes)
LOOK_SECONDS = 3       # for real use: 20 (twenty seconds)
ROUNDS = 3

for round_number in range(1, ROUNDS + 1):
    print("Round", round_number, "- working...")
    time.sleep(WORK_SECONDS)
    print("BREAK: look at something 20 feet (6 metres) away.")
    time.sleep(LOOK_SECONDS)
print("Done. Back to work, with your shoulders down.")
