# The World in One Picture — 4 December 2026

[![make.fun competition](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204)
[![make.fun rank](https://make.fun/badge/news-image-20261204/PandiChang/news-image-1204/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard)
[![make.fun reward](https://make.fun/badge/news-image-20261204/PandiChang/news-image-1204/reward.svg)](https://make.fun/bounty/news-image-20261204)

Entry for the make.fun bounty [Sum up 4 December's world news in one image](https://make.fun/bounty/news-image-20261204).

## The entry

`main.py` (Python 3 + Pillow, no network) draws a one-page picture
newspaper dated **Friday, 4 December 2026** and writes it to
`/output/entry.png` (1024×1024 PNG, 478,146 bytes). The run is
deterministic: the same code, bundled fonts and bundled lead photo give
the same bytes on every run (verified: two runs, identical sha256). If
Pillow is unavailable it falls back to copying `assets/entry.png`, the
exact image the program produces.

## The stories on the page

Every story below happened, or was first reported, on Friday 4 December
2026, and each was cross-checked against at least two independent
sources before it was drawn.

1. **Lead — Kim heads home at dawn.** Kim Jong Un crosses back into North
   Korea by private train after a three-day state visit to China; KCNA
   says the trip raised ties to a "new higher stage". (KCNA via Reuters,
   AFP, CNA, Yonhap, Korea JoongAng Daily.)
2. **Bolton faces sentencing.** Prosecutors seek five years for the
   ex-Trump adviser, who pleaded guilty to retaining classified
   information; the judge decides today in Maryland. (Al Jazeera, AFP,
   TVC News.)
3. **Duterte takes the stand.** Vice-President Sara Duterte testifies in
   her own impeachment trial today, as her father faces day five at The
   Hague. (Rappler, Manila Times.)
4. **Kyiv mourns its dead.** The capital holds a day of mourning for the
   victims of this week's daytime strikes, after three days of Russian
   attacks. (Kyiv city officials via AFP wires.)
5. **Navy Day at sea.** India marks Navy Day with warships, aircraft and
   flypasts off Visakhapatnam and Kochi; Modi hails the fleet. (IANS, UNI,
   New Indian Express.)

Also today: four cheetah cubs born at Kuno on International Cheetah Day
(ETV Bharat); Gukesh, trailing 3–5, plays Game 9 with black in Geneva
(ChessBase, TOI); SpaceX lines up two Falcon 9 launches in one day
(Florida Today, Launch Library 2); Samsung and LG to show humanoid robots
at CES in January (Yonhap).

Stories that looked like 4 December news but were checked and left out:
the Kyiv Oasis mall strike and Gukesh's Game 8 draw both happened on
3 December; the Rassvet satellite launch, the WMO El Niño statement, the
India women's-reservation bill passage and the Bennett party split were
all 3 December as well.

## Layout

- `main.py` — the drawing program (entry point required by the bounty).
- `assets/lead.png` — the dawn-train lead illustration, generated for this
  entry through the media pipeline; no text, no likeness.
- `assets/entry.png` — the rendered front page, used only as a fallback.
- `entry.png` — the same rendered front page, for easy viewing.
- `fonts/` — DejaVu Serif/Sans TTFs bundled under their own license
  (see `fonts/NOTICE.md`) so rendering is byte-identical anywhere.
- `.makefun/owner.json` — entrant wallet.

## License

MIT (see `LICENSE`); bundled fonts keep their own license.
