import ipaddress

home = ipaddress.ip_address("192.168.1.24")
new = ipaddress.ip_address("2001:db8::24")
print(home.version, new.version)
print(home.is_private, home.is_loopback)
print(ipaddress.ip_address("127.0.0.1").is_loopback)
