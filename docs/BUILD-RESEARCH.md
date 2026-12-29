# 🔬 Pokemon Emerald Demoted: Build Research

Research worker 2, Dec 28, 2026. Screenshot proof route on this VM plus where each relabel target lives in pokeemerald / pokeemerald-expansion source.

Verification labels used below:

- ✅ VERIFIED LOCAL: checked on this VM Dec 28, 2026.
- 🌐 VERIFIED WEB: confirmed in search results Dec 28, 2026, source named.
- ⚠️ VERIFY ON CLONE: standard pokeemerald layout, not yet checked against a populated local clone. At research time `~/workspace/pokemon-emerald-demoted/build/pokeemerald-expansion/` existed as an empty git repo with remote `https://github.com/rh-hideout/pokeemerald-expansion.git` and no commits checked out, so no expansion file below could be grepped locally yet. First build step: after clone completes, grep every ⚠️ path before editing it.

## 📸 Emulator Screenshot Proof Route

### ✅ What is on this VM

- No system mGBA: `which mgba` finds nothing, nothing in `/usr/bin` or `/usr/local/bin`, no dpkg package. Do not call bare `mgba`.
- Working mGBA 0.10.5 SDL build, extracted, not installed:
  - Binary: `~/workspace/pokemon-oak-crazy/tools/mgba-extracted/usr/bin/mgba`
  - Also `mgba-qt` beside it in the same folder. The proven proof route uses the SDL `mgba`, not Qt.
  - Source archives kept beside it: `mGBA-0.10.5-ubuntu64-noble.tar.xz` and `mGBA-0.10.5-appimage-x64.appimage` in `~/workspace/pokemon-oak-crazy/tools/`.
  - The binary does NOT run bare: direct `--help` fails with `libmgba.so.0.10: cannot open shared object file`. It only runs with the `LD_LIBRARY_PATH` environment in the proof script below.
- Python with python-xlib and PIL: `~/workspace/pokemon-oak-crazy/tools/pyboy-venv/bin/python` ✅ imports `Xlib` and `PIL` cleanly. System python3 (3.12.3) does not have python-xlib.
- Xvfb: `/usr/bin/Xvfb` ✅ present.
- Proven script: `~/workspace/pokemon-all-text/proof/screenshot_firered.py` ✅ exists, read in full.
- Proven method doc: `~/workspace/pokemon-all-text/proof/SCREENSHOT-METHOD.md` ✅ exists, status FIXED 2026-12-24, with 5 real 240x160 proof PNGs beside it (`crazy-oak-intro-01.png` to `05.png`), pixel-checked 99.50% non-black.

### ✅ The core lesson: F12, never x11grab

- The mGBA SDL window viewport renders black under Xvfb on this VM. x11grab captures that black viewport. That is what produced the all-black Dec 15 captures.
- mGBA's built-in F12 screenshot (`mCoreTakeScreenshot`) writes the real 240x160 core framebuffer directly to PNG, bypassing the broken GL/SDL presentation path. F12 is the only proof capture.
- There is no live view to watch. Navigation is blind key timing, so screenshot-check after every leg. One intermediate capture in FireRed testing was a legitimately all-black transition frame, so every shot gets a pixel check plus a visual read. A black frame is not automatically a failure and not automatically a pass.
- Text must finish typing before F12 or the box is captured mid-sentence. The FireRed script waits 6s per dialogue box.
- Screenshots are native 240x160. Upscale nearest-neighbor only, never smooth.

### ✅ Exact proven environment

From `screenshot_firered.py`, copy this environment for Emerald, change only the ROM path, key sequence, and output names:

```bash
~/workspace/pokemon-oak-crazy/tools/pyboy-venv/bin/python <script>.py
```

Script internals that must carry over:

1. Xvfb on display `:98`, `1024x768x24`.
2. Launch `mgba-extracted/usr/bin/mgba --scale 3 -C screenshotPath=<scratch screens dir> -C logToStdout=1 <rom>`.
3. Environment:
   - `DISPLAY=:98`
   - `LD_LIBRARY_PATH=~/workspace/pokemon-oak-crazy/tools/stub2:.../egl-extracted/usr/lib/x86_64-linux-gnu:.../mgba-extracted/usr/lib:.../squashfs-root/usr/lib`
   - `__EGL_VENDOR_LIBRARY_DIRS=.../egl-extracted/usr/share/glvnd/egl_vendor.d`
   - `LIBGL_ALWAYS_SOFTWARE=1`, `SDL_RENDER_DRIVER=software`, `SDL_AUDIODRIVER=dummy`
   - Scratch `HOME` under the work folder so mGBA config and logs stay contained. Log line `Status: Screenshot saved` confirms each capture.
4. Find the largest window (720x480 at scale 3), set input focus, send keys with XTest fake input.
5. Key mapping used: `Return` = Start, `x` = A button, `F12` = core screenshot. ⚠️ VERIFY ON CLONE / first Emerald run: B, D-pad, L, R key names in this SDL build's default config before writing a long navigation sequence. Check the scratch HOME config mGBA writes on first launch.
6. `shot(name)`: snapshot the screens dir, press F12, wait 1.5s, assert exactly 1 new PNG, copy it to the proof folder under the final name.
7. Kill mGBA with SIGTERM, terminate Xvfb, in a `finally` block.
8. FireRed runtime was about 78 seconds for boot plus 5 dialogue shots. Budget similar per Emerald sequence.

### 🎯 Emerald proof sequences to build first

Blind timing needs its own sequence per screen. Suggested order, easiest first, matching the concept build order:

1. Title screen, then Birch intro dialogue boxes. Proves title treatment plus Birch registrar text. Emerald new game flow differs from FireRed: gender choice, name entry, truck, Littleroot, rival house, Route 101 bag, starter choice, Zigzagoon battle, lab. Each leg gets its own shot and check, do not chain the whole opening blind in one run until each leg is proven.
2. Starter choice screen (`src/starter_choose.c`, below). Proves class choice framing and starter people sprites.
3. Party screen and summary screen. Proves class names, stat labels Strength / Armor / Mind / Will / Agility, people party icons.
4. First battle, Route 101 Zigzagoon or rival Route 103. Proves trainer front/back sprites, no ball send-out, move skill names, type/class name in battle UI.
5. Oldale Pokemon Center interior plus nurse dialogue. Proves guild hall relabel.
6. Wally scene, Petalburg Gym to Route 102. Proves invitation tutorial dialogue. This is a long blind walk; a savestate checkpoint before Petalburg Gym will save repeated runs.

Savestates: mGBA SDL supports save/load state hotkeys. ⚠️ VERIFY the exact hotkeys in this build's config on first run, then checkpoint before each long sequence so a mistimed press costs one leg, not the whole opening.

### 🌐 Alternative: mGBA Lua scripting

- mGBA 0.10+ has built-in Lua scripting: `emu:screenshot(path)`, `emu:addKey` / `emu:clearKey`, `callbacks:add("frame", ...)`, memory read/write, save state slots. Source: mgba.io scripting docs, https://mgba.io/docs/scripting.html
- Frame-exact input plus screenshot would beat blind wall-clock key timing, and memory reads could assert game state instead of trusting pixels alone.
- Catch: scripting loads through the Qt frontend Tools menu in normal builds; a `--script` command-line option exists only in some builds. Our proven binary is the SDL build, and the Qt binary beside it is unproven on this VM under Xvfb. There is also no true headless mode; Xvfb is still required.
- Recommendation: ship proof on the proven SDL + XTest + F12 route first. Treat Lua via mgba-qt as an upgrade experiment only after the first Emerald screenshots exist. Do not block Phase 0 on it.

## 🗂️ Where Everything Lives in Source

Base assumed: rh-hideout `pokeemerald-expansion` (built on pret `pokeemerald`). Expansion moved several tables versus vanilla pret, and the moves below are the ones that matter. Where vanilla and expansion differ, both are named.

### 🏷️ Type names, becomes the 18 class names

- 🌐 Expansion: `src/data/types_info.h`, table `gTypesInfo`, each entry has a `.name` field. Type Info refactor in 1.9.0 moved this out of `src/battle_main.c` and added the file; `gTypeEffectivenessTable` lives there too. Sources: expansion 1.9.0 changelog, https://rh-hideout.github.io/pokeemerald-expansion/changelogs/1.9.x/1.9.0.html and PR #5872 notes on `gTypesInfo`.
- 🌐 Vanilla pret: `gTypeNames[NUMBER_OF_MON_TYPES][TYPE_NAME_LENGTH + 1]` in `src/battle_main.c`. Source: pret wiki Adding a Pokemon Type tutorial. Do not edit this location in expansion; it is gone.
- 🌐 Type constants: `include/constants/pokemon.h` in vanilla (`TYPE_NORMAL 0` ... `TYPE_DARK 17`, Fairy added by expansion). ⚠️ VERIFY ON CLONE whether expansion keeps them there or in `include/constants/battle.h` / `types.h` in the cloned version.
- 🌐 Name length: expansion 1.9.0 supports 8-character type names with auto-shrinking fonts (`FONT_NARROWER` etc). Class names Warrior, Brawler, Dragoon, Alchemist, Geomancer, Juggernaut, Ranger, Necromancer, Knight, Pyromancer, Cleric, Druid, Stormblade, Psion, Cryomancer, Dragon Knight, Assassin, Enchanter: several exceed 8 characters (Necromancer 11, Dragon Knight 13 with space, Stormblade 10, Pyromancer 10, Geomancer 9, Juggernaut 10, Alchemist 9, Enchanter 9). ⚠️ VERIFY ON CLONE the actual name field width and every UI that prints it (summary, battle, Pokedex search, move info). This is a real Phase 1 risk: either the field and buffers grow, or long class names get short display forms in tight UI. Decide before the relabel pass, not after screenshots show truncation.
- ⚠️ Type icons are separate graphics, 32x16 PNGs per type (🌐 pret wiki), under `graphics/types/` in vanilla layout. Relabeling text does not relabel icons; class icons or recolored type icons are their own asset task. Expansion also has `src/type_icons.c` for battle healthbox icons 🌐.

### 📊 Stat names, becomes Strength / Armor / Mind / Will / Agility

Stat labels are scattered, there is no single table. Local analog checked in the pokefirered decomp on this VM ✅, same pret family layout, Emerald paths ⚠️ VERIFY ON CLONE:

- Battle stat-change messages: `gStatNamesTable` and a second table `sStatNamesTable2` in `src/battle_message.c`, with short forms like `SP. ATK`. ✅ in pokefirered, ⚠️ same file expected in pokeemerald.
- Level-up screen labels: `gText_LevelUp_SpAtk` etc in `src/strings.c`. ✅ pokefirered.
- Item effect labels: `gText_ItemEffect_SpAtk` etc in `src/strings.c`. ✅ pokefirered.
- Summary screen stat labels: ⚠️ `src/pokemon_summary_screen.c` in pokeemerald layout, labels drawn as text strings in that file. Grep `ATTACK`, `DEFENSE`, `SP. ATK`, `SPEED` across `src/` on the clone and list every hit before editing; move descriptions and item descriptions also mention stat names in prose (`src/data/moves_info.h` descriptions in expansion, item descriptions in `src/data/items.h` or items JSON depending on version).
- Nature stat up/down display uses the same label sets; expansion unified nature data into `gNaturesInfo` in `src/pokemon.c` 🌐 1.9.0 changelog. Temperament rename touches that table's name fields.
- Width warning: summary screen columns are tight. Strength, Agility fit where ATTACK, SPEED sat; Armor is shorter than DEFENSE; Mind and Will are shorter than SP. ATK / SP. DEF. Low risk, still screenshot the summary screen as proof.

### 🏥 Pokemon Center text, becomes guild hall

- ⚠️ Nurse heal dialogue and Center scripts: shared script in `data/scripts/pokemon_center.inc` in vanilla pokeemerald layout (the nurse event every Center map calls), with text labels in the same file or `data/text/` companions depending on version. Grep `Welcome to our` and `heal your` on the clone.
- ✅ Analog: `gText_PokemonCenter` = "POKéMON CENTER" in `src/strings.c` in pokefirered. Expect the same string constant in pokeemerald `src/strings.c` ⚠️. This feeds map name / quest-style displays, not the nurse dialogue.
- ⚠️ Per-map Center NPC dialogue lives in each `data/maps/<Town>_PokemonCenter_1F/scripts.inc` (Oldale, Petalburg, Rustboro first). The building sign and exterior are tileset graphics, not text: guild hall signage is a tileset edit, separate from dialogue relabel.
- PC storage text (Someone's PC, roster) ⚠️: `src/pokemon_storage_system.c` plus `data/text/` storage strings. Roster relabel touches both.

### 🧑‍🤝‍🧑 Trainer and catch text, becomes guild member and invite

- ⚠️ Battle trainer intro / defeat text plumbing: `src/battle_message.c` string table (battle messages by ID), with the actual strings in `src/data/battle_message.c` in expansion layout 🌐 move tutorial confirms battle message strings live there. Grep `TRAINER`, `sent out`, `Go!` there.
- ⚠️ Catch sequence text: `src/battle_controller_player.c` and ball throw / catch code in `src/battle_script_commands.c`, strings via the same battle message table: "Gotcha!", "was caught!", nickname prompt, Pokedex registration text. In Demoted, catching is removed, so these strings should become unreachable or be repurposed for invitation success. Decide per string: delete path, or reuse for recruit join fanfare.
- ⚠️ Overworld trainer sight / challenge text: per-trainer in `data/maps/*/scripts.inc`, plus trainer class names in `src/data/trainers.h` (expansion 1.9+ also has `src/data/trainers.party` 🌐). Trainer class rename (Youngster, Lass, etc to guild ranks/roles) is that table.
- ⚠️ "Trainer Card" and menu labels: `src/start_menu.c`, `src/trainer_card.c`, `src/strings.c`. Grep `TRAINER` across `src/` and `data/text/` on the clone for the full list; expect dozens of hits in NPC dialogue across map scripts. A scripted find/replace pass with a reviewed exception list beats hand editing, but every replacement class (Trainer to guild member, catch to invite, Pokemon Center to guild hall) needs its own review because grammar breaks: "a TRAINER" to "a guild member" works, "TRAINERs" plural and possessives need care.

### ⚔️ Move names, becomes RPG skill names

- 🌐 Expansion: `src/data/moves_info.h`, table `gMovesInfo`. Since 1.8.0 move names, descriptions, and contest data all live in this one table; `GetMoveName` reads it. Sources: 1.8.0 changelog https://rh-hideout.github.io/pokeemerald-expansion/changelogs/1.8.x/1.8.0.html and DeepWiki move data page naming `src/data/moves_info.h`.
- 🌐 Vanilla pret: names in `gMoveNames` (`src/data/text/move_names.h` layout), data in `src/data/battle_moves.h`. Do not use these paths in expansion.
- 🌐 Expansion supports 16-character move names with auto-shrinking fonts (1.9.0). RPG names in the Ember Sigil / Tidal Crossing pattern fit.
- Move constants: `include/constants/moves.h` 🌐. Renaming display names does not rename constants; keep `MOVE_EMBER` etc so learnsets, TMs, and scripts stay untouched. Only `.name` and `.description` strings change in Phase 1.
- ⚠️ TM/HM item names and descriptions that quote move names: item data table, grep the old move name after each rename batch.

### 🎓 Birch intro dialogue

- 🌐 `data/text/birch_speech.inc`, first label `gText_Birch_Welcome`: "Hi! Sorry to keep you waiting! Welcome to the world of POKéMON! My name is BIRCH. But everyone calls me the POKéMON PROFESSOR." Source: sunbro.dev romhack tutorial quoting the file, https://sunbro.dev/posts/2020-05-08-making-a-simple-romhack/
- 🌐 The speech sequence itself (gender choice, naming, send-off) is scripted in `data/scripts/new_game.inc`. Source: DeepWiki title/intro page listing `data/scripts/new_game.inc` and `src/starter_choose.c`.
- ⚠️ Birch's sprite on the intro backdrop is intro graphics, not a map object event. Registrar outfit swap is an intro graphics edit, separate from text.
- Text format: `.string "...\p"` paragraph break waits for A, `\n` line break 🌐 same tutorial. Keep line lengths inside the box; screenshot each box.

### 🌱 Starter choice

- 🌐 Screen code: `src/starter_choose.c`, main callback `CB2_StarterChoose`, species array `sStarterMon` (Treecko, Torchic, Mudkip), input in `Task_HandleStarterChooseInput`, confirm prompt in `Task_AskConfirmStarter`. Source: DeepWiki title/intro page.
- 🌐 Trigger: Route 101 bag event. Map script `data/maps/Route101/scripts.inc` ⚠️ path from DeepWiki file list 🌐, Birch chased by Zigzagoon in Emerald, player interacts with bag, special `ChooseStarter` runs the screen, then the Zigzagoon battle.
- 🌐 Lab handover: `data/maps/LittlerootTown_ProfessorBirchsLab/scripts.inc`, `VAR_BIRCH_LAB_STATE` 2 = chose starter, 3 = received starter in lab; comment in source confirms starter is technically given on Route 101 by `special ChooseStarter`, lab scene is ownership plus nickname. Source: raw scripts.inc in search results.
- Demoted framing: starter choice is class choice (Druid / Pyromancer / Cleric templates). The three species slots stay; display names, sprites, and dialogue change. `sStarterMon` only changes if different template species are picked.

### 🧒 Wally scene

- Scene flow 🌐: Petalburg Gym, Norman lends Wally a Zigzagoon, player escorts him to Route 102, scripted wild Ralts encounter, Wally catches it, return to Gym. Sources: walkthroughs in search results.
- ⚠️ Script locations to grep on clone: `data/maps/PetalburgCity_Gym/scripts.inc` (Norman + Wally dialogue, lend Zigzagoon, return), `data/maps/Route102/scripts.inc` (escort trigger), and the tutorial battle setup, which in vanilla is a special battle type (`BATTLE_TYPE_WALLY_TUTORIAL` style flag) with scripted AI in battle code. Grep `Wally` and `WALLY` across `data/maps/` and `src/` for the exact set.
- Demoted framing: invitation tutorial. Wally invites his first recruit instead of catching Ralts; the scripted battle becomes a scripted duel / invitation demonstration. The catch animation and ball throw in that tutorial are the hard part, dialogue is easy. Phase 3 item, not Phase 1.

### 🐾 Species graphics and cries: Treecko, Torchic, Mudkip lines

Lines: Treecko / Grovyle / Sceptile (plus Mega Sceptile in expansion), Torchic / Combusken / Blaziken (plus Mega Blaziken), Mudkip / Marshtomp / Swampert (plus Mega Swampert).

- 🌐 Graphics folders: `graphics/pokemon/<species>/` per species, containing `front.png` / `anim_front.png`, `back.png`, `icon.png`, `footprint.png`, `normal.pal`, `shiny.pal`. Indexed color, 15 colors plus transparency for front/back; icon uses shared icon palettes (expansion has 6 icon palettes vs vanilla 3). Sources: expansion new Pokemon tutorials https://rh-hideout.github.io/pokeemerald-expansion/tutorials/how_to_new_pokemon_1_6_0.html and DeepWiki graphics page.
- 🌐 Registration: extern declarations in `include/graphics.h` (`gMonFrontPic_Treecko`, `gMonBackPic_Treecko`, `gMonIcon_Treecko`, palettes), INCBIN definitions in `src/data/graphics/pokemon.h` pointing at `graphics/pokemon/treecko/front.4bpp.lz` etc. Build converts PNG to 4bpp; edit the PNG, never the .4bpp.
- 🌐 Species wiring: `gSpeciesInfo` entries, Gen 3 families in `src/data/pokemon/species_info/gen_3_families.h` in current expansion layout. Treecko entry confirmed in search results: `.frontPic = gMonFrontPic_Treecko`, `.backPic = gMonBackPic_Treecko`, `.iconSprite = gMonIcon_Treecko`, `.iconPalIndex = 1`, `.palette` / `.shinyPalette`, `.frontAnimFrames`, `.frontAnimId = ANIM_V_SQUISH_AND_BOUNCE`, `.backAnimId`, `.cryId = CRY_TREECKO`, plus overworld follower pic table and palettes. Source: raw gen_3_families.h in search results.
- 🌐 Still front pics and `src/anim_mon_front_pics.c` were removed in expansion; front animation is the `frontAnimFrames` / `frontAnimId` fields on the species entry. Removing idle animation for people = single frame anim or `ANIM` none equivalent ⚠️ VERIFY exact constant on clone.
- Trainer sprite swap target: replacing a person template's front/back pic means pointing `.frontPic` / `.backPic` at trainer graphics or replacing the PNGs in the species folder. ⚠️ Trainer battle sprites live in `graphics/trainers/front_pics/` and `graphics/trainers/back_pics/` in vanilla layout, registered in `src/data/graphics/trainers.h` ⚠️ VERIFY ON CLONE. Sizes differ: Pokemon front pics are 64x64 canvas with coords size in the species entry; trainer pics have their own coords. Expect `.frontPicSize`, `.frontPicYOffset`, `.backPicSize`, `.backPicYOffset` tuning per starter, proven by battle screenshots.
- Party icons: `icon.png` 32x32, two-frame flip in `src/pokemon_icon.c` 🌐. People icons replace these PNGs; icon palette index may need changing to match clothing colors.
- 🌐 Cries: `.cryId = CRY_TREECKO` on the species entry; cry constants in `include/constants/cries.h`; cry table `gCryTable` built by the `cry` macro in `sound/cry_tables.inc`; samples are DirectSound data under `sound/direct_sound_samples/` with `sound/direct_sound_data.inc`. Sources: DeepWiki audio page and gen_3_families.h raw. Removing cries for people: point `.cryId` at a silent/none cry if one exists ⚠️ VERIFY, or replace the sample; do not delete table entries other species index into.
- ⚠️ Overworld follower sprites: species entry carries an `OVERWORLD(...)` block with pic table and palettes 🌐 seen in Treecko entry. If pets follow and people do not use species overworld sprites, these stay animal-side; person overworld sprites are object event graphics in `graphics/object_events/`.

## ⚠️ Risks and First Checks on the Clone

1. Clone was empty at research time. First action: confirm clone finished, record expansion version / commit, then grep every ⚠️ path in this file and correct the file. Version matters: 1.8 moved moves, 1.9 moved types and natures, later versions may move more.
2. Class name length vs 8-character type name support. Longest names will truncate or overflow somewhere. Screenshot summary, battle, and Pokedex type displays with Necromancer and Dragon Knight before committing the full relabel.
3. Stat labels are scattered across at least 4 files plus prose in move/item descriptions. Grep list first, edit second, screenshot summary plus level-up plus battle stat-change message as proof.
4. Blind navigation: Emerald opening is long. Prove each leg with a shot before chaining, add savestate checkpoints, verify B / D-pad key names in the SDL config on first launch.
5. No ROM handling in this research. Proof scripts run against the built ROM from the decomp build; internal testing only, patch output is the deliverable, never a ROM.

## 🔗 Sources

- Local: `~/workspace/pokemon-all-text/proof/screenshot_firered.py`, `~/workspace/pokemon-all-text/proof/SCREENSHOT-METHOD.md`, `~/workspace/pokemon-emerald-demoted/CONCEPT.md`, pokefirered decomp analog greps, VM binary and venv checks Dec 28, 2026.
- https://github.com/rh-hideout/pokeemerald-expansion
- https://rh-hideout.github.io/pokeemerald-expansion/changelogs/1.9.x/1.9.0.html
- https://rh-hideout.github.io/pokeemerald-expansion/changelogs/1.8.x/1.8.0.html
- https://rh-hideout.github.io/pokeemerald-expansion/tutorials/how_to_new_pokemon_1_6_0.html
- https://sunbro.dev/posts/2020-05-08-making-a-simple-romhack/
- https://mgba.io/docs/scripting.html
