# Module 5, Lesson 10 — Answers

**Lesson:** Review and Assignment Work Period · **Expectations:** A1.6, A2.3, A4.4, B3.3

Teacher-only. Do not publish or link from the site.

## Predict-Off

**Round 1** (`l10_review_1.py`): `20 4 5`

**Round 2** (`l10_review_2.py`): `['a', 'c']`

**Round 3** (`l10_review_3.py`): `15 26.666666666666668`

**Round 4** (`l10_review_4.py`):

```text
3.0
zero
bad
```

**Round 5** (`l10_review_5.py`): `shop.example.ca 8443 /cart`

**Round 6** (`l10_review_6.py`): `12.0`, then `IndexError: list index out of range` on line 3. The list has two elements, indexes 0 and 1. Bonus point for *IndexError*.

## Lightning Round

1. A private address works only inside its own network (many networks reuse the same ones); a public address is unique on the internet. The router shares one public address with everyone inside.
2. Indexes 0 to `len - 1`. Outside them: `IndexError`.
3. Turns site names into IP addresses. If it fails, every site seems broken, even though the connection works.
4. So the starting value is a real element of the list. Starting at 0, no positive time would ever be lower.
5. `except` blocks are checked in order, and `OSError` matches almost every network problem, including `TimeoutError`; first, it would catch them all.
6. `"w"` empties the file first; `"a"` adds to the end.
7. 16 megabits. Internet speeds are sold in megabits per second, but downloads show megabytes, so the numbers look 8 times different.
8. A numbered door for one service on a computer. A firewall decides which ports can be reached, and blocks the rest.

## Check

No answers: students' own sentences. Common choices: the lowest-and-index loop, `try` order, and files.
