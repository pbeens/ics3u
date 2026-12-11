import ipaddress

print("Checking...")
address = ipaddress.ip_address("192.168.1.300")
print(address.is_private)
