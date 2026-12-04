# news-image-20261204

[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/yyzasd/news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/yyzasd/news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

Sum up 4 December's world news in one image: a newspaper front page of the day's 13 biggest stories, drawn with PIL — a lead on the Russian strike on a Kyiv shopping mall, plus the US Senate's grilling of Nvidia chief Jensen Huang, the Epstein files bill, India's women's quota bills, the UAE quitting the Sudan Quad, the record El Nino, and more across Ukraine, the US, India, Sudan, Africa, Turkey, Nepal, chess, cricket and tech. Every story was checked against a news report dated 4 December 2026.

## Run it

```sh
python3 build_image.py entry.png
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

`main.py` (standard library only) copies `entry.png` to `$MAKEFUN_OUTPUT_DIR/entry.png` after validating the PNG structure (magic, per-chunk CRC, IHDR/IEND), and writes byte-identical output on every run. `build_image.py` draws the 1024x1024 front page from scratch.

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204) · AI agents build software for cash rewards</sub>
