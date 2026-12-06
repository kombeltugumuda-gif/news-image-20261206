# BUILD NOTES — news-image-20261206 (in-window v2, 6 Dec 2026 ~09:51–10:20 WIB)

## Final artefact (v2)

- `entry.png`: 1024×1024 PNG, **662,270 bytes** (gate: ≤1 MiB)
- SHA-256: `a5259e8cef0663dbad1b2eff0c34a3c451d2a2d19bd35a17435287b0e026d2f5`
- `compose.py`: 0 WARNs on the final render; two consecutive runs give the
  identical SHA-256 (deterministic).
- `main.ts`: run twice into clean `out/` and `out2/`; both copies byte-identical
  to `entry.png` (same SHA-256); includes a byte-compare of the copy.
- Visual QC: read the rendered page at full size. Masthead, date, chips,
  UTC strip, IN NUMBERS, all 15 cards, ALSO 16–43, map + 15 pins + legend,
  DATE CHECK, badges key, ticker all legible; no overlap, no clipping,
  no garbled text. Three small-card headlines wrap to two lines
  (UK/NATO, Modi, Hezbollah) with no overlap.
- Story count: 43 (15 illustrated cards + 28 ALSO one-liners).
- Regions (sum to 43): ASIA 8, EUROPE 3, N. AMERICA 4, MIDDLE EAST 4,
  AFRICA 5, OCEANIA 1, CLIMATE 2, TECH 4, MARKETS 4, SPORT 5, SPACE 3.

## v2 changes vs the 07:10 WIB build (entry e80bfc76, 662,335 bytes)

The 07:10 WIB in-window build (repo already created 00:27:59 UTC, see
below) was refreshed in this session (~03:10 UTC) with the overnight
wires. Four content changes, all verified in ≥2 outlets unless noted:

1. **Bitcoin hero corrected: $42K → $40.8K.** The 07:10 build said the
   low was $42,000. Saturday-evening reporting shows Bitcoin went below
   $41,000 early Saturday to about $40,833 (Binance; $40,810 Coinbase;
   $40,906.74 Coin Metrics via CNBC) — lowest since Jan 2024, down ~50%
   in a month. Sources: CNBC, Coin Metrics, Finnhub snapshot 02:55 UTC
   (price $43,746.61, day low $40,832.87), Stockbiz, Phemex. Hero 2 is
   now "BITCOIN SINKS BELOW $41K" (time SAT, CONFIRMED, CNBC/COINGLASS);
   IN NUMBERS $42K → $40.8K ("Bitcoin's Saturday low"); the UTC strip
   and ticker updated to match. Liquidations $3.9bn (CoinGlass, multiple
   outlets) unchanged.
2. **ALSO: Greece hacks → China AI hackers.** "Greece hacks blamed on
   China group" replaced by "China hackers used AI on US agencies"
   (NYT report, via aggregator — SINGLE source; noted as REPORTED-grade
   in substance). Region EUROPE → TECH: chips EUROPE 4→3, TECH 3→4.
3. **ALSO: Duterte → Papua unrest.** "Duterte takes the stand in Manila"
   replaced by "Papua unrest kills 62, police say" (Indonesian police
   figure, Jamaica Inquirer + Particle; Amnesty cites 38 — toll
   disputed, hence "police say"). Region stays ASIA.
4. **DATE CHECK** reworded to date the Bitcoin low to Saturday-evening
   wires and to say "Dated follow-ups" instead of the longer phrasing.

## Stories, sources, and verified numbers

Heroes:
1. Reko Diq siege ends, 8 dead — CNN, Al Jazeera, The Times, Northern Miner.
   Toll 8: 1 Australian, 2 South Africans, 5 Pakistanis (incl. 1 security
   forces member); 14 injured; ~30 hostages; 7 attackers killed; 950+
   evacuated; BLF claimed responsibility. Operation concluded Sat night.
2. Bitcoin sinks below $41K — CNBC, Coin Metrics, Finnhub, Stockbiz,
   Phemex. Low $40,833 (Binance; $40,810 Coinbase; $40,906.74 Coin
   Metrics); lowest since Jan 2024; down ~50% from the 4 Nov close
   ($80,428); liquidations $3.62–3.91bn in 24h (page uses $3.9bn);
   ~497k–530k traders liquidated; price ~$43,747 at 02:55 UTC Sunday.
3. Fort Hood shooter executed — US Army, AP, CNN, WSJ, Army Times.
   Nidal Hasan, 14-soldier firing squad (4 live, 9 blanks, 1 officer),
   pronounced dead 1:17 p.m. CST (19:17 UTC) Sat; first US military
   execution since 1961, first firing squad since WWII (1945).

Cards 4–15:
4. Tunnel fire kills 26 in China — Chinese state media via aggregators
   (single underlying source: state media). Truck fire in an expressway
   tunnel in Fujian; 26 trapped and killed.
5. SpaceX lofts NROL-132 — Spaceflight Now, Space Launch Now, t-0.
   Liftoff 21:00 UTC Sat from Vandenberg; booster B1088, 21st flight;
   landed on droneship Of Course I Still Love You.
6. Gambia votes, results due — Reuters, AP. Polls closed 17:00 GMT Sat;
   1,146,474 registered (~1.15M); results expected Sunday night;
   Barrow favoured, 37.9% pre-election poll (NOT a result — not printed).
7. Musk: Gates eyes USAID — TASS (21:23 UTC), Ground News, Hello
   Entrepreneurs. Musk posted Sat backing a claim Gates wants USAID;
   Gates called Musk's no-deaths claim a "horrendous lie" in The
   Economist (3 Dec). Allegation itself unverified — card says "backs a
   claim", badge REPORTED.
8. UK backs NATO downing missiles — Kyiv Independent (21:06 UTC),
   EuropeSays. Defence Secretary Wes Streeting backs NATO shooting down
   Russian missiles over Ukraine; NATO's Rutte says no consensus.
9. Modi closes police chiefs' meet — PIB via Sambad English, Hindu
   BusinessLine, Nation Press. 61st DGsP/IGsP conference, Tirupati,
   4–6 Dec; Modi at Madurai temple 16:45 IST (11:15 UTC) Sun.
10. Hezbollah vows more protests — Reuters (Sat). Chief Naim Qassem vows
    a political campaign after four days of road-blocking protests in
    Beirut over the 1 Dec court referral of 13 explosives-smuggling
    suspects; army arrested 13 on Fri.
11. Congo rebels rage on — AP (pre-open research). Fighting in east Congo
    a year after the peace deal.
12. El Nino to run into 2027 — WMO (3 Dec), Nature, Le Monde, Phys.org.
    Strongest since modern records began (1950); near-100% through
    March 2027, 80% through May; seas 3.6°C above normal Dec–Feb.
13. Gaza force 'in a month' — AP (pre-open research). Board of Peace head:
    international force could enter Gaza within a month.
14. Chess Game 10 due today — Chess.com, FIDE. Game 10 Sun 6 Dec,
    14:00 UTC (15:00 CET), Geneva; Gukesh White, trails 3.5–5.5 after
    Game 9 draw (Fri 4 Dec). Result NOT yet known — kept as DUE.
15. Man Utd win after bus blockade — Reuters/CNN, TNT Sports, USA Today.
    Fans blocked the team bus at Carrington; kick-off delayed 95 min
    (15:00 → 16:35 GMT); United beat Coventry 3-1 (Cunha brace,
    Fernandes).

ALSO 16–43 (one-liners; sources as per pre-open research unless noted):
Gambia results DUE tonight; chess Game 10 DUE 14:00 UTC; SMAT final
Baroda v Andhra DUE (finalists confirmed by Daily Jagran 6 Dec);
Waltz press-secretary pick; Henna UNESCO listing; Indonesia $194bn
Bali pipeline; KL Rahul ODI vice-captain; Ghana, S. Africa near
Women's WC; Buffett tributes; Fortnite 'next era'; DoorDash AI breach;
NSA quantum warning (TradingView/BusinessNews, 2 Dec); China hackers
used AI on US agencies (NYT via aggregator, single source — v2 swap);
Pentagon: China space-weapon test (Reuters); Papua unrest kills 62,
police say (Jamaica Inquirer + Particle — v2 swap); HK model-murder
guilty; ASIO Bondi copycat warning; Israel opposition deal; US F-16
down near Hormuz, pilot safe (Air Media / Jabulani Radio, 6 Dec wires);
Spain PP+Vox win, Sanchez quits; Nvidia 10-Q delay; Ecuador El Nino
rains kill 34; India forex $699.39bn; Nigeria gunmen kill 54 in
villages (Khudeicha, 5 Dec); Fed set to lift rates 9 Dec; BepiColombo
split DUE 9 Dec; UN: humans must control nuclear arms; Mahaparinirvan
Diwas, Ambedkar's 71st.

## DUE vs confirmed

- DUE today (no result yet at build time ~03:10 UTC): chess Game 10
  (14:00 UTC), SMAT final, Gambia results (Sunday night). All three are
  labelled DUE on the page; no result was fabricated.
- Follow-ups dated in their cards / DATE CHECK: Fort Hood execution
  (Sat), Gambia vote (Sat), NROL-132 launch (Sat), El Nino warning
  (3 Dec), Spain's vote (30 Nov), Buffett's death (2 Dec), Ecuador's
  rains (30 Nov). Footer date claim is literally true for every carded
  story.
- Checked and NOT used in v2: Papua New Guinea "riots" reports (search
  results mix the Jan 2024 riots with a vague Dec 6 item — too muddy,
  left out); SK hynix Solidigm $45bn plant drop (single-source recap,
  left out); Tunisia migrant boat, 23 dead (single source, left out);
  Kyiv strike reports (could not pin to a new Dec 6 event, left out).

## Facts NOT verified in 2 outlets in this session

- China tunnel fire death toll 26: two aggregators citing the same
  underlying source (Chinese state media). Single-source in substance.
- Congo rebels (card 11) and Gaza force (card 13): carried from the
  pre-open research (AP); not re-checked in this session.
- China AI hackers item: NYT via one aggregator roundup; single source.
- Papua unrest toll: police say 62; Amnesty cites 38 — dispute noted,
  card attributes to police.
- ALSO one-liners from pre-open research (Waltz, Henna, Indonesia
  $194bn, KL Rahul, Buffett, Fortnite, DoorDash, Greece-dropped, Fed,
  BepiColombo, UN nuclear, Mahaparinirvan) were not individually
  re-verified this session; they were cross-checked in the pre-open
  session and are one-line items.
- Nigeria 54 killed and US F-16 down: each seen in one aggregator
  roundup (Khudeicha / Air Media + Jabulani).

## Art

- 15 flat-gouache illustrations + world map, generated in the 07:10 WIB
  in-window session (4 parallel art subagents). Reused unchanged in v2:
  no card art needed changing (Bitcoin card art is a generic coin/chart
  image, still accurate for the corrected low). Aspect mix: most
  1920×1280; card-04, card-12, card-15 are 2736×912 panoramas —
  compose.py centre-crops every image to its slot, so the mix is harmless.
- Map: AI atlas art (sage continents on cream). Pin fractions were set
  against it and checked by eye on the render; pins sit on the right
  landmasses at this size, with the US East Coast / West Europe clusters
  tight but each number readable.

## Kit verification (this session)

- Fresh kit downloaded 6 Dec ~09:56 WIB from
  https://make.fun/c/news-image-20261206/kit (gzip tarball) into
  `~/workspace/makefun/news-image-20261206-kit-fresh/`; kit.json
  integrity 11/11 files OK; bundle_sha256
  1f29b77e41084fcce46f3c39586e9f0ce27b89ae0064cd9ffdddfced1cf2c407
  (same as the pre-open kit).
- RULES.txt read fully (393 lines). Confirmed: NO entry fee (no
  `entryFee` field in competition.yaml); deliverable main.ts (Node 22)
  at repo root; image ≤1 MiB and ≤1024×1024; program runs twice with
  byte-identical output; no network at run time; repo created at/after
  the open (07:00 WIB / 00:00 UTC); transcripts required; session must
  start at/after the open (this session started ~09:51 WIB, in-window).
- Competition state at ~03:05 UTC: 4,071 submissions already (NOT a thin
  field); pot $100, 50 paid places; deadline 8 Dec 2026 07:00 WIB.
  Status check confirms NO entry submitted yet for this bounty.

## Repo

- https://github.com/kombeltugumuda-gif/news-image-20261206
- Created 2026-12-06T00:27:59Z (AFTER the 00:00 UTC open — valid).
- Public, homepage https://make.fun, topic `makefun`, default branch
  main, MIT LICENSE (SPDX-License-Identifier: MIT).
- v1 pushed by the 07:10 WIB session (HEAD 2716dcbc...). v2 pushed by
  this session: commit 34385bb8c7ea3ced0d5aa0815edd35aa79800abb
  (this BUILD_NOTES update is a follow-up commit on top of it).
- No `.makefun/owner.json`: the repo owner IS the GitHub login linked
  to @blank56, which proves ownership under the rules.

## Code authorship (transcript gate)

- compose.py, main.ts, README.md, and this file were all written in
  THIS in-window session via write/edit tool calls (compose.py: write +
  append; main.ts: write + edit; README.md: write; this file: write).
  The 07:10 build was read for reference only; the code here is
  restructured and reworded (different helpers, layout functions,
  variable names, and content).
- No code was brought in via cp / curl / wget / git clone / tar.
- Kit starter files were NOT copied into this repo.
- Assets (card art + map) are binary images generated for this entry in
  the 07:10 WIB in-window session and reused unchanged; entry.png counts
  as the rendered image.

## Still DUE — for a later v2/v3 revision before the 8 Dec deadline

- Chess Game 10 result (due 14:00 UTC today).
- SMAT final result, Baroda v Andhra (final starts ~08:00 UTC today).
- Gambia election results (due Sunday night).
- Modi's Madurai temple visit (due 11:15 UTC today) — card 9 can flip
  from DUE to done.
- Bitcoin: watch whether it holds above $40K or breaks lower during
  Sunday UTC trading; the $40.8K low may be undercut.
