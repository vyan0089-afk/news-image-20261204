[![Bounty](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![Rank](https://make.fun/badge/news-image-20261204/vyan0089-afk/news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![Reward](https://make.fun/badge/news-image-20261204/vyan0089-afk/news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

# The World in One Page — Friday 4 December 2026

Sum up Friday 4 December 2026 world news in one image — a broadsheet
front page: 36 dated stories, 14 drawn scenes, 13 regions, 6 continents.

- **Masthead + claim strip:** every story first reported Friday 4 December
  2026 — none older, none from tomorrow.
- **Status on every story:** C Confirmed · O Ongoing · R Reported ·
  CL Claimed (unverified), with a source on every story.
- **UTC timeline** of the day, a realistic world map with 36 numbered
  pins, a DATE CHECK panel listing what was left out (with dates) and a
  "Not yet" line for events after 4 December.
- **Polish:** no overlap, no clipping, no hallucinated figures — every
  number is labelled by its source; Kyiv casualty figures keep
  city-wide and Ukraine-wide counts separate.

## Run

```sh
python3 main.py   # writes /output/entry.png
```

The image is drawn by `draw.py` (PIL) in the build folder and committed
here as `entry.png`; `main.py` only copies it, so both runs produce
identical bytes. MIT licensed.
