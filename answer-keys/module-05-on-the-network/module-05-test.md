# Module 5 Test: On the Network

**Time:** 75 minutes · **Total:** 60 marks · **Expectations:** A1.2, A1.5, A1.6, A2.3, A3.1, A3.2, A4.5, B1.1, B2.4, B3.3

Teacher-only until the test is given. Answers: `module-05-test-answers.md`. To make an editable copy, paste into a Google Doc and add your school's header.

---

**Name:** ______________________ **Date:** ____________

Answer without running any code. When a question asks for output, write it **exactly**: spaces, capitals, brackets, quotation marks, and line breaks count.

## Part 1: Reading and Tracing (30 marks)

**1.** Write the exact output. (Private IPv4 addresses start with `10.`, `172.16` to `172.31`, or `192.168.`) **(3)**

```python
import ipaddress
a = ipaddress.ip_address("172.20.4.9")
b = ipaddress.ip_address("172.40.4.9")
print(a.is_private, b.is_private)
print(a.version, ipaddress.ip_address("fe80::1").version)
print(ipaddress.ip_address("127.0.0.1").is_loopback)
```

**2.** Write the exact output. **(4)**

```python
parts = "10.0.42.7".split(".")
print(parts)
print(len(parts), parts[-2])
print(parts[1] + parts[3])
print(int(parts[2]) + int(parts[3]))
```

**3.** Write the exact output. **(4)**

```python
times = [20.0, 35.5]
times.append(12.0)
times[0] = 25.0
print(times)
print(len(times), times[1] * 2)
codes = []
for word in ["dns", "http", "ip"]:
    codes.append(len(word))
print(codes, sum(codes))
```

**4.** **(5)**

```python
1   sites = ["a.ca", "b.com", "c.org", "d.net"]
2   times = [30.5, 12.0, 41.0, 12.0]
3   best = 0
4   slow = 0
5   for i in range(len(times)):
6       if times[i] < times[best]:
7           best = i
8       if times[i] > 30:
9           slow += 1
10  print(sites[best], times[best], slow)
```

a) Trace the loop in a table with columns `i`, `times[i]`, `best`, and `slow`. **(3)**

b) Write the exact output. **(1)**

c) Two sites have the time `12.0`. Explain why the program prints the one it does. **(1)**

**5.** Write the exact output. **(4)**

```python
for text in ["8", "zero", "0", "-2"]:
    try:
        n = int(text)
        print(16 / n)
    except ValueError:
        print("not a number:", text)
    except ZeroDivisionError:
        print("can't divide by zero")
```

**6.** **(3)**

```python
1   with open("log.txt", "w") as f:
2       f.write("Mon,30\n")
3   with open("log.txt", "a") as f:
4       f.write("Tue,45\n")
5   total = 0
6   for line in open("log.txt"):
7       parts = line.strip().split(",")
8       total += int(parts[1])
9   print(total)
10  print(open("log.txt").read().count("\n"))
```

a) Write the exact output. **(2)**

b) If line 3 used `"w"` instead of `"a"`, what would line 9 print? Why? **(1)**

**7.** Write the exact output. **(3)**

```python
from urllib.parse import urlparse

p = urlparse("https://shop.example.ca:8443/cart/items.html?id=7")
print(p.scheme, p.hostname, p.port)
print(p.path.split("/"))
print(p.query, p.path.split("/")[-1])
```

**8.** Write the exact output. **(2)**

```python
size = 3_000_000
seconds = 0.5
print(size * 8 / 1_000_000 / seconds, "Mbps")
print(size / 1_000_000 / seconds, "MB/s")
```

**9.** Write what this program prints before it stops, then the type of error and the line it happens on. Explain the error and fix it. **(2)**

```python
1   hops = [2.0, 7.5, 9.0]
2   for i in range(len(hops)):
3       print(hops[i + 1] - hops[i])
```

## Part 2: Concepts (16 marks)

**10.** **(3)**

a) What is the difference between a private and a public IP address?

b) Your home has a laptop, two phones, and a game console. How can they all use the internet with only one public address?

c) Why was IPv6 needed?

**11.** **(3)** Explain what DNS does. Then explain why, when the DNS server stops working, *every* website seems broken even though the connection still works. What exception does Python raise when a lookup fails?

**12.** **(2)** What is a port? Why does a firewall block incoming connections to most ports by default?

**13.** **(3)** A 2 MB photo is sent across the internet. Explain why it is split into packets, why the packets can arrive in a different order, and what happens when one is lost.

**14.** **(3)** Draw a **data flow diagram** for the assignment program `network_check.py`. Include the user, the program, the websites, and the file `network_log.csv`, and label every arrow with the data that moves.

**15.** **(2)** A function `parse_ms(text)` returns a response time as a number, or `-1` if `text` isn't a sensible time (not a number, or negative). Write **two rows** of a test plan: one boundary test and one bad-input test. Use the columns *scenario*, *input*, *expected*, *actual*, *pass or fail*.

## Part 3: Writing Code (14 marks)

**16.** Write a function `count_over(times, limit)` that returns how many times in the list are greater than `limit`. For example, `count_over([31.5, 18.0, 44.25], 30)` returns `2`. **(4)**

**17.** Write a function `slowest_site(sites, times)` that returns the site with the highest time. `sites` and `times` are parallel lists. Use your own loop, not `max()`. For example, `slowest_site(["a.ca", "b.com", "c.org"], [22.0, 48.5, 30.0])` returns `"b.com"`. **(4)**

**18.** Write a complete program that: **(6)**

- asks the user for download speeds in Mbps, one at a time, until they press Enter on a blank line;
- adds each speed to a list as a number, printing a message (not crashing) if the user types something that isn't a number;
- adds every speed to the file `speeds.txt`, one per line, **without erasing** what's already there;
- prints the number of speeds, the average, and the highest (found with your own loop), or *No tests yet.* if there are none.
