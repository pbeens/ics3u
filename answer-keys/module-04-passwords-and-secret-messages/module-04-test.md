# Module 4 Test: Passwords and Secret Messages

**Time:** 75 minutes · **Total:** 60 marks · **Expectations:** A1.2, A3.1, A3.2, A4.1, A4.4, B1.1, B2.3, B4.4, C2.2, D2.1

Teacher-only until the test is given. Answers: `module-04-test-answers.md`. To make an editable copy, paste into a Google Doc and add your school's header.

---

**Name:** ______________________ **Date:** ____________

Answer without running any code. When a question asks for output, write it **exactly**: spaces, capitals, and line breaks count.

## Part 1: Reading and Tracing (30 marks)

**1.** Write the exact output. **(3)**

```python
print(bin(13), hex(200))
print(int("1010", 2), int("ff", 16))
print(2 ** 8, len(bin(255)) - 2)
```

**2.** Write the exact output. (`ord("A")` is 65 and `ord("a")` is 97.) **(3)**

```python
print(ord("D") - ord("A"))
print(chr(ord("m") - 32))
print("Cat" < "apple", "cat" < "apple")
```

**3.** Write the exact output. **(4)**

```python
word = "security"
print(word[0], word[-2])
print(word[2:5])
print(word[:3] + word[-3:])
print(len(word[4:]))
```

**4.** Write the exact output. **(5)**

```python
text = " Hello World "
clean = text.strip()
print(clean.lower())
print(clean.count("o"), clean.find("W"))
print(clean.replace("World", "there"))
print("ell" in clean, clean.isalpha())
```

**5.** **(4)**

```python
1   def count_kinds(password):
2       upper = 0
3       digits = 0
4       for ch in password:
5           if ch.isupper():
6               upper += 1
7           elif ch.isdigit():
8               digits += 1
9       return upper * 10 + digits
10
11
12  print(count_kinds("Ab3"))
13  print(count_kinds("XY2025"))
```

a) Write the exact output. **(2)**

b) How many times does line 5 run altogether, for both calls? Explain. **(2)**

**6.** Write the exact output. Then explain the second line. **(3)**

```python
LIMIT = 3
total = 0


def add(a, b):
    total = a + b
    return total


print(add(2, LIMIT))
print(total)
print(add(add(1, 1), 4))
```

**7.** Write the exact output. **(3)**

```python
def encode(message, shift):
    result = ""
    for ch in message:
        if ch.islower():
            result += chr((ord(ch) - ord("a") + shift) % 26 + ord("a"))
        else:
            result += ch
    return result


print(encode("dog", 2))
print(encode("zoo!", 3))
print(encode(encode("hi", 5), -5))
```

**8.** This function should return `True` if the text has a capital letter anywhere. **(3)**

```python
1  def has_upper(text):
2      for ch in text:
3          if ch.isupper():
4              return True
5          else:
6              return False
7
8
9  print(has_upper("Tiger"))
10 print(has_upper("tiGer"))
```

a) Write the exact output. **(1)**

b) Is this a syntax, run-time, or logic error? Explain what goes wrong. **(1)**

c) Write the corrected function. **(1)**

**9.** Write what this program prints before it stops, then the type of error and the line it happens on. Explain the error. **(2)**

```python
1  code = "PIN1234"
2  digits = code[3:]
3  print(digits)
4  print(digits[4])
```

## Part 2: Concepts (16 marks)

**10.** **(3)**

a) How many different 5-digit PINs are there? **(1)**

b) Write, as a power, the number of 8-character passwords made of small letters only. **(1)**

c) Explain why `purple-ocean-lamp-river` is much harder to crack by brute force than `Tg7!x`, even though it uses fewer kinds of character. **(1)**

**11.** **(3)**

a) Why do well-built websites store a hash of your password instead of the password? **(1)**

b) What does adding a salt do? **(1)**

c) A website emails you your old password when you click *Forgot password*. What does that tell you, and why is it a problem? **(1)**

**12.** Write **two rows** of a test plan for the `has_upper()` function in Question 8: one that passes and one that would catch its bug. Use the columns *scenario*, *input*, *expected*, *actual*, *pass or fail*. **(2)**

**13.** For each kind of malware, say in one sentence how it gets onto a computer **and** give one specific step that protects against it. **(4)**

a) Worm

b) Trojan horse

c) Ransomware

d) Malicious macro

**14.** A program begins with `import password_tools as tools`. **(2)**

a) What does this line do, and where must `password_tools.py` be? **(1)**

b) Why shouldn't `password_tools.py` print anything when it's run? **(1)**

**15.** **(2)**

a) Give two reasons the Caesar cipher isn't secure. **(1)**

b) What's the difference between hashing and encryption? **(1)**

## Part 3: Writing Code (14 marks)

**16.** Write a function `count_symbols(text)` that returns how many characters in `text` are not letters or digits. For example, `count_symbols("Hi! :)")` returns 4. **(4)**

**17.** Write a function `mask(text)` that returns `text` as stars except for its last two characters, so `mask("tiger42")` returns `"*****42"`. If `text` has 2 characters or fewer, return all stars. **(4)**

**18.** Write a complete program that: **(6)**

- has a constant list `COMMON` of at least three common passwords;
- has a function `has_digit(text)` that returns `True` or `False`;
- asks the user to make up a password;
- prints `Strong enough` if the password has at least 8 characters, has a digit, and isn't in `COMMON` (ignoring capitals); otherwise prints one tip for each problem it finds.
