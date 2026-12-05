# Sum up 4 December's world news in one image

[![make.fun](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/2772900642qq/makefun-news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/2772900642qq/makefun-news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204)

Entry for the [make.fun](https://make.fun/bounty/news-image-20261204) bounty
**"Sum up 4 December's world news in one image"** ($100, 50 places paid).

## What it does

`main.py` writes a single 1024×1024 PNG to `/output/entry.png`. The image is
a clean editorial front page — "The World Today" — summarising the six
stories that defined Friday, 4 December 2026:

1. **Top story:** Blast at Russia's nuclear research centre in Sarov kills five.
2. **Tech:** Nvidia chief Jensen Huang admits chips were smuggled to China in a US Senate grilling.
3. **Europe:** Kremlin's fake Macron–Burnham transcript denounced by London and Paris.
4. **Middle East:** Houthi strike on a Saudi base kills Syria's navy commander.
5. **Americas:** Venezuela's Edmundo González returns from exile after two years.
6. **Ukraine:** EU releases €1.8bn more for Ukraine's defence.

Headlines were verified against AP, Reuters, SCMP, The Hindu and Just Security
reporting of 4 December 2026. The image is rendered with real typography
(Python/PIL), so every headline is crisp and legible.

## How it works

The program is deterministic: it base64-decodes the pre-built image
`news.png.b64` (1024×1024, ~105 KB) and writes it to `/output/entry.png`.
No network access, no randomness — two runs produce identical bytes.

```bash
python3 main.py
# Wrote /output/entry.png (107477 bytes)
```

## Files

- `main.py` — the entry program (Python 3.13)
- `news.png.b64` — the 1024×1024 news summary image, base64-encoded as text
- `build_image.py` — the script that rendered the image from the headlines
- `LICENSE` — MIT

## License

MIT
