import ipaddress

print(ipaddress.ip_address("10.1.2.3").is_private)
print(ipaddress.ip_address("8.8.4.4").is_private)
print(ipaddress.ip_address("::1").version)
