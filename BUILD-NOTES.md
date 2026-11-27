# BUILD-NOTES — news-image-20261126

Bounty: "Sum up 26 November's world news in one image" (news-image-20261126).
Competition: open, free, $100 pot top 50. Entries close 28 Nov 2026 07:00 WIB.
Result due 12 Dec 2026 15:00 WIB.

## Stories (all verified as 26 November 2026 — happened or first reported that day)

1. LEAD — Thanksgiving nor'easter cuts power to 836,000 (US weather)
   - A powerful Thanksgiving nor'easter lashed the US East Coast with 50–70 mph
     gusts; PowerOutage.us counted 836,000 customers without power by mid-afternoon
     (Reuters), rising to 961,000 by 7:30 p.m. ET. Macy's 100th Thanksgiving Day
     Parade was postponed for the first time ever, moved to Saturday.
   - Sources: Reuters (via PowerOutage.us), AP, CNN. Verified 27 Nov 2026.

2. Trump tells Putin to "pull back" (diplomacy)
   - In a Truth Social post on Thursday 26 Nov, President Trump said he had asked
     Vladimir Putin, during their talks in China last week, to "pull back all
     military aggression against territories throughout Europe", hoping for a quick
     Russia–Ukraine deal.
   - Sources: Reuters, The Independent. Verified 27 Nov 2026.

3. Houthi strikes hit Saudi ports (Middle East)
   - The Saudi-led coalition confirmed a Houthi projectile hit Jizan port on the
     Red Sea coast (minor damage, no civilian casualties); a drone was intercepted
     near Jeddah and missiles over Riyadh. The Houthis claimed hits on Riyadh's
     financial district. Attacks ran from the evening of 25 Nov into the morning
     of 26 Nov; the confirmations and interceptions were reported 26 Nov.
   - Sources: Rigzone (26 Nov 02:46 EST), ANI (26 Nov), Saudi coalition. Verified 27 Nov 2026.

4. Norse Atlantic grounds every flight (Europe / business)
   - Norse Atlantic Airways suspended all flights on Thursday 26 Nov and said it
     will file for bankruptcy if it cannot urgently secure short-term financing,
     a day after warning its finances were "critical".
   - Sources: FlightGlobal (26 Nov 08:04 UTC), Skift, Simple Flying. Verified 27 Nov 2026.

5. Switzerland counts five AI-agent cyberattacks (tech / security)
   - Switzerland's Federal Office for Cybersecurity said five cyberattacks in
     recent days used AI agents; three targeted critical infrastructure and four
     succeeded — the first such cases in the country. Case count given in an SRF
     interview with director Florian Schütz on 26 Nov; Reuters reported it 26 Nov.
   - Sources: Reuters (26 Nov), The Hacker News, Swiss BACS. Verified 27 Nov 2026.

6. Bank of Korea raises rate to 3.25% (Asia / economy)
   - The Bank of Korea raised its benchmark rate a quarter point to 3.25% on
     Thursday 26 Nov (5–2 vote), its highest since November 2024, and lifted its
     2027 growth forecast to 4.1% on a chip-driven export boom.
   - Sources: Reuters (26 Nov), MoneyToday. Verified 27 Nov 2026.

## Candidates dropped after date-checking (not 26 Nov news)

- Dow tops 50,000: first close above 50,000 was Tuesday 24 Nov (50,018.70).
  26 Nov headlines were re-reporting the 24 Nov close; US markets were closed
  26 Nov for Thanksgiving. NOT used.
- Huawei convicted: Brooklyn jury verdict was 24 Nov (DOJ announced 24 Nov).
  NOT used.
- US tariffs on Brazil (10% aircraft duty): USTR proposal unveiled Wednesday
  25 Nov; Embraer's reaction was 26 Nov but the proposal is 25 Nov news, and
  the 25 Nov entry already covered the tariff round. NOT used.
- Kushner calls Putin a "grandmaster of politics": the MD Meets podcast episode
  was released Wednesday 25 Nov (CNN reported it 26 Nov); also duplicates the
  Trump–Putin diplomacy beat. NOT used.

## Design

- 1024x1024 newspaper front page, drawn entirely in code (Python + Pillow,
  DejaVu fonts). No photos, no external images, no network.
- Masthead "THE WORLD IN ONE DAY" with the date "THURSDAY, 26 NOVEMBER 2026"
  as the most prominent text, then a full-width lead panel (storm) and a 2x2
  grid (Trump–Putin, Houthi strikes, Norse Atlantic, Switzerland AI attacks),
  plus an "ALSO TODAY" strip (Bank of Korea) and a sources line.
- Every illustration is drawn with Pillow primitives (rectangles, ellipses,
  polygons, lines) in this session's own drawing code.

## Files

- `draw_frontpage.py` — the drawing program (fresh code, written for this entry)
- `entry.png` — the front-page image (1024x1024, < 1 MiB)
- `main.py` — entry point: copies `entry.png` to $MAKEFUN_OUTPUT_DIR (default /output)
- `BUILD-NOTES.md` — this file
- `README.md` — badges + description
- `LICENSE` — MIT

## Verification

- `python3 draw_frontpage.py` regenerates entry.png; check size < 1 MiB,
  dimensions 1024x1024; view the image and confirm text is legible and correct.
- `python3 main.py` twice with different MAKEFUN_OUTPUT_DIR values, then
  compare sha256 — must be byte-identical.
