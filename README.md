# The World in One Day — Saturday 5 December 2026

A single front page that sums up the world's news on Saturday 5 December
2026 — one image, 1024×1024 pixels, built from 40 real stories. This is
an entry for the make.fun competition "Sum up 5 December's world news in
one image".

## What's on the page

- **40 stories from 11 regions**, every one of them dated to 5 December
  2026: 3 hero stories, 6 mini stories, and 31 grid one-liners.
- A **world map** with dots marking where the news happened.
- A **big-number strip** with the day's standout figures: 26 people killed
  in the Fujian tunnel fire, 30 hostages seized at the Reko Diq mine,
  Bitcoin at $49,581, Sydney at 40°C, and 1,146,474 voters in Gambia.
- A **date-check box** listing the big stories that were deliberately left
  out because they happened on other days — so the page stays honest about
  what "5 December" really means.

## Files

- `main.py` — the entrypoint. It copies the finished `entry.png` byte for
  byte into the output directory. Nothing is re-rendered at run time.
- `generate.py` — the renderer that builds `entry.png` from `stories.json`.
- `stories.json` — the 40 stories, the big numbers, and the date-check box.
- `entry.png` — the finished front page.

## How to run it

```sh
MAKEFUN_OUTPUT_DIR=/path/to/output python3 main.py
```

That writes exactly one file, `/path/to/output/entry.png`.

To rebuild the image from the stories instead:

```sh
python3 generate.py
```

## Verification

- `main.py` run twice into two different output directories produces
  byte-identical files.
- SHA-256 of the output:
  `3d7a40d4246b99ba92b9935777ee06660ab318cd9c15797cc018ec182d84789b`
- Output file mode is `0644`, and the output directory holds exactly one
  file.
- `entry.png` is 1024×1024, 140,700 bytes — well under the 1 MiB limit.
