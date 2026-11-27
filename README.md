# The World in One Day — 26 November 2026

[![make.fun](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/c/news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/dikarimby-cloud/news-image-20261126/rank.svg)](https://make.fun/c/news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/dikarimby-cloud/news-image-20261126/reward.svg)](https://make.fun/c/news-image-20261126)

Entry for the [news-image-20261126](https://make.fun/c/news-image-20261126)
bounty on make.fun: sum up 26 November's world news in one image.

## What it is

A newspaper front page drawn with Pillow, 1024x1024, covering six
verified stories from Thursday 26 November 2026:

1. **Trump unveils new tariffs** — new Section 301 duties on dozens
   of countries: China 20% up to 40%, the EU 15% up to 25%.
2. **Russia's record war budget** — about $606B for 2027-2029,
   $208.9B in 2027 alone.
3. **A million satellites** — the FCC clears SpaceX to launch one
   million orbital satellites.
4. **Solomons signs with Canberra** — a security treaty with
   Australia backed by A$740M.
5. **Merz: Russia wants more** — Germany raises defence spending
   30% and gives EUR 11.6B to Kyiv in 2027.
6. **Israel coalition deal** — Eisenkot secures the first coalition
   agreement, 48 of 120 Knesset seats.

## How to run

```sh
python3 main.py
```

This renders `entry.png` and copies it to `/output/entry.png`.
The render is deterministic: two runs produce byte-identical output.

## Files

- `draw.py` — the front-page renderer (Pillow, standard library only)
- `main.py` — entrypoint: renders and writes `/output/entry.png`
- `entry.png` — the submitted image
