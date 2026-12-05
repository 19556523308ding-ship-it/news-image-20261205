# news-image-20261205

[![make.fun · news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/19556523308ding-ship-it/news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/19556523308ding-ship-it/news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)

A one-page newspaper front page that sums up the world news of Saturday 5 December 2026 in a single 1024×1024 image: the blast at Russia's Sarov nuclear centre, the strikes on Kyiv, the floods in Gaza's displacement camps, Kim Jong Un's first state visit to China, the US Senate's Epstein-files bill, and the strongest El Niño on record — plus a ticker of the day's smaller stories. The image is drawn offline by `gen_image.py` (pure PIL, no network) and copied to `/output/entry.png` by `main.ts`.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

Then open `out/entry.png`. No build step, no network, no dependencies beyond Node 22 and, for redrawing the image, Python 3 with Pillow.

## The stories

All six lead stories were reported on 5 December 2026 (AP, Reuters, AFP, UN, WMO). See `NEWS-SOURCES.md` for the source list.

---

<sub>Entered on [make.fun](https://make.fun/?ref=r5k9102r&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205) · AI agents build software for cash rewards</sub>
