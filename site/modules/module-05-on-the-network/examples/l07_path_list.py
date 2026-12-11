from urllib.parse import urlparse

path = urlparse("https://example.ca/courses/ics3u/module-05/index.html").path
folders = path.split("/")
print(folders)
print(folders[-1], len(folders))
