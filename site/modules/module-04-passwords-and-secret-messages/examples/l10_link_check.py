url = "http://secure-login.mybank.example.net/reset"
print("Uses HTTPS:", url.startswith("https://"))
start = url.find("//") + 2
end = url.find("/", start)
site = url[start:end]
print("Real site:", site)
print("Belongs to mybank.ca:", site.endswith("mybank.ca"))
