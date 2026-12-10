import os

cores = os.cpu_count()
programs = int(input("How many programs do you run at once? "))
print(f"{cores} cores for {programs} programs")
print(f"Cores per program: {cores / programs:.1f}")
