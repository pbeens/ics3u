# Runs on your own computer only: the browser can't see your network.
import platform
import socket

name = socket.gethostname()
probe = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
probe.connect(("8.8.8.8", 80))    # no data is sent; this just picks a route
address = probe.getsockname()[0]
probe.close()

print("platform.node():", platform.node())
print("Host name:      ", name)
print("Local address:  ", address)
