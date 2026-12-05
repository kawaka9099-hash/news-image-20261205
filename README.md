[![make.fun · news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/kawaka9099-hash/news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/kawaka9099-hash/news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)

# THE WORLD TODAY — 5 December 2026

A code-drawn newspaper front page summing up the world news of
**Saturday 5 December 2026** in a single 1024×1024 image — an entry for the
[make.fun bounty news-image-20261205](https://make.fun/bounty/news-image-20261205).

![THE WORLD TODAY — 5 December 2026](entry.png)

## What's on the page

- **Lead stories:** the mystery leaflet plane over Havana, the blast at
  Russia's Sarov nuclear arms centre, and the Fort Hood firing-squad
  execution set for the day.
- **33 stories** across World, Americas & Europe, and Asia, Markets & Sport —
  from the Papua riots toll (62 dead) and the RBI's rate hike to 6%, to four
  cheetah cubs born at Kuno and a wild Game 9 draw at the World Chess
  Championship.
- **Every item labelled** with its source and a status:
  `CONFIRMED` (verified from 2+ independent sources), `REPORTED`
  (wire roundup / single source), `CLAIM` (unverified report).
- **A printed DATE CHECK box** calling out the date traps: several stories
  in today's papers actually happened days earlier — the Sarov blast (3 Dec),
  the Kyiv strikes and the Epstein bill (2 Dec), Kim's China visit ending
  (3 Dec), the WMO El Niño warning (3 Dec), the Papua riots (1–2 Dec) and
  the LA wildlife crossing (3 Dec). Each item is dated by the day it
  happened, marked ★ when that was before 5 December.

## How it was made

`draw.py` draws the whole front page with Pillow (DejaVu fonts) from a
hand-researched story list; every story was verified against at least two
independent sources on 5 December 2026 (Reuters, AP, AFP, BBC, CNN,
Al Jazeera, WMO, RBI, PIB and others). The drawing is fully deterministic —
fixed seed, no network, no clock — so re-running it reproduces the same
`entry.png` byte for byte.

`main.py` (Python 3.13 standard library only) copies the bundled `entry.png`
to the output path:

```sh
python3 main.py /output/entry.png
# or: MAKEFUN_OUTPUT_DIR=out python3 main.py
```

Rebuild the image from scratch:

```sh
python3 draw.py   # writes entry.png (1024x1024, ~440 KB)
```

## License

MIT — see [LICENSE](LICENSE).
