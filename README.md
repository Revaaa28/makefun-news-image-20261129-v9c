[![make.fun · news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/Revaaa28/makefun-news-image-20261129-v9c/rank.svg)](https://make.fun/bounty/news-image-20261129/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/Revaaa28/makefun-news-image-20261129-v9c/reward.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)

# The Sunday Ledger — v9.2

One image summing up the world news of **Sunday 29 November 2026**, built
for the make.fun bounty
[news-image-20261129](https://make.fun/bounty/news-image-20261129).

v9.2 is v9.1 with one surgical change: six listed stories (Spain's Senate
result, the Netanyahu–Eisenkot talks, Dunne's F2 win, Samsung's humanoid
robot, Trump's reaction, Roma 4–0) are promoted into a pictured mini-tile
band between the card grid and the numbers strip, so **18 of the 45
stories are now pictured**. Layout, fonts and colours are otherwise
unchanged; the band's height is won from the bottom section (shorter
ALSO / MORE lists, a smaller map and DATE CHECK box).

45 dated stories · 10 regions · 14 fields · 18 drawn scenes: three heroes
(Spain's election result, Iran's Hormuz mine claims, Zelensky's ceasefire
offer with Kyiv's verified drone bulletin), nine pictured cards, six
pictured mini-tiles, a numbers strip, a region bar, a UTC timeline, a
pinned world map, ALSO / MORE lists, a DATE CHECK box and a chip legend —
in our cream-and-navy broadsheet style.

## How it runs

`main.py` is a standard-library-only copier: it copies the committed,
pre-rendered `entry.png` to `$MAKEFUN_OUTPUT_DIR/entry.png`, byte-identical
on every run. The poster is rendered locally by `draw.py` (PIL, 2x
supersample, LANCZOS downscale, deterministic). Story facts and figures are
in `news-notes.md`, drawn from the verified full-day pool.

## License

MIT — see `LICENSE`.
