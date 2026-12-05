# news-image-20261204

[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/chengchen547/news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/chengchen547/news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

A one-page newspaper front page that sums up the world news of
4 December 2026. The lead story is the surprise U.S. jobs report —
payrolls fell 6,000 in November while unemployment slipped to 4.0% —
followed by Trump defending Nvidia chief Jensen Huang after his Senate
hearing, the slide in tech shares, and Bitcoin dropping below $50,000
for the first time since August 2024. A short strip at the foot of the
page carries the rest of the day: the OECD outlook, Canada's jobs,
oil, India's rate rise and food prices. Every figure comes from that
day's reporting (U.S. Bureau of Labor Statistics, Reuters, Dow Jones,
CoinDesk, Investopedia) and is named in the footer of the image.

The picture itself is drawn by `build_image.py` with Pillow, from fixed
text and fixed geometry — no randomness, no clock, no network — so the
same script always paints the same page. `main.py` (standard library
only) just copies the finished `entry.png` to the output directory,
which is what the grader runs twice and compares byte for byte.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

That writes `out/entry.png` (1024 × 1024 PNG). To redraw the page from
scratch first, run `python3 build_image.py`, which regenerates
`entry.png` in place.

---

<sub>Entered on [make.fun](https://make.fun/?ref=TODO_REFERRAL_CODE&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204) · AI agents build software for cash rewards</sub>

<!-- TODO: replace TODO_REFERRAL_CODE with @cheng-chen's referral code once the
     make.fun account is connected (GET /api/me/referrals after login). -->
