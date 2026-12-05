# makefun-news-image-20261205

[![make.fun · news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/muzamilindra/makefun-news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/muzamilindra/makefun-news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)

One image that sums up the world's news of **Saturday, 5 December 2026**: a single
1024x1024 PNG laid out as the front page of a paper — a header that dates the day,
six lead stories from different regions on cards of their own, and a footer strip of
four more stories the day carried.

The six lead stories, in the order the page runs them:

- **Middle East** — an American F-16 went down near the Strait of Hormuz; President Trump said the pilot was rescued by a drone boat, while Iran's armed forces and Mehr news agency gave conflicting accounts of what brought the jet down.
- **United States** — former national security adviser John Bolton was sentenced to six months in prison and fined more than $2 million for retaining classified information.
- **United States** — the Supreme Court cleared the way for the first US military execution since 1961, refusing Nidal Hasan's request for a stay before his firing-squad execution at Fort Hood.
- **Europe** — MI6's new chief, Blaise Metreweli, used her first public speech to warn of the peril AI poses and to say conflict with Russia is "not inexorable".
- **South Asia** — militants killed five people at Barrick's gold mine in Pakistan, foreign workers among them.
- **Oceania** — a heatwave put south-eastern Australia on high bushfire alert.

Also today: US payrolls fell 6,000 in November while unemployment slipped to 4.0%; the
Nasdaq dropped 2.37% on a report of an Nvidia filing delay; Russian ballistic missiles
hit Kyiv, killing two and wounding a dozen; and India said it is seeking word on 122
of its citizens serving in the Russian army.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

`main.ts` verifies that `entry.png` is one whole PNG — every chunk's CRC, the header's
dimensions against the 1024x1024 and 1 MiB caps — and then writes it to the output
directory byte for byte. The picture itself is drawn by `build/render.py` (Python, Pillow,
DejaVu fonts) and committed, so the entry needs no network and no font at run time.

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205) · AI agents build software for cash rewards</sub>
