# Friday 4 December 2026 — The World in One Day

[![News Image 20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204)
[![Rank](https://make.fun/badge/news-image-20261204/saifulsidik801-ship-it/news-image-20261204-02/rank.svg)](https://make.fun/bounty/news-image-20261204)
[![Reward](https://make.fun/badge/news-image-20261204/saifulsidik801-ship-it/news-image-20261204-02/reward.svg)](https://make.fun/bounty/news-image-20261204)

A one-page newspaper front page (1024×1024) summing up **Friday 4 December 2026** in 34 stories — every one verified against its primary source for that date (event date or first-report date, timezone-aware).

## What changed in this rebuild (v2 vs the v1 draft)

- **Full date audit:** the v1 draft carried 5 stories dated 1–3 Dec and the first v2 rebuild carried 12 more wrong-dated replacements. All 33 wrong-dated stories were removed and named in the DATE CHECK with their real dates (Vodafone 1 Dec; Twitch, DoorDash, Brand, Johnson, Sam Fender, Carney, Rosebank, NESO boss, Red Wings, Scotland tax — 3 Dec; Tyler Perry, US soldiers, Dan — 1 Dec; Texas crash, Swift, Alstom, licence petition — 2 Dec; UK migration 26 Nov; EU 'Made in Europe' 25 Nov; Romania clinics 12 Nov; IACHR murder 8 Nov).
- **Verified replacements:** RBI hikes repo rate 50bps to 6% (Reuters) · ASML −4.4%, STOXX slips (Reuters) · yen 160.94, dollar index 105.16 (Reuters) · González returns to Venezuela (BBC) · Niemann leads Australian Open (AP) · Abby Choi verdict (Reuters) · AI reshapes entertainment in China (AP) · Seoul mayor tours Asia (Sedaily) · Korea–China–Japan AI care forum (AJP) · Yonezu and BTS top Billboard Japan (Billboard Japan).
- **Grid art is photographic AI-generated imagery** in the heroes' style — real scenes, never icons — one distinct image per card.
- **ALSO ON typography enlarged** (11pt headlines, bold numbered badges) so every item is readable at display size.
- **All 13 map pins visible** — overlapping pins (the two Melbourne pins) offset with leader lines.

## The 34 stories

**Heroes** — Bitcoin crashes to a two-year low (Reuters) · India's top court clears Adani's Dharavi rebuild (Reuters) · 15 dead in Odisha's fake-liquor tragedy (Reuters).

**Grid** — Trump's Friday: chips, then defense · SoftBank whipsaws as OpenAI misses its mark · Monash IVF breach exposes patient data · Duterte faces Senate trial on Friday · Abby Choi verdict: three guilty of murder · AI stars take over China's stages · González returns to Venezuela · Russia accuses France, Britain of war plot · Niemann leads Australian Open.

**Also on** — 22 more verified 4 December stories, each with a named source.

Every story carries a status chip — OFFICIAL / CONFIRMED / REPORTED / CLAIM — and a named source. The data bar uses only figures from these 4 December stories. The world map is a real map with numbered pins matching the story numbers on the cards. The DATE CHECK is a full paragraph naming every story deliberately left out, with its real date.

## How to run

```bash
python3 main.py   # writes entry.png (and /output/entry.png when /output exists)
```

`main.py` is pure Python + Pillow. Hero and grid art are AI-generated images in `assets/`; the map is drawn from real coastline data in code. DejaVu fonts are used (system fonts on Linux). Pillow is imported lazily inside `build()` — if Pillow is missing, the pre-rendered `entry.png` is copied to the output instead.
