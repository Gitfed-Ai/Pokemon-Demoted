# Pokemon Emerald Demoted rename + truck pass: screenshot report

Dec 29, 2026 EST. Internal testing only: nothing posted, uploaded, or
put in a repo. Method per SCREENSHOT-PLAN.md: fresh proof copies from the
rebuilt main tree, one documented RENAME-PROOF tweak per copy, mGBA F12
core screenshots (never x11grab), native 240x160, pixel-check non-black %
per shot, -3x nearest upscale as reading copy. Every PNG below was read
visually (key frames individually at -3x, full set on
shots/contact-sheet-all.png). Warp-reached screens prove that screen's
text/art, not normal-play reachability.

## ROM provenance

- Main ROM (title leg, no tweak):
  `build/pokeemerald-expansion/pokeemerald.gba`
  sha256 `ad07a41d8ce636ea2b51345076d543e88a99e46682ae0e67e099d1fd3fec9626`
  (matches coordinator handoff; differs from proof2-era 6861d746...).
  A pre-existing `pokeemerald.sav` sits beside the main ROM; title leg
  only, menu order irrelevant, left untouched.
- Proof copies: fresh rsync of main tree (excl .git/*.gba/*.sav/*.elf),
  `.histignore` touched in copies only (git-less build gate), rebuilt
  `make -j4` exit 0 each (logs: proof-<leg>/build.log). RENAME-PROOF
  grep: present in each copy, absent in main tree (verified).
  - battle `proof-battle/.../pokeemerald.gba`
    sha256 `1d32ba041f1073966b1724c20263c72045fed16a87436c9445201b04cad713bb`
    tweak: src/new_game.c WarpToTruck else-branch -> MAP_ROUTE101 (7,15).
  - summary (+truck) `proof-summary/.../pokeemerald.gba`
    sha256 `13cb48133deedab8684e099012c5546502cc8c66b4ddae1ad4b2f9e39679c614`
    tweaks: warp MAP_LITTLEROOT_TOWN (10,12); NewGameInitData end
    `ScriptGiveMon(SPECIES_TORCHIC, 10, ITEM_NONE); FlagSet(FLAG_SYS_POKEMON_GET);`
    (+ script_pokemon_util.h, constants/species.h, constants/flags.h);
    src/overworld.c CB2_NewGame field callback FieldCB_WarpExitFadeFromBlack.
  - guild `proof-guild/.../pokeemerald.gba`
    sha256 `76df10a10c4cb387dcb6e19582aaf26003677582ef334a3d890bc3b48ea05d14`
    tweak: warp MAP_OLDALE_TOWN_POKEMON_CENTER_1F (7,4).
  - class `proof-class/.../pokeemerald.gba`
    sha256 `14fe0b7df881ae1a869ca7b161194f651798798e23fe2e713b05080b7802e02f`
    tweak isolated from proof2-starter: ld_script_modern.ld line 5
    `gInitialMainCB2 = CB2_ChooseStarter;` (boot alias).
- capture_rename.py changes this run: guild leg exit/re-enter route
  (fix-center-table.py fix), new truck leg on summary ROM, battle leg
  SELECT-quickstart route (see Failures).

## Static check

`check_rename_names.py` exit 1, log check-names.log:
`RESULT FAIL fails=15 warns=92`, but the tree lines are the pass signal:
`mapped stock names still in tree: 0; mapped people names present in
tree: 371` (1,343 speciesName entries). The 15 FAILs are the old
PEOPLE-MAP.md names over 12 chars (Marsha Tompkins 15 down to Ziggy
Zagooni 13); the build shortened all 15 to <=12, so those exact map
strings are absent (386-15=371 present) and no stock name remains.
Waiver: PEOPLE-MAP.md itself still carries the 15 overlong names; the
checker will keep FAILing until the map is updated to the shortened
forms (e.g. Ziggy Zagoon, shot-proven below). 92 WARN = 11-12 char
names, narrow-box overflow risk, not shot individually.

## Per-shot evidence (240x160, non-black %, visual read)

### Title (main ROM)
- rename-title.png (= burst-03) 96.35%: "Pokemon / EMERALD / DEMOTED",
  "PRESS START", "(c)2005 GAMEFREAK inc.", top-right "SEL New Game"
  quickstart HUD. PASS: DEMOTED banner readable, no VERSION.
- burst-01/02 13.20/13.61% intro logo on black; burst-04..10
  96.35-97.17% same title, PRESS START blinking.

### Class (proof-class, boot alias)
- rename-class-pyromancer.png 98.47%: three guild seals on grass (no
  Poke Balls), "FIRE AFFINITY / PYROMANCER", "BIRCH is in trouble!
  Take a guild seal and rescue him!"
- rename-class-druid.png 98.36%: "GRASS AFFINITY / DRUID", same text.
- rename-class-cleric.png 98.43%: "WATER AFFINITY / CLERIC", same text.
- rename-class-confirm.png 98.86%: person sprite in circle, "The
  PYROMANCER seal? Fire first, questions later.", YES/NO.
  PASS all; PYROMANCER unclipped. No person names on this screen by
  design (class labels only).

### Battle (proof-battle, warp Route101 bag)
- 01-03 99.65%: Route101 spawn south of bag, SELECT tutorial textbox
  "An item in the BAG can be registered to SELECT for easy use.",
  Birch + Zigzagoon animal chased top-right. 04 99.63% facing bag.
- 05-class-choose 98.38%: "FIRE AFFINITY / PYROMANCER" + guild seals.
- 06-class-confirm 98.86%: "The PYROMANCER seal?" YES/NO.
- 07-sendout-early 99.53%: plate "Ziggy Zagoon Lv2", Youngster person
  sprite opponent, "You encountered a wild Zi" (mid-typing).
- 08-0 99.53%: "You encountered a wild Ziggy Zagoon!" fully typed.
- 08-1/08-2 99.44/99.43%: "What will Tori Chick do?", menu
  "Battle / Bag / Pokemon / Run" (Pokemon = leftover, see Defects).
- 08-3 99.43%: both plates "Ziggy Zagoon Lv2" vs "Tori Chick Lv5
  20/20", "The wild Ziggy" mid-typing.
- 08-4 99.43%: "Tori Chick's Strength fel" mid-typing (War Cry effect).
- 08-5 99.44%: "What will Tori Chick do?" + Battle menu.
- 09-final 99.45%: skill grid "Dagger Rake / War Cry / Ember Sigil / -",
  "PP 34/35", "TYPE/Warrior", both plates readable. (A-presses advanced
  past the menu, so 09 is the grid and 10 is the attack; labels noted.)
- 10-fight-menu 99.43%: "Tori Chick used Dagger Rake!"
  PASS: renamed plates, no truncation (Ziggy Zagoon = shortened form),
  renamed skills in battle, person opponent. Player-side back sprite is
  a red-cap boy; class/summary person sprite is the red-top girl -
  back-sprite identity mismatch noted as defect/observation.

### Summary (proof-summary, warp Littleroot + given Lv10 starter)
- 01-overworld 98.81%: Littleroot, intro truck center, guild truck
  partial at right edge.
- 02-start-menu 99.04%: "POKEMON / BAG / BRENDAN / SAVE / OPTION /
  EXIT" (POKEMON leftover).
- 03-party-list 100.00%: "Tori Chick Lv10 HP 29/29", person icon,
  "Choose POKEMON or CANCEL." + ball icon (leftovers).
- 04-party-actions 100.00%: SUMMARY/ITEM/CANCEL, "Do what with this
  PKMN?" (leftover).
- 05-info 97.83%: "POKEMON INFO", "No004", "Tori Chick /Tori Chick
  Lv10", "OT/BRENDAN", "TYPE/ FIRE" (no Pyromancer class shown),
  "ABILITY Blaze - Ups Fire moves at low HP.", "TRAINER MEMO",
  "Gentle nature, met at Lv10, LITTLEROOT TOWN."
- 06-stats 98.41%: "POKEMON SKILLS", HP 29/29, MIND 19, STRENGTH 19,
  WILL 17, ARMOR 13, AGILITY 15 - STRENGTH and AGILITY fully readable,
  proof2 clipping (STRENGT/AGILIT) FIXED by narrow font. PASS.
- 07-skill-menu 99.41%: "BATTLE SKILLS" header, "MOVES" subheader,
  NORMAL War Cry PP40/40, FIRE Ember Sigil PP25/25, NORMAL Swift
  Attack PP30/30, FIRE Flame Rush PP20/20, DESCRIPTION box empty.
  PASS renamed skills + header; type icons still NORMAL/FIRE.

### Guild hall (proof-guild, warp counter + exit/re-enter fix)
- 01-spawn 87.27%: counter left dome missing (orange wall column),
  SELECT textbox. Dome-red px left=0 right=33 (boxes x64-79/y40-71,
  x144-159/y40-71, color 247,107,74) - defect reproduced on warp spawn.
- 01a-outside 99.89%: Oldale outside center, "P.C." signage leftover.
- 01b-after-reenter 82.43%: both counter domes visible; dome-red
  left=33 right=33. PASS: exit/re-enter fix verified, exact counts.
- 02-greeting 87.59%: "Hello, and welcome to the GUILD HALL."
- 03-next-page 87.59%: "We restore tired guildmates to full health."
  PASS: guildmates wording live, no "restore your tired POKEMON".

### Guild truck (summary ROM, Littleroot 10,12 -> truck 18,12)
- 01-spawn 98.80%, 02-walk-0..6 98.66-98.82%: walk east across plaza.
- 03-littleroot-truck 98.80%: guild truck parked east plaza, player
  beside cab, intro truck west. PASS truck visible.
- 04-dialogue 98.81%: "DRIVER: Guild transport, Littleroot to Oldale.
  Dispatch crates in back,"
- 05-ride-offer 98.81%: "to Oldale. Dispatch crates in back, pet trade
  cages up top."
- 06/07 98.81%: "Ride to Oldale with me?" YES/NO (YES default).
  FLAG_SYS_POKEMON_GET was set in this proof copy, so the ride offer
  (not the no-starter refusal) is what is proven; refusal text not shot.
- 08-depart 98.81%: "DRIVER: Climb in back. Next stop, Oldale Town!"
- 09-oldale-arrival / 10-oldale-settled 99.21%: player in Oldale
  beside Oldale guild truck (3,13), center building "P.C." signage.
  PASS: ride warp Littleroot -> Oldale proven end to end.

## Before/after (proof2 -> rename)

| Screen | Before | After | Verdict |
|---|---|---|---|
| Title | stock EMERALD VERSION 96.35% | EMERALD DEMOTED + PRESS START 96.35% | PASS |
| Class choice | affinity/class, Poke Balls 98.53% | guild seals, FIRE/GRASS/WATER AFFINITY + PYROMANCER/DRUID/CLERIC 98.36-98.47% | PASS |
| Battle plates | Torchic vs Zigzagoon, "Go! Torchic!" 99.01% | Tori Chick Lv5 vs Ziggy Zagoon Lv2, "Tori Chick used Dagger Rake!" 99.43-99.45% | PASS |
| Summary stats | STRENGT/AGILIT clipped 98.43% | STRENGTH 19 / AGILITY 15 full 98.41% | PASS fixed |
| Skill menu | Flame Charge, BATTLE MOVES 99.41% | BATTLE SKILLS, War Cry/Ember Sigil/Swift Attack/Flame Rush 99.41% | PASS |
| Guild greeting | GUILD HALL 87.24%, left dome missing | GUILD HALL 87.59%, domes 33/33 after re-enter | PASS |
| Guild next page | "restore your tired POKEMON" (source) | "We restore tired guildmates to full health." 87.59% | PASS |
| Truck | none | Littleroot truck + dialogue + YES ride + Oldale arrival 98.80-99.21% | PASS |

## Defects / leftovers still open (shot-proven)

1. "Pokemon/POKEMON" wording: start menu, party "Choose POKEMON or
   CANCEL.", "Do what with this PKMN?", battle menu "Pokemon",
   summary headers "POKEMON INFO/SKILLS", "TRAINER MEMO".
2. Summary shows "TYPE/ FIRE" + ABILITY Blaze "Ups Fire moves at low
   HP." - no Pyromancer class on summary; skill type icons NORMAL/FIRE;
   "MOVES" subheader under BATTLE SKILLS; DESCRIPTION box empty.
3. Ball iconography: party CANCEL ball, summary ball by Lv10, center
   counter domes are ball-shaped, Oldale center "P.C." + ball signage.
4. Battle back sprite (red-cap boy) does not match class/summary person
   sprite (red-top girl) for Tori Chick.
5. PEOPLE-MAP.md still lists 15 overlong names; checker FAILs on map
   while tree is clean (0 stock, 371 map names + 15 shortened forms).
6. Not shot / not proven here: truck no-starter refusal dialogue
   (proof copy had FLAG_SYS_POKEMON_GET set), Oldale->Littleroot return
   ride, 11-12 char name overflow on plates/party (92 WARN names),
   alternate-form/Gen4+ names, nickname/evolution/Pokedex surfaces,
   Hydro Blast (no water starter shot; Flame Rush/Dagger Rake/War Cry
   shot-proven).

## Failures / retries (not hidden)

- Battle attempt 1: START/A route = NEW GAME into Birch speech, never
  reached warp; frames kept shots/attempt1-battle-birch/ (30 files).
  Fixed leg to SELECT-quickstart repeat; attempt 2 PASS. Attempt 1 left
  a .sav in proof-battle (mGBA autosave); attempt 2 ran with it present
  (warning logged) and still quickstarted correctly; all proof .sav
  removed after.
- Truck attempts 1-2: dialogue paging slower than waits; YES/NO reached
  but YES/depart-close presses missing, arrival not shot. Added presses;
  attempt 3 PASS with Oldale arrival. Earlier frames overwritten by
  reruns except the added 08/09/10 sequence.
- First proof-battle build exit 2: git-history gate in git-less copy;
  fixed with .histignore in copies only, then all 4 builds exit 0.
- Title leg ran while proof copies were rsyncing; burst still clean.

Nothing posted, uploaded, or put in a repo. No main-tree files edited
(RENAME-PROOF absent in main, verified); capture_rename.py, proof
copies, shots/, check-names.log, and this report are the only outputs.
