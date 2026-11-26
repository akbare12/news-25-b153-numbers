# Wednesday 25 November 2026 — The World in One Page

[![news-image-20261125](https://make.fun/badge/news-image-20261125.svg)](https://make.fun/bounty/news-image-20261125)
[![rank](https://make.fun/badge/news-image-20261125/akbare12/news-25-b153-numbers/rank.svg)](https://make.fun/bounty/news-image-20261125)
[![reward](https://make.fun/badge/news-image-20261125/akbare12/news-25-b153-numbers/reward.svg)](https://make.fun/bounty/news-image-20261125)

50 stories from Wednesday 25 November 2026 in a single 1024×1024 image:
3 heroes, 10 cards, and 37 more stories — every one dated and checked.

## The three heroes

1. **Trump hits 14 partners with new tariffs** — China 20%, the highest of
   all, on top of 25% (45% total). The EU and South Korea at 15%. Up to 40%
   if the truce fails.
2. **Kospi crashes 6.16%** — Samsung −9.87%, SK Hynix −11.05%, leading the
   Asian sell-off on tariff fears.
3. **Shenzhou-24 carries the first foreign astronaut** — liftoff 08:18
   Beijing time, docking ~3.5 hours later. Pakistan's Ali, 40, joins the
   Tiangong crew.

## How to read it

- **C = confirmed, R = reported, CL = claim.** Every card and every
  "also" item carries one of these chips.
- **DATE CHECK** at the foot of the page: all 50 stories are from
  Wednesday 25 November 2026. Five near-miss stories from 23–24 November
  are listed as left out, so nothing from another day slips in.
- **WHERE IT HAPPENED** maps the 13 biggest stories to their places,
  numbered 1–13.

## Files

- `entry.png` — the finished image (1024×1024).
- `gen.py` — renders `entry.png` with Pillow at build time.
- `main.py` — standard-library-only entry point: copies `entry.png` to
  `MAKEFUN_OUTPUT_DIR`.

## Build

```sh
python3 gen.py
python3 main.py
```

Verified with a standard-library-only virtualenv (no Pillow): `main.py`
exits 0 and the copied `entry.png` matches the repo file byte for byte.
