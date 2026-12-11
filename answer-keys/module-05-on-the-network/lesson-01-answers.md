# Module 5, Lesson 1 — Answers

**Lesson:** Who Am I on the Network? · **Expectations:** A1.2, A3.1, A4.1, A4.4

Teacher-only. Do not publish or link from the site.

## Review

1. 8 bits: 2⁸ = 256 values. 32 bits: 2³² = 4,294,967,296 values.
2. `3` (the first dot is at index 3).
3. The computer's network name (its host name).

## Teach

`l01_whoami.py` runs only on a real computer; every computer's output is different. `platform.node()` and `socket.gethostname()` normally give the same name. In the browser, `socket.gethostname()` gives `emscripten`, and `gethostbyname("example.com")` gives a made-up address (`172.29.1.0` in the current Pyodide).

**`l01_private.py`**

```text
192.168.1.24 private: True
10.0.0.5 private: True
142.250.65.78 private: False
```

## Predict, Then Step (`l01_versions.py`)

1. `192.168.1.24` is IPv4 (four decimal numbers and dots); `2001:db8::24` is IPv6 (hex groups and colons).
2. No. *Loopback* means an address that always loops back to this computer.
3. Output:

```text
4 6
True False
True
```

## Investigate

**Running out of addresses** (`l01_count_addresses.py`)

```text
IPv4: 4,294,967,296 addresses
IPv6: 340,282,366,920,938,463,463,374,607,431,768,211,456 addresses
People on Earth: about 8,000,000,000
```

1. 32 bits, each 0 or 1: 2 × 2 × … (32 times) = 2³².
2. There are about half as many IPv4 addresses as people, and each person has several devices. There aren't enough.
3. Private addresses let a whole home or school share one public address through the router. IPv6 has 128 bits: enough for every device many times over.

**Find your address in the settings**: the address shown by `ipconfig`, System Settings, or `hostname -I` should match `l01_whoami.py`. A computer with Wi-Fi and Ethernet both connected may show two; the program shows the one it would use to reach the internet.

**Spot the problem**

- Program A (`l01_mistake_compare.py`): `Comparing 9.0.0.1 and 10.0.0.5`, then `Is a bigger? True`. `10.0.0.5` is really bigger, but strings are compared one character at a time, and `"9"` comes after `"1"`. A logic error. Fix: compare `ipaddress.ip_address(a) > ipaddress.ip_address(b)` (gives `False`).
- Program B (`l01_mistake_bad_address.py`): `Checking...`, then `ValueError: '192.168.1.300' does not appear to be an IPv4 or IPv6 address` on line 4. Each part is one byte, 0 to 255, so 300 doesn't fit. A run-time error. It could check first with `try` and `except ValueError` (Module 2), and print a friendly message.

## Modify

```text
192.168.1.24 private: True IPv4
10.0.0.5 private: True IPv4
142.250.65.78 private: False IPv4
172.20.1.5 private: True IPv4
8.8.8.8 private: False IPv4
2001:db8::24 private: True IPv6
4
```

Without the IPv6 address the count is 3. A count needs `count = 0` before the loop, `count += 1` inside an `if address.is_private:`, and the `print` after the loop.

## Make

`network_facts.py`: a sample solution is the `my_name_and_address()` function in `solutions/network_check.py`, plus:

```python
import ipaddress

ip = ipaddress.ip_address(address)
print("IPv", ip.version, sep="")
if ip.is_private:
    print("Private: only computers on this network can reach it directly.")
else:
    print("Public: any computer on the internet can try to reach it.")
```

At school, the address almost always starts with `10.`, `172.16`–`172.31`, or `192.168.`, so it's private.

## Exit Ticket

```text
True
False
6
```

`::1` is the IPv6 loopback address.
