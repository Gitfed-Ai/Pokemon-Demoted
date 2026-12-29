# Pokemon Emerald Demoted: skill tree fix, cover title, story canon, Gen IV/V sprite pool

Git-FED Dec 29, 2026 orders 11:22-11:55 EST. Patch-only, nothing
posted/uploaded, no repos. Exact supplied cover used as reference only,
not regenerated: workspace/user/media_library/image/image-3b8fbd59.png

## Build
- Main tree make -j4 exit 0, ROM sha256
  87869500c556b4645ca9df7d4bdabe912d70aee345274884594fcacedda1c767
- Proof tree make -j4 exit 0, ROM sha256
  24cbba3257e7c28c05d7e6c25aee4d2382f620e0c9f1e00dafec2383d22ce0ca
- Logs build-main.log / build-proof.log in this folder. ARM toolchain
  had been wiped by a VM reboot; restored from the cached approved debs
  in batch-next3/toolchain-debs (binutils/gcc/libnewlib arm-none-eabi).

## 1. Skill tree words cut off: fixed
Cause, inspected in worker2-guild-04-tree-open-3x.png + src/skill_tree.c:
window inset 1 tile left a red-brown backdrop border, orange-on-white
option-menu palette, 8px narrow font at 10px line spacing, 80px columns
with long names/status running into each other, footer wider than screen.
Fix: full-width 30-tile window (no border), white-on-dark-navy palette,
one branch listed at a time in FONT_SMALL with branch tabs
(>OFFENSE< BURN UTILITY, Left/Right switches), full status labels
(EQUIPPED / not learned / OPEN, A to equip / locked N SP), two short
footer lines. Screenshot visually read, every word inside the screen,
no clipping: shots/skill-tree-final-3x.png (+ fix-05-tree-nav-3x.png).

## 2. Start/star upper right + red border: explained and fixed
The red "SEL New Game" pill top-right was the expansion QUICKSTART HUD
dev element (SELECT = quickstart new game), not a star. The supplied
cover shows the same SEL New Game bottom center in black, so it stays,
moved and recolored to match the cover: QUICKSTART_HUD_X center,
Y 140, black pill/white text, transparent background. PRESS START
banner removed (not on cover; SEL New Game is the prompt). Red border
on the skill screen was the inset window backdrop, removed above.

## 3. Cover title: Pokemon DEMOTED, two silhouettes, sunset
Title background redrawn (title_cover.py): male + female human
silhouettes under the DEMOTED banner, sunset gradient bands
(blue/teal/green/pink/orange) via rayquaza_and_clouds.pal, clouds kept.
87/256 tiles. Screenshot visually read, matches cover layout as close
as GBA allows: shots/title-cover-final-3x.png.
Community featured cover: not changed, no community surface was in this
task's scope/files; exact cover file is the reference above.

## 4. Story/dialogue canon
Saved in CONCEPT.md + HOME.md (Story canon Dec 29 11:36 EST): trainers
learned to steal Pokemon power, outlawed, over time Pokemon powerless
and humans power users; professors help people get their first teammate
because hiring one is expensive; rivals are other kids in town who hate
the protagonist, enemies and rivals.
Dialogue updated in main + proof trees:
- data/text/birch_speech.inc: Birch is PROF. BIRCH, helps hopefuls get
  teamed with a first teammate, hiring is expensive, nobody starts alone
  and broke; main speech tells steal/outlawed/powerless/power users;
  ready line: first teammate himself, no hiring fee.
- LittlerootTown_MaysHouse_2F May + Brendan first meetings: hostile town
  kids, "This is my town, I was here first", "we are rivals. Enemies",
  "Stay out of my way".
Screenshot proof: shots/birch-canon-final-3x.png ("powerless, and
humans became the power users"), final-birch-contact-2x.png (professor
first teammate / hiring expensive pages), final-speech-contact.png.
Rival dialogue is in build; no rival screenshot captured this run.

## 5. Gen IV + Gen V sprite pool
Inventory: gen4-sprites/GEN4-SPRITE-SOURCE.md
- Gen IV category: 210 files, mostly 80x80 DP/Pt/HGSS fronts, 16 backs,
  beta sprites, duo sprites flagged skip/split.
- Gen V category: 258 files, mostly 80x80 BW/B2W2 fronts, duo flagged.
- Usable rule + converter ready: gen4-sprites/convert_gen4.py trims,
  fits 62x62, bottom-centers 64x64, index 0 transparent, max 15 colors.
- FAILURE/GAP: direct downloads from Bulbagarden Archives are blocked
  from this VM by the site bot check (Cloudflare "Just a moment",
  curl exit 18). No Gen IV/V files downloaded or converted; not bypassed.
  Next: Git-FED supplies files or a working route, drop PNGs in
  gen4-sprites/raw/, run converter, contact sheet, assign bodies.
- Current pool contact sheet (180 trainer front pics already in tree):
  gen4-sprites/current-trainer-pool-contact.png

## Failures encountered and resolved
- Extracted toolchain missing newlib headers: restored approved debs.
- Charmap has no [ ] glyph: tabs use >OFFENSE<.
- Rival dialogue edit dropped two GettingReady labels: restored,
  link error cleared, builds exit 0 after.
- One capture run interrupted by service restart: rerun completed.
