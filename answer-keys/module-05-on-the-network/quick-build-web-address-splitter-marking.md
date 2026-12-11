# Quick Build: Web Address Splitter — Marking Notes

**Module 5, after Lesson 7** · **Expectations:** A3.1, A3.2

Teacher-only. Do not publish or link from the site.

## Quick checklist

| Requirement | Look for |
|---|---|
| Header | Name, date, purpose |
| `split_url(url)` | Uses `.find()` and slices, not `urlparse`; **returns** three values; doesn't print |
| No path | `find()` result of `-1` checked; path `/`, full site name |
| Secure check | `scheme == "https"` |
| Comparison | Site compared with `urlparse(url).hostname` |
| Tests | Five or more in a list and a loop: one with no path, one `http`, one long path; expected values written first |

## Check values

| Address | Scheme | Site | Path |
|---|---|---|---|
| `https://www.example.ca/news/today.html` | `https` | `www.example.ca` | `/news/today.html` |
| `http://example.com` | `http` | `example.com` | `/` |
| `https://example.ca` | `https` | `example.ca` | `/` |
| `http://games.example.com/top/list.html` | `http` | `games.example.com` | `/top/list.html` |

For `https://example.ca`, `url.find("/", 8)` is `-1`.

## Sample solution

`solutions/web_address_splitter.py` (run with Python 3.11; its output matches the example on the Quick Build page, plus three more tests, all `Matches urlparse: True`).

Stretch, port: after finding `site`, `colon = site.find(":")`; if it isn't `-1`, the port is `int(site[colon + 1:])` and the site is `site[:colon]`.

## Common problems

- `url[start:end]` with `end == -1`: the site loses its last letter (Lesson 7's Program B).
- The function prints instead of returning, so the main loop can't compare.
- `urlparse` used inside `split_url()`.
- A test with capitals (`HTTPS://Example.CA`) gives `Matches urlparse: False`, because `hostname` is always lowercase. A good catch for Level 4, fixed with `.lower()`.
