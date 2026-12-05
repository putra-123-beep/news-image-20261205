# The World in One Day — Saturday 5 December 2026

A make.fun `news-image-20261205` entry (program/v1): one 1024×1024 front
page summing up the world's news of Saturday 5 December 2026.

## Status — 5 Dec 2026 ~21:05 WIB (REAL, v3)

- Rules read from `https://make.fun/api/competitions/news-image-20261205`.
- Playbook read: `~/workspace/makefun/leaderboard-study-2026-11-28.md`.
- Competition opened 5 Dec 2026 07:00 WIB (2026-12-05T00:00:00Z). Repo
  created after it opened.
- **Berita 5 Des sudah terisi (v3): 40 cerita nyata, semua terjadi atau
  pertama kali dilaporkan pada Sabtu 5 Des 2026, di 11 region.**
  Cerita 4 Des (ledakan Sarov, F-16 Hormuz, Bolton, Waltz, pardon Billie
  Holiday, leaflet Kuba, payroll AS −6.000) SENGAJA tidak dipakai dan
  dicatat di kotak date-check pada gambar.
- Hadiah: $100, 50 tempat (1st $20, 2nd $12, 3rd $6, 4–10 $2, 11–50
  $1.20). GRATIS, tutup 7 Des 2026 07:00 WIB (2026-12-07T00:00:00Z).
  Akun: bright-lark-83.
- entry.png v3: sha256
  `3d7a40d4246b99ba92b9935777ee06660ab318cd9c15797cc018ec182d84789b`,
  1024×1024, 140.700 byte (< 1 MiB), deterministik byte-identik.
- Mock-judge vs 5 entri top live (gambar artifact publik, juri Gemini
  pengganti, 10 duel dua arah): 2 menang – 8 kalah (0,20). Menang 2/2
  lawan peringkat 5; kalah dari peringkat 1–4 — selisihnya kedalaman
  editorial (kartu "why it matters", strip timeline), bukan tanggal.

## Rules (from the competition API)

- Program (main.ts Node 22 or main.py Python 3.13) in the root of a public
  GitHub repo owned by our own account, created after the competition
  opened, under an OSI-approved license. It writes one image to
  `/output/entry.png`.
- Image: whole PNG or JPEG, at most 1 MiB, 1024×1024 pixels.
- No network; the program runs twice and both runs must write the same bytes.
- At most 10 submissions a day, 20 in all; last submission is final.
- Judge: pairwise image judge — each entry plays 4 games vs fixed house
  images + 8 vs the house images nearest its strength; top 100 also play
  sealed games against one another. Final: Swiss rounds + playoff among
  the top 52. Ties: playoff games, then smaller file, then earlier receipt.
- Transcripts of the agent sessions that built the entry are required.
- Payout in USDC on Solana; escrow locked for this bounty.

## Winning formula (playbook, news-image rounds)

- 13 Nov round: 33–35 stories, 6 continents, front page + map.
- 18 Nov round: 40–60 stories, 7 regions, sourcing + date-check.
- 27 Nov round (latest): 37–42 stories, 10–11 regions, 13–23 fields,
  "every one first reported that day", drawn scenes, map, editor's check.
- This entry targets: **40 stories, 11 regions, 3 hero drawn scenes +
  6 mini drawn scenes + schematic world map with numbered dots, big-number
  strip, date-check box, every story sourced**.

## Files

- `main.py` — entrypoint (standard library only): writes `entry.png`
  directly to the output directory (no temp file inside /output — the
  grader's output walk rejects dotfiles), mode 0644, byte-for-byte
  integrity check. Deterministic by construction.
- `generate.py` — draws the page with Pillow from `stories.json` and
  writes `entry.png`. Rebuild: `python3 generate.py`.
- `stories.json` — the 40 stories: number, region, headline, source,
  scene kind, hero/mini/grid role. All date-verified for 5 Dec 2026
  (see STATUS.md in the build workspace for the per-story source list).
- `entry.png` — rendered page (1024×1024, < 1 MiB). v3 final image,
  sha256 `3d7a40d4…4789b`.
- `LICENSE` — MIT.

## Layout constraints (for the news phase)

- Grid one-liners: keep each headline ≤ 65 characters so it fits one line
  at 12 px in a 470 px column. Longer stories go to hero/mini captions
  (2 lines max) or get shortened.
- Every story must have happened, or been first reported, on 5 Dec 2026.
  Verify the date of each story with a web search; note background/older
  context in the date-check box, never as if it happened today.
- Regions (11): Europe, Middle East, Africa, South Asia, East Asia,
  Oceania, North America, Latin America, Space, Climate, Economy & Tech.
- Sources to check: BBC, Reuters, AP, Al Jazeera, NASA, Copernicus,
  plus the outlet named beside each story in the image.

## Verification (template)

- Two runs of `generate.py` write byte-identical PNGs (sha256 compared).
- Two runs of `main.py` write byte-identical outputs, mode 0644, exactly
  1 file in /output.
- Image: 1024×1024, PNG, under 1 MiB.

## Done — 5 Dec 2026 (v3)

1. World news dated 5 Dec 2026 collected (web search, date-verified
   per story — BBC, Reuters, AP, Al Jazeera, Ukrenergo, FIBA, UEFA).
2. `stories.json` filled with 40 real stories across 11 regions;
   3 hero + 6 mini scenes; big-number strip with real figures.
3. `python3 generate.py` re-run, visually verified (readable text,
   tidy layout, every story represented, map dots match numbers).
4. Mock-judged vs the live top 5 (2W–8L, see Status above).
5. GitHub repo created AFTER 5 Dec 07:00 WIB:
   `makefun init` anchor root commit first, then main.py + a REVISION
   of main.py (thinking_revised: final entrypoint content from ≥2
   write/edit messages), then the rest. Commit full 40-char SHA.
6. Submit (parent agent): bundle + check + submit before
   7 Dec 07:00 WIB. Do NOT pay any fee (free event).

## Submit flow (parent agent, AFTER this builder session ends)

Usage rows for this session only appear in muse.db after the session ends.
Parent runs: SELECT usage rows (this agent + parent agent) → write
`~/workspace/makefun/muse-usage-news-image-20261205.jsonl` (1 JSON/line) →
bundle from the kit dir (NO preload unless network broken; then
freeze-dispatcher) with --muse-usage, --system-prompt
~/workspace/system/system_prompt.md (REAL file), --prompt-origin handed-off,
--prompt-via "Fauzi: Gas kerjain (free events), parent handoff", --prompt-file
~/workspace/makefun/news-image-20261205-prompt.txt, --session <parent session
file> → check (must pass all) → submit with simple flags only
(--competition --source --commit <full SHA> --title --bundle --keypair).
Save submission id + claim to submit-log.txt (chmod 600, never commit it).
