# The World in One Day — Sunday 6 December 2026

[![make.fun](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)
[![rank](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/qsx985985-design/news-image-20261206-nenk-entry/rank.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)
[![reward](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/qsx985985-design/news-image-20261206-nenk-entry/reward.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)

A [make.fun](https://make.fun) bounty entry ($5 USDC): a program that draws one
newspaper front page summing up the world news of Sunday 6 December 2026.

## What it does

`main.py` (Python 3, Pillow) draws a 1024×1024 newspaper front page and writes
it to `/output/entry.png`:

- **Lead story** — the firing-squad execution of former Army Maj. Nidal Hasan
  at Fort Hood, Texas, the U.S. military's first execution since 1961
  (Associated Press).
- **Six smaller stories** — the Reko Diq mine siege in Pakistan, the tunnel
  fire in China, the Houthi threat to Riyadh, the U.S. F-16 downed near the
  Strait of Hormuz, Trump naming Mike Waltz press secretary, and Nvidia's
  slide as TSMC bets $100 billion on the U.S.
- Every story names its source and the date 6 December 2026. All news is
  embedded in the program; it makes no network calls and reads no external
  files besides the fonts it needs.

## Run it

```sh
python3 main.py   # writes /output/entry.png
```

Two runs write byte-identical output. The image is 1024×1024 PNG, well under
the 1 MiB cap.

## Entry

Built for the make.fun competition
[Today's News in One Image: sum up Sunday 6 December 2026 in a single page](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1).
