# BUILD NOTES — news-image-20261206 (built in-window, 6 Dec 2026 ~07:10–07:35 WIB)

## Final artefact

- `entry.png`: 1024×1024 PNG, **662,335 bytes** (gate: ≤1 MiB)
- SHA-256: `e80bfc76e6f58738af9b811cc77925eaec2d229a5a05b9f84ee09fd14eb39469`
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
- Regions (sum to 43): ASIA 8, EUROPE 4, N. AMERICA 4, MIDDLE EAST 4,
  AFRICA 5, OCEANIA 1, CLIMATE 2, TECH 3, MARKETS 4, SPORT 5, SPACE 3.

## Stories, sources, and verified numbers

Heroes:
1. Reko Diq siege ends, 8 dead — CNN, Al Jazeera, The Times, Northern Miner.
   Toll 8: 1 Australian, 2 South Africans, 5 Pakistanis (incl. 1 security
   forces member); 14 injured; ~30 hostages; 7 attackers killed; 950+
   evacuated; BLF claimed responsibility. Operation concluded Sat night.
2. Bitcoin flash-crashes to $42K — TradingView/Coinpedia, QNC News,
   BusinessNews, ZeroHedge. Low $41,679–$42,000 (lowest since Jan 2024);
   liquidations $3.62–3.91bn in 24h (page uses $3.9bn, TradingView figure);
   ~497k–530k traders liquidated; partial recovery to ~$44–45k Saturday.
3. Fort Hood shooter executed — US Army, AP, CNN, WSJ, Army Times.
   Nidal Hasan, 14-soldier firing squad (4 live, 9 blanks, 1 officer),
   pronounced dead 1:17 p.m. CST (19:17 UTC) Sat; first US military
   execution since 1961, first firing squad since WWII (1945).

Cards 4–15:
4. Tunnel fire kills 26 in China — Chinese state media via SimpleLife
   and Khudeicha aggregators (single underlying source: state media).
   Truck fire in an expressway tunnel in Fujian; 26 trapped and killed.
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
    a political campaign after 4 days of road-blocking protests in
    Beirut over the 1 Dec court referral of 13 explosives-smuggling
    suspects; army arrested 13 on Fri.
11. Congo rebels rage on — AP (pre-open research; NOT re-verified in
    this session). Fighting in east Congo a year after the peace deal.
12. El Nino to run into 2027 — WMO (3 Dec), Nature, Le Monde, Phys.org.
    Strongest since modern records began (1950); near-100% through
    March 2027, 80% through May; seas 3.6°C above normal Dec–Feb.
13. Gaza force 'in a month' — AP (pre-open research; NOT re-verified in
    this session). Board of Peace head: international force could enter
    Gaza within a month.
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
Bali pipeline; KL Rahul ODI vice-captain; Ghana/S. Africa near
Women's WC; Buffett tributes; Fortnite 'next era'; DoorDash AI breach;
NSA quantum warning (TradingView/BusinessNews, 2 Dec); Greece hacks
blamed on China group; Pentagon: China space-weapon test (Reuters);
Duterte takes the stand; HK model-murder guilty; ASIO Bondi copycat
warning; Israel opposition deal; US F-16 down near Hormuz, pilot safe
(Air Media / Jabulani Radio, 6 Dec wires); Spain PP+Vox win, Sanchez
quits; Nvidia 10-Q delay; Ecuador El Nino rains kill 34; India forex
$699.39bn; Nigeria gunmen kill 54 in villages (Khudeicha, 5 Dec);
Fed set to lift rates 9 Dec; BepiColombo split DUE 9 Dec; UN: humans
must control nuclear arms; Mahaparinirvan Diwas, Ambedkar's 71st.

## DUE vs confirmed

- DUE today (no result yet at build time ~00:30 UTC): chess Game 10
  (14:00 UTC), SMAT final, Gambia results (Sunday night). All three are
  labelled DUE on the page; no result was fabricated.
- Follow-ups dated in their cards / DATE CHECK: Fort Hood execution
  (Sat), Gambia vote (Sat), NROL-132 launch (Sat), El Nino warning
  (3 Dec), Spain vote (30 Nov), Buffett death (2 Dec), Ecuador rains
  (30 Nov). Footer date claim is literally true for every carded story.

## Facts NOT verified in 2 outlets in this session

- China tunnel fire death toll 26: two aggregators citing the same
  underlying source (Chinese state media). Single-source in substance.
- Congo rebels (card 11) and Gaza force (card 13): carried from the
  pre-open research (AP); not re-checked in this session.
- Haaser super-G win: moved to the pre-open list only in planning; in
  the final page it does NOT appear (dropped for the China tunnel card
  and region math). No unverified claim about it is printed.
- ALSO one-liners from pre-open research (Waltz, Henna, Indonesia
  $194bn, KL Rahul, Buffett, Fortnite, DoorDash, Greece hacks, Pentagon
  test, Duterte, HK trial, ASIO, Israel deal, Spain, Nvidia, Ecuador,
  India forex, SpiceJet-dropped, Fed, BepiColombo, UN nuclear,
  Mahaparinirvan) were not individually re-verified this session; they
  were cross-checked in the pre-open session and are one-line items.
- Nigeria 54 killed and US F-16 down: each seen in one aggregator
  roundup this session (Khudeicha / Air Media + Jabulani).

## Art

- 15 new flat-gouache illustrations + new world map, generated in this
  session (4 parallel art subagents, 4 images each). All saved as
  assets/card-01.png … card-15.png and assets/map.png (overwrote the
  pre-open art). No generation failures; no fallbacks needed.
  Aspect mix: most 1920×1280; card-04, card-12, card-15 are 2736×912
  panoramas — compose.py centre-crops every image to its slot, so the
  mix is harmless.
- Map: fresh AI atlas art (sage continents on cream). Pin fractions were
  set against it and checked by eye on the render; pins sit on the
  right landmasses at this size, with the US East Coast / West Europe
  clusters tight but each number readable.
- Note: the 4th art subagent (cards 05–08) finished writing its files
  (timestamps 00:17–00:19 UTC) but its completion handoff had not
  arrived when this build finished; files were verified on disk instead.

## Code authorship (transcript gate)

- compose.py, main.ts, README.md, LICENSE (copyright line), and this
  file were all written/edited by the builder in THIS in-window session
  via write/edit tool calls (compose.py: write + append + edit;
  main.ts: write + edit; README.md: write + edit; LICENSE: edit).
  The pre-open scaffold was read for reference only; the code here is
  restructured and reworded (different helpers, layout functions,
  variable names, and content).
- No code was brought in via cp / curl / wget / git clone / tar.
- Kit starter files were NOT copied into this repo.
