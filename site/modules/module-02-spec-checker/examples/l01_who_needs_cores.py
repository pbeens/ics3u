import os

cores = os.cpu_count()
print(f"This computer has {cores} cores.")
print(f"Email and browsing need 2: {cores >= 2}")
print(f"Gaming needs 6: {cores >= 6}")
print(f"Video editing needs 8: {cores >= 8}")
