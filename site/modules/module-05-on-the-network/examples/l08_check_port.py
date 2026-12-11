# Runs on your own computer only. Start a server first: python -m http.server 8000
import socket

PORT = 8000
try:
    socket.create_connection(("localhost", PORT), timeout=1).close()
    print("Something is answering on port", PORT)
except ConnectionRefusedError:
    print("Nothing is answering on port", PORT, "- is the server running?")
except OSError:
    print("Couldn't check port", PORT)
