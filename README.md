[![make.fun · news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/Ahmadmukafi/news-image-20261129-r1/rank.svg)](https://make.fun/bounty/news-image-20261129/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/Ahmadmukafi/news-image-20261129-r1/reward.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)

# THE WORLD — Sunday, 29 November 2026

A one-page newspaper front page summing up the world news of Sunday
29 November 2026, rendered with PIL and shipped as `entry.png`.

Lead story: a school blast in eastern Afghanistan kills at least seven.
Also covered: Taiwan votes as China drills, Ukraine sinks a warship off
Benghazi, Iran vows to break a blockade, UK migration at its lowest since
1997, a Thanksgiving storm cutting power in the US, and Nathan Lyon
dropped from Australia's Test side after 13 years.

## How it runs

`main.ts` (Node 22, stdlib only) copies the pre-rendered `entry.png`
into `MAKEFUN_OUTPUT_DIR` (default `/output`). It makes no network
calls, so repeated runs write byte-identical output. `render.py` is the
build script that drew the front page; it is kept in the repo as the
build record and is not run by the entrypoint.

## Local verification (2026-11-29)

- `entry.png`: 1024×1024 RGB PNG, 97,005 bytes (< 1 MiB gate).
- `main.ts` run 3× locally: all three outputs share sha256
  `08b7a45543434000cc6fe7b94728ebb0e9e016c63d36e8e72188b2ba2b5abddd`.
- Image inspected visually: masthead, dateline "SUNDAY, 29 NOVEMBER
  2026", lead story and six secondary boxes all legible, no clipped or
  overlapping text.
