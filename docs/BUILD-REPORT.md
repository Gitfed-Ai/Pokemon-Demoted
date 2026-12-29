# Pokemon Emerald Demoted, easiest-batch build report

Date: Dec 28, 2026 (EST). Approval: Git-FED "Go ahead despite the warning" 21:12 EST, after plain-words explanation of the execution-risk warning on the cloned pokeemerald-expansion tree. Advanced expansion base per his "a bit more advanced" call. Local proof only, patch-only, never hosted/posted/uploaded, no repos/accounts.

## Evidence

- Install: exit 0. binutils-arm-none-eabi 2.42, gcc-arm-none-eabi 13.2.1 (15:13.2.rel1-2), libnewlib-arm-none-eabi 4.4.0. apt index fetch warnings (mirror connection failed), old indexes used, install still succeeded.
- Clean build: `make -j4` exit 0, tree clean (git status 0 lines) before. ROM 33,554,432 bytes, sha256 20772443f2135a20cf159075c406ebd625019efee38379e75e326734cb7c3d54. Log: clean-build.log. Copy: clean-expansion.gba (local only).
- Scripts applied, all exit 0, in conflict-safe order found by worker verification:
  1. apply-opening.py: 30 edits, 6 files.
  2. apply-text-relabels.py: counts patched for opening-first (CENTER 25 to 23, dialogue TRAINER 726 to 724, Trainers 2 to 3), dry run exit 0, apply wrote 27 files.
  3. apply-move-names.py: 34 renamed, 17 kept. WARNING verbatim: `COLLISION: MOVE_HYDRO_PUMP -> 'Hydro Cannon' duplicates existing MOVE_HYDRO_CANNON`. Accepted for now per instructions, flagged: two moves display as Hydro Cannon until a rename pass.
  4. apply-starter-sprites.py --apply --recolor --patch-species-coords: exit 0, 59 PNGs + 36 palettes + coords patch.
- Files changed in tree: 130 (git status --porcelain count after applies; includes untracked gen_3_families.h.pre-sprite-apply).
- Edited build attempt 1: exit 2, `src/starter_choose.c:128:5: error: braces around scalar initializer [-Werror]` (_() macro in pointer array). Fixed by coordinator: 9 entries changed to COMPOUND_STRING(...).
- Edited build attempt 2: `make -j4` exit 0. ROM 33,554,432 bytes, sha256 193e64c29b0af30fe15397ce04a22ce1bf5231ba19e7187c4ee4fb01dc33a566. Log: edited-build2.log.
- Patch: pokemon-emerald-demoted-proof.bps, 801,788 bytes, Flips BPS clean-expansion to edited. Round trip verified: applied patch sha256 equals edited ROM sha256, cmp identical. This is an internal proof patch (base is clean expansion build); player patch against retail Emerald would be large and needs a locally supplied clean dump, per worker 4.
- Screenshots (mGBA F12 core, 240x160, pixel-checked):
  - screenshots/emerald-title-01.png: 99.98% non-black. Visual read: Game Freak intro screen (title timing probe landed early, not the title logo).
  - screenshots/emerald-title-02-menu.png: 98.84% non-black.
  - screenshots/emerald-opening-01..08-birch.png: exit 0, non-black 96.35/100/20/56.86x5%. Visual read: NEW GAME/OPTION menu, Birch "Hi! Sorry to keep you waiting!", and emerald-opening-08-birch.png "Everyone calls me the guild registrar. Paperwork, mostly." Opening text is live in game.
  - Starter choice / battle sprite screenshots: not yet captured (starter leg needs Route 101 savestate checkpoint per screenshot plan).

## Workers (5)

1. Install/clean build worker halted on the execution-risk notice (forwarded approval insufficient for it); coordinator performed install + builds directly under Git-FED's direct approval in transcript.
2. Script verification: found opening/relabels count conflict, gave conflict-safe order and exact commands. Followed.
3. Screenshot prep: verified mGBA route, wrote screenshots/screenshot_emerald.py + SCREENSHOT-PLAN.md, --check PASS. Used for captures above.
4. Patch feasibility: Flips v198 present, BPS verdict, proof vs player patch analysis. Followed.
5. QA: BUILD-QA.md checklist (279 lines).

## Open items

- Hydro Cannon duplicate rename decision.
- Title logo screenshot timing; starter-choice and first-battle people-sprite screenshots.
- Long class name clipping check (Necromancer/Dragon Knight type boxes, STRENGTH/AGILITY summary, PYROMANCER starter label).
- Wally catch-tutorial mechanics still run under invitation text; dialogue TRAINER 1,139 occurrences untouched pending reflow; icons placeholder; shiny palettes equal normal.
- Player-facing patch route decision (retail base, large BPS) if/when distribution is ordered. Nothing hosted/posted/uploaded.
