# THE WORLD TODAY — 5 December 2026

One-page newspaper front page summing up 5 December 2026 world news in a
single image (`entry.png`, 1024x1024, hand-drawn with Pillow).

## Contents

- **Masthead** — THE WORLD TODAY, Saturday 5 December 2026.
- **Saturday in Numbers** — 2 killed in Kyiv; 62 dead in Papua; Bitcoin
  $45,600, -13.6%; 72.66tn won defence budget; 3 tankers hit, Hormuz.
- **Three hero stories** — 1 Ukraine War (Russian strike hits Kyiv),
  2 Asia (Kim Jong Un ends first state visit to China), 3 Markets
  (Bitcoin crashes 13.6% to $45,600). Each hero has a drawn scene, a
  headline, a deck, a source line, a status badge, and a WHY IT MATTERS box.
- **More World News** — stories 4–11 (Seoul, Papua, Hormuz, Syria,
  Lebanon, Fort Hood, Climate, Washington).
- **The World in One Map** — equirectangular world map with red numbered
  pins 1–11 matching the stories above.
- **In Brief** — twelve numbered one-liners, stories 1–12.
- **Markets strip** — BTC, Brent, S&P 500, Nasdaq, Dow, Yen, 10-YR.

All facts are as reported on 5 December 2026. Sources: Reuters, AP,
Yonhap, WMO, CME FedWatch, Sky News.

## Build

`python3 render.py` renders `entry.png` (deterministic: two runs are
byte-identical). `main.ts` is a copy-gate only: it validates the
already-rendered `entry.png` and copies it byte-for-byte to
`$MAKEFUN_OUTPUT_DIR/entry.png`.

## make.fun

```
makefun anchor 5fe2fcccd8d7b111d9a958db38c7343ecb226ec3 round 34564328
```

Entry for competition news-image-20261205, "Sum up 5 December's world
news in one image".
