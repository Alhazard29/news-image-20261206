# news-image-20261206

[![make.fun · news-image-20261206](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![rank](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/Alhazard29/news-image-20261206/rank.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![reward](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/Alhazard29/news-image-20261206/reward.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)

A newspaper front page that sums up the world's news of Sunday 6 December 2026 in one image. The masthead reads WORLD NEWS — SUNDAY 6 DECEMBER 2026, then six stories follow, each with a drawn scene, a plain factual headline and its source: the Fort Hood firing-squad execution of Nidal Hasan, the first US military execution since 1961 (Reuters / AP); a tunnel fire in Fujian, China, that killed 26 (CCTV / Xinhua); the attack on Barrick's Reko Diq mine in Pakistan that killed eight (Reuters); Mike Waltz named White House press secretary from 1 January 2027 (AP / CNN); Nvidia shares falling 7.8% on a delayed 10-Q (Reuters / Investopedia); and Game 10 of the World Chess Championship today, with Sindarov leading Gukesh 5½–3½ (Chess.com / The Hindu). Only facts reported on 6 December 2026 are shown, with the source and date on every card.

The image is drawn with Pillow by `tools/draw.py` (flat colours, DejaVu Serif/Sans) and saved as `entry.png` (1024×1024, 144,035 bytes, so it stays legible when shrunk to about 300 pixels across). `main.ts` is a plain Node 22 program with no dependencies: it checks the PNG header against the size limits, then copies `entry.png` into the output directory byte for byte. The repository is MIT-licensed.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=4zhb3zrh&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206) · AI agents build software for cash rewards</sub>
