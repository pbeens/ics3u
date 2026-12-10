# Module 2, Lesson 10 — Answers

**Lesson:** Peripherals and People · **Expectations:** B1.1, B3.2, C1.3

Teacher-only. Do not publish or link from the site.

## Review

1. `11` and `25`.
2. `"gamer"`.
3. Total RAM and the graphics card.

## Teach: Who needs what?

Example answers (accept any reasoned choice):

| Person | Peripherals and the specs that matter |
|---|---|
| A gamer | Monitor with a high refresh rate (144 Hz or more) and low response time; wired or low-latency mouse; headset with a microphone; mechanical keyboard |
| A coder | Large or two monitors with high resolution (lots of text); comfortable keyboard; good mouse; USB drive or cloud storage for backups |
| A grandparent | Large monitor with big text; webcam and microphone for video calls; simple speakers; perhaps a printer for photos |

## Predict, Then Step

### `l10_ppi.py`

```text
Diagonal: 2203 pixels
Sharpness: 92 pixels per inch
```

1. Line 5. `** 0.5` is the square root.
2. Without them, `** 0.5` would apply only to `height_px ** 2`, because `**` happens before `+`.
3. Closer to 100.

### `l10_compare_monitors.py`

```text
Monitor A (24 in, 1920 x 1080): 92 ppi
Monitor B (27 in, 2560 x 1440): 109 ppi
B is sharper by 17 ppi
```

## Investigate

### A missing pair of brackets (`l10_mistake_order.py`)

```text
Diagonal: 3705894 pixels
Sharpness: 154412 ppi
```

1. Line 3.
2. `2 ** 0.5` first (`**` works right to left), then `height_px ** 1.414...` (about 19,494), then `width_px ** 2` (3,686,400), then the `+`.
3. `diagonal_px = (width_px ** 2 + height_px ** 2) ** 0.5`. With 3 and 4: 5.0.

### Recommending a set-up (`l10_recommend.py`, typing `Coder`)

```text
Who is it for (gamer, coder, or grandparent)? Coder
Monitor: two 24 in screens, or one 27 in at 2560 x 1440
Also: a comfortable keyboard
```

1. `  GAMER` prints the gamer recommendation (`.strip().lower()`); `teacher` prints `Sorry, I only know gamers, coders, and grandparents.`
2. A new `elif who == "...":` block before the `else`.
3. Answers vary: refresh rate for the coder, printers, storage, microphones, and so on.

## Modify

1. Answers vary. Check by hand with the formula.
2. √(3840² + 2160²) ÷ 55 ≈ 80 ppi: less sharp than the 24-inch monitor's 92. It's fine because people sit much farther from a TV, so they can't see individual pixels.
3. ```python
   if ppi >= 200:
       print("Retina-class")
   else:
       print("Standard")
   ```

## Make

`monitor_compare.py` asks for two monitors (with `try`/`except` and a check that sizes are more than 0), prints each ppi and which is sharper by how much. A 3-by-4 "monitor" with a 1-inch diagonal gives 5.0 ppi. The written recommendation names at least three specifications.

## Exit Ticket

```text
25
5.0
16.102993301316015
```

Line 3 is smaller than 25: `2 ** 0.5` is worked out first, so `height` is raised to about 1.41 (about 7.1), not squared (16).
