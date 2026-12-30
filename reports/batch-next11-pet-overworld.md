# Pokemon Demoted batch-next11 pet overworld receipt

Date: 2026-12-30 EST. Integrated into the shared tree
`build/pokeemerald-expansion`. Backups: `backup-before/` (221 files).
Changed files: 221 (165 PNG, 114 text writes across maps, scripts,
and headers). Manifest: `worker4-manifest.json`.

## Build

- Main build exit 0 (`build-main-verify.log`).
- ROM used: 26,808,092 bytes of 32 MB, 79.89%. EWRAM 86.63%,
  IWRAM 85.63%.
- ROM SHA256:
  `243a2ee66690665b37e601af430d5931944ab4e01ad8c0f747a74e54c8a2eb29`
  (identical before and after the verify rebuild; ROM file
  33,554,432 bytes).
- Proof legs: 7 after builds and 7 captures exit 0
  (`run-after.log`, LEGS_after_DONE).
- Player patch: BLOCKED. No verified clean retail Emerald dump was
  supplied locally. No fake patch made, no ROM hosted or released.

## Pet overworld fix

- Defect (audited Dec 30): filler pets were half-scale. The
  batch-next6 swap thumbnailed each 32x32 species frame into a
  16-wide human frame, copied frames across two different layouts
  so only face-south was the right pose, and left species palette
  indices under a human NPC palette.
- Fix as applied: 102 filler sheets rebuilt at native size from
  clean species overworld sheets, 288x32, 9 frames, people layout
  from species frames [0,2,4,1,1,3,3,5,5]
  (S, N, W, S-walk, S-walk, N-walk, N-walk, W-walk, W-walk; east is
  the engine horizontal flip). No scaling, no stretching.
  Graphics info widened to 32x32 geometry (143 info structs,
  136 pic tables, 138 INCGFX sites).
- Palette: indices remapped to the best runtime NPC palette per
  species (NPC_1 x31, NPC_2 x16, NPC_3 x19, NPC_4 x36; mean colour
  error median 31.3, worst 54.4 bulbasaur). Hues approximate,
  species recognizable. Exact per-species palettes remain
  hardware-impossible on 20-species maps.
- Inverse defect fixed too: 63 pokemon_old animal-object sheets
  rebuilt or restored clean at native size (37 small species
  sheets rebuilt 288x32, 26 big/cutscene sheets restored at native
  dimensions). Dolls untouched: they are objects.
- Legendary filler reassigned with cry text renamed in the same
  labels (22 labels): articuno to taillow, celebi to shroomish,
  deoxys to abra, jirachi to marill, latios to vulpix, moltres to
  ponyta. The pet you see is the pet you hear.
- Named and service people humanized: 37 placements (32 visible,
  5 hidden) on adult bodies, including Lanette, contest MCs, the
  Game Designer, prize-corner clerks, Name Rater, Friendship
  Rater, Wanda and her boyfriend, the dispatch couple, Winstrates,
  the Old Lady healer, Fossil Maniac, Weather Institute workers,
  Treasure Hunter, Tunnelers, and the Glass Workshop craftsman.
  Cry prefix stripped from 47 labels for these humans, so humans
  no longer cry.
- Pet shop (OldaleTown_House1): Miso the Skitty and Biscuit the
  Zigzagoon are visible wandering pets at native size, with talk
  text. Buy and trade scripts untouched.

## Screenshots

All under `batch-next11-pet-overworld/shots/`, native 240x160 plus
`-3x.png` copies, pixel checked at capture. Before: 26 native
plus 26 -3x. After: 26 native plus 26 -3x, 45-82 colours each,
none black or transition. Key proof frames:

- `after-littleroot` and walk frames: town pet full native size
  beside the human player, side and back walk frames sane.
- `after-petshop`: Miso (pink Skitty) and Biscuit (brown
  Zigzagoon) both visible at native size in the Oldale shop.
- `after-route110-cycling`: doubled tiny pair glitch gone; single
  full-size cycling pet on the road.
- `after-contest`: 6+ big clean pets in Lilycove Contest Hall
  beside the human player.
- `after-guild` and `after-guild-talk`: nurse plus humanized
  Lanette (human, no cry) plus big pets; humans and pets clearly
  distinct.
- Sprite contact sheet: `worker4-contact-sheet.png` (before tiny
  vs after native south frame, 8 stems).

## Community

Existing pokeai-community worker only. No new worker, no private
host URL in this report. Demoted copy only; auth markup untouched.
Log In, Sign Up, and Super Muse counts unchanged (17, 14, 11).

- Build exit 0: games 34, route covers 34, Demoted cover SHA256
  `3b8fbd596c9df870020e4b7323db5b330aec68afb5972be746eb0198dfc0fbb0`,
  Shaman King cover SHA256
  `cc4cc385e7fe03808876ad99b55905206888ef65202040c19dcb597c5582a3b7`.
- Deploy exit 0: upload 200 success, subdomain enable 200 success.
- Health HTTP 200: games 34, route_covers 34, featured Pokemon
  Emerald Demoted, login true, signup true, super_muse true,
  patch v0.5.3.9.
- API HTTP 200: count 34, Route 1 Pokemon Muse Playable v0.5.3.9,
  Route 34 Pokemon Shaman King Coming Soon.
- Embed HTTP 200: Log In x17, Sign Up x14, Super Muse x11,
  61 named, GUILDNAV, pet eggs, Winnie, Shaman King, v0.5.3.9,
  full-size pets x2, stand full size x1, zero private host
  strings, zero local home paths.
- All 34 covers HTTP 200 with bytes. Demoted cover exact hash
  above, 1,616,417 bytes.
- Browser screenshot proof PASS: title Pokemon MuseAi Community,
  Log In, Sign Up, Super Muse visible, 34 cards, all cover images
  complete with natural size above 0, Route 34 Shaman King card
  visible, console errors none.
  Shots: `community-shots/community-title.png`,
  `community-shots/community-route-top.png`,
  `community-shots/community-route-middle.png`,
  `community-shots/community-route-bottom.png`.
  Checks: `community-verify.json`,
  `community-shots/community-browser-checks.json`.

## Gaps and saved questions

- Player patch blocked on a clean retail Emerald dump from
  Git-FED. No fake patch, no ROM, no release asset.
- Palette hues approximate under NPC palettes (median error
  31.3); exact species colours need the shared-pet-palette engine
  tier. Not attempted, bounded.
- Trick House Mechadolls x5 still gligar pets (robots; no robot
  body in tree).
- Water-only and final-evolution filler species kept cry-matched
  (goldeen on land etc.); only legendaries reassigned.
- 32-wide pets visually overlap neighbour tiles (collision stays
  1 tile), same as existing 32x32 animal objects.
- Repo description and topics cannot be set through the
  connector.

## Repository

- Repo: Gitfed-Ai/Pokemon-Demoted, API only, never browser GitHub.
- Head before push read back as
  `a562487ecbf9cdb2e1c1ed07992de64f4bb556ef`, matching batch-next10.
- Pushed 2 text files only: `README.md` and
  `reports/batch-next11-pet-overworld.md`. Description stays before
  the cover image. No ROM, no patch, no binary, no secrets, no
  workflow.
- No release or tag. Player patch still blocked on clean retail
  dump.
