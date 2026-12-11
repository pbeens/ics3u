# Module 5, Lesson 8 — Answers

**Lesson:** Be the Server · **Expectations:** A3.1, A4.1, A4.4, B3.3

Teacher-only. Do not publish or link from the site.

## Review

1. Scheme `https`, site `example.ca`, path `/a/b.html`.
2. This computer (loopback).
3. `TimeoutError`.

## Teach

**`l08_ports.py`**

```text
   22  SSH (remote login)
   53  DNS
   80  HTTP (web)
  443  HTTPS (secure web)
```

The server demo: `http://localhost:8000/` shows the starter page, and the terminal logs a line such as `127.0.0.1 - - [date] "GET / HTTP/1.1" 200 -` for each request (the browser often asks for `/favicon.ico` too, which gives a 404 line: harmless).

## Predict, Then Step (`l08_find_port.py`)

1. `http://192.168.1.24:8000/`.
2. `None`.
3. Output:

```text
192.168.1.24 8000
example.ca 443
localhost 80
```

## Investigate

**Serve your own page**: on the same computer, `localhost` always works. A neighbour's visit appears in *your* terminal with *their* address. It fails if a firewall on either computer, or the school network, blocks port 8000, or if the computers are on separate networks (isolated Wi-Fi).

**Is anyone there?** (`l08_check_port.py`): with the server running, `Something is answering on port 8000`; after Ctrl+C, `Nothing is answering on port 8000 - is the server running?`. It expects `ConnectionRefusedError`.

**Spot the problem** (`l08_mistake_port_text.py`): `Checking 8000`, then `False`.

1. The list holds the *number* 8000; `choice` is the *string* `"8000"`, and a string is never equal to a number.
2. Fix line 2: `choice = 8000`, or `print(int(choice) in ports)`. It really happens with `input()`, which always gives a string.

## Modify

```text
192.168.1.24 8000 written
example.ca 443 default
localhost 80 default
example.ca 8443 written
files.example.com 80 default
```

2. It assumes 80, which is wrong: FTP uses port 21. A better program would check `p.scheme == "http"` for 80, and say *unknown* for anything else.
3. Set a variable `how = "written"` before the `if`, and `how = "default"` inside it.

## Make

`port_check.py`:

```python
import socket


def is_open(port):
    """
    Return True if a program on this computer answers on port.
    """
    try:
        socket.create_connection(("localhost", port), timeout=1).close()
        return True
    except ConnectionRefusedError:
        return False
    except OSError:
        return False


open_ports = []
for port in [80, 443, 8000, 8001]:
    if is_open(port):
        open_ports.append(port)
print("Open:", open_ports)
```

With one server: usually `Open: [8000]`; with both: `Open: [8000, 8001]`. Some computers have other software on 80 or 443; that's fine, and worth a conversation.

## Exit Ticket

```text
10.0.0.7 5000 /hello
```
