import ipaddress

for text in ["192.168.1.24", "10.0.0.5", "142.250.65.78"]:
    address = ipaddress.ip_address(text)
    print(text, "private:", address.is_private)
