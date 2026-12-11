# web_address_splitter.py: splits web addresses by hand and checks them.
# Sample solution, Module 5 Quick Build (Lesson 7).
from urllib.parse import urlparse


def split_url(url):
    """
    Return the scheme, site, and path of url, found with .find() and slices.
    An address with no path gets the path "/".
    """
    start = url.find("//") + 2
    scheme = url[:start - 3]
    end = url.find("/", start)
    if end == -1:
        site = url[start:]
        path = "/"
    else:
        site = url[start:end]
        path = url[end:]
    return scheme, site, path


TESTS = [
    "https://www.example.ca/news/today.html",
    "http://example.com",
    "https://example.ca",
    "https://school.example.ca/courses/ics3u/module-05/index.html",
    "http://games.example.com/top/list.html",
]

for url in TESTS:
    scheme, site, path = split_url(url)
    print(url)
    print(f"  scheme: {scheme}   site: {site}   path: {path}")
    if scheme == "https":
        message = "Secure (HTTPS)."
    else:
        message = "Not secure: anyone on the network could read it."
    print(f"  {message} Matches urlparse: {site == urlparse(url).hostname}")
