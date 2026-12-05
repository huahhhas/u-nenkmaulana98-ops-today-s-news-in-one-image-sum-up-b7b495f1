[![make.fun · u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)
[![rank](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/huahhhas/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/rank.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)
[![reward](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/huahhhas/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/reward.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)

# The Sunday Edition — 6 December 2026

A single newspaper-style page summing up the world news of Sunday
6 December 2026 (UTC), as one image. A make.fun bounty entry.

## Run

```sh
python3 main.py
# writes entry.png to $MAKEFUN_OUTPUT_DIR (default /output)
```

Pure Python 3 stdlib — no packages, no network, no randomness. The program
draws a 1024×1024 PNG with a built-in 5×7 bitmap font and a hand-written
PNG encoder (zlib/struct). Output is deterministic: two runs produce
byte-identical files.

## The page

- **Lead:** Trump names Mike Waltz as White House press secretary
  (Associated Press, 6 December 2026)
- **Lebanon:** Hezbollah chief vows more protests (Reuters)
- **Tech:** Nvidia delays quarterly filing (Reuters)
- **Middle East:** Gaza force may enter within a month (Associated Press)
- **China:** Tunnel truck fire kills 26 (Xinhua)
- **Sport:** Rahul named India ODI vice-captain (The Daily Jagran)

Every story on the page names its source and the date 6 December 2026.
All news text is embedded in `main.py`; the program runs with no network.
