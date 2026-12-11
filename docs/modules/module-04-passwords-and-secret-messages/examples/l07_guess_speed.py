import time

target = "7351"    # a made-up PIN
start = time.perf_counter()
guesses = 0
for n in range(10_000):
    guess = f"{n:04d}"
    guesses += 1
    if guess == target:
        break
seconds = time.perf_counter() - start
print("Found", guess, "after", guesses, "guesses")
print(f"{guesses / seconds:,.0f} guesses per second")
