import os

home = os.path.expanduser("~")
print("Home folder:", home)
print("What's in it:", os.listdir(home))
print("Sample folder?", os.path.isdir(os.path.join(home, "ics3u", "sample-folder")))
