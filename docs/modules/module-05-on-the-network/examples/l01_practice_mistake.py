import ipaddress

address = ipaddress.ip_address("192.168.1.24")
print("Version", address.version)
print("Private:", address.is_private())
