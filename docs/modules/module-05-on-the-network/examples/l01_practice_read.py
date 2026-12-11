import ipaddress

count = 0
for text in ["172.16.0.9", "1.1.1.1", "192.168.0.1", "24.48.1.2"]:
    if ipaddress.ip_address(text).is_private:
        count += 1
print(count, "private addresses")
