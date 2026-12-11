ports = [22, 53, 80, 443]
services = ["SSH (remote login)", "DNS", "HTTP (web)", "HTTPS (secure web)"]
for i in range(len(ports)):
    print(f"{ports[i]:>5}  {services[i]}")
