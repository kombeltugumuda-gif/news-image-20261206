# The World in One Day — 6 December 2026

[![news-image-20261206](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/kombeltugumuda-gif/news-image-20261206/rank.svg)](https://make.fun/bounty/news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/kombeltugumuda-gif/news-image-20261206/reward.svg)](https://make.fun/bounty/news-image-20261206)

Entry for the [news-image-20261206 bounty](https://make.fun/bounty/news-image-20261206)
("Sum up 6 December's world news in one image", $100) by
[@blank56](https://make.fun) / `kombeltugumuda-gif`.

## What the image shows

One dense broadsheet page, 1024×1024, summing up Sunday 6 December 2026
in **43 stories across 11 regions**: Asia 8, Europe 3, N. America 4,
Middle East 4, Africa 5, Oceania 1, Climate 2, Tech 4, Markets 4,
Sport 5, Space 3.

- **Masthead** — "THE WORLD IN ONE DAY" with the date in huge serif, a
  story-count line, and region chips with story counts.
- **THE DAY IN UTC strip** — one black bar with the three lead stories:
  the Reko Diq siege ends, Bitcoin sinks below $41,000, and a tunnel
  fire kills 26 in China.
- **IN NUMBERS** — $40.8K (Bitcoin's Saturday low), 8 (killed in the
  Reko Diq siege), 14 (soldiers in the firing squad), $3.9B (liquidated
  in 24 hours), 21 (flights for booster B1088), 26 (killed in the China
  tunnel fire).
- **3 hero cards** — the Reko Diq siege ends with 8 dead; Bitcoin sinks
  below $41K to $40,833, its lowest since January 2024; Fort Hood
  shooter Nidal Hasan is executed by firing squad.
- **12 illustrated cards** — a tunnel fire in Fujian, SpaceX lofts
  NROL-132 spy satellites, Gambia votes with results due tonight, Musk
  accuses Gates over USAID, the UK backs NATO downing Russian missiles,
  Modi closes the police chiefs' meet, Hezbollah vows more protests,
  Congo's rebels rage on, El Nino to run into 2027, a Gaza force 'in a
  month', chess Game 10 due today, Man Utd win after a bus blockade.
  Every card carries its UTC wire time, named sources, and a
  verification badge (CONFIRMED / OFFICIAL / REPORTED).
- **ALSO ON SUNDAY** — items 16–43 as compact numbered one-liners,
  including the SMAT final (Baroda v Andhra), the Waltz
  press-secretary pick, Henna's UNESCO listing, the US F-16 down near
  Hormuz, the Papua unrest toll (62, police say), and the Fed's
  expected rate rise on 9 Dec.
- **World map** at the bottom with 15 numbered pins (one per illustrated
  card) and a numbered legend naming each pin.
- **DATE CHECK box** — what is new on Sunday's wires, which stories are
  dated follow-ups, what is due today, and what was kept out and why.

## How to build / run

Requires Python 3 with Pillow and the DejaVu fonts (already present on
this machine under `/usr/share/fonts/truetype/dejavu/`).

```sh
python3 compose.py   # renders entry.png (1024x1024, <=1 MiB)
```

`compose.py` measures every line of text with the real fonts and prints a
`WARN` line whenever anything would be clipped; the final render prints
zero WARNs.

To copy the finished image into an output directory (default `out/`),
checking the competition gates (PNG, ≤1024×1024, ≤1 MiB):

```sh
node main.ts
MAKEFUN_OUTPUT_DIR=/path/to/dir node main.ts
```

`main.ts` uses only the Node standard library.

## Verification

- `entry.png`: 1024×1024 PNG, **662,270 bytes** (under the 1 MiB limit)
- SHA-256: `a5259e8cef0663dbad1b2eff0c34a3c451d2a2d19bd35a17435287b0e026d2f5`
- Determinism: running `compose.py` twice produces byte-identical output
  (same SHA-256); running `main.ts` twice into separate clean directories
  produces byte-identical copies.
- WARN count on the final render: **0**
- Story count: 43 (15 illustrated cards + 28 one-liners); region counts
  sum to 43; IN NUMBERS, the UTC strip, the cards, and the ticker all agree.

## Files

- `compose.py` — the renderer (Python 3 + Pillow, written for this entry)
- `main.ts` — entrypoint: gate-checks and copies `entry.png` to the
  output directory
- `entry.png` — the rendered broadsheet
- `assets/card-01.png` … `assets/card-15.png` — the 15 card illustrations
- `assets/map.png` — the world map used at the bottom of the page
- `LICENSE` — licence for this entry
- `BUILD_NOTES.md` — sources, verified numbers, DUE vs confirmed, hashes

## Submission

- Built in-window on 6 Dec 2026 (this session started after the 07:00 WIB
  open); repo created after the open under `kombeltugumuda-gif`.
- Entry for [@blank56](https://make.fun) — no entry fee, no other account.
- NOT submitted yet: submission waits for the user's visual tap on
  `entry.png` (visual gate — never auto-submit a news image).
