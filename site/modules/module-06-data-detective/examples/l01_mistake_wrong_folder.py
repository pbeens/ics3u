import os

folder = "sample-folder"
print("Looking in", os.path.join(os.getcwd(), folder))
with os.scandir(folder) as entries:
    for entry in entries:
        print(entry.name)
