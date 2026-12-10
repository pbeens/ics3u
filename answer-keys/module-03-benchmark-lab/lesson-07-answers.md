# Module 3, Lesson 7 — Answers

**Lesson:** Is Shuffle Really Random? · **Expectations:** A2.3, A3.1

Teacher-only. Do not publish or link from the site.

## Review

1. 1, 2, or 3. Not 0; yes, 3 (both ends are included).
2. It makes the "random" numbers come out the same every run. Testers use it so a result can be repeated and checked.
3. `"####"`.

## Teach

### Shuffle (`l07_shuffle.py`)

```text
['Dee', 'Ben', 'Ana', 'Cy']
['Ben', 'Ana', 'Cy', 'Dee']
['Ana', 'Ben', 'Dee', 'Cy']
```

Each shuffle mixes the list it's given, so each line starts from the previous order.

### Counts (`l07_counts_list.py`)

```text
[1, 1, 3]
Most picked: 2
```

## Predict, Then Step (`l07_first_song_small.py`)

1. `2`.
2. About 5 (20 ÷ 4).
3. ```text
   Ana   3 ###
   Ben   6 ######
   Cy    4 ####
   Dee   7 #######
   ```

   Not even: 20 shuffles is too few to show a fair pattern.

## Investigate

### A thousand shuffles

1. About 250 each. Results usually fall between about 220 and 280. Sample: Ana 270, Ben 252, Cy 236, Dee 242.
2. So the bars fit on the screen: about 25 characters instead of 250.
3. With 100,000 shuffles, every song is within about half a percent of 25%. The more trials, the closer to fair, as a percentage. (The raw differences in counts can grow, but they shrink compared with the total.)

### Two dice

1. 7: there are six ways to make it (1+6, 2+5, 3+4, 4+3, 5+2, 6+1), and only one way to make 2 or 12.
2. A list of 13 zeros, with indexes 0 to 12, so `counts[12]` exists. Indexes 0 and 1 are never used.
3. When every outcome has the same number of ways to happen, such as one die.

### Spot the problem (`l07_mistake_index.py`)

```text
Counting song 4
IndexError: list index out of range
```

1. Line 4. A list of four items has indexes 0 to 3; there's no index 4.
2. `counts[song - 1] += 1`. Output then: `[0, 0, 0, 1]`.

## Modify

1. Add `"Eve"` to `names`, a fifth `0` to `counts`, and change `range(4)` to `range(5)`. (Strong students use `range(len(names))`.)
2. `print(f"{names[i]:<4}{counts[i] / 1000 * 100:>6.1f}%")`, or added to the existing line.
3. `print("Most often first:", names[counts.index(max(counts))])`.

## Make

`shuffle_test.py`: five or more real titles, 10,000+ shuffles, each song's count, percentage, and bar lined up, and a verdict. Expected finding: with 20 shuffles the counts are very uneven; with 10,000 every song is close to the fair share. Strong answers connect this to the complaint: people notice repeats and remember them, but a fair shuffle produces streaks too.

## Exit Ticket (`l07_exit_ticket.py`)

```text
0 #
1 #
2 ###
```
