# Pokemon Demoted batch-next10-last receipt

Date: 2026-12-30 EST. All 5 lanes integrated into the shared tree
`build/pokeemerald-expansion`. Backups: `backup-before/` (993 files).
Tracked changed files in apply manifest: 712, plus lane script files.
Apply log: `apply.log`. Manifest: `apply-manifest.json`.

## Build

- Main build exit 0 (`build-main3.log` after final fixes).
- ROM used: 26,626,576 bytes of 32 MB, 79.35%.
- ROM SHA256: `d8c640fc729facf1245804184aa3ff9d093e70635f201b03c563de6608400364`
- Proof builds exit 0 for every leg: Lavaridge, Oldale, Littleroot cry,
  combo, shiny, identity, FRLG gym, FRLG pallet, dispatch, Winnie, egg.
- Player patch: BLOCKED. No verified clean retail Emerald dump was
  supplied locally. No fake patch made, no ROM hosted or released.

## Lane 1: pet eggs, strict canon

- Egg text script: 82 replacements, 0 problems, 25 files.
- Breeding already off. Only 2 reachable Hoenn eggs: Lavaridge Wynaut
  pet egg and mystery gift Pichu pet egg.
- Hatch mechanics rewritten in `src/egg_hatch.c`: egg slot is removed,
  party compacted, no party person created, no human reveal, no front
  sprite animation or cry, nickname prompt skipped.
- Hatch grants a pet deed item and ownership flag:
  Wynaut pet = Pink Pet Ribbon, Pichu pet = Yellow Pet Ribbon,
  other species = Green Pet Ribbon generic deed.
- Reveal sprite is the egg shell. Message proven in game:
  "A Wynaut pet hatched from the PET EGG! Pet deed: Pink Pet Ribbon."
- Mystery gift Surf move routing removed; a pet egg grants no Surf.
- Winnie and Pi kept obtainable by recruitment, not by egg:
  Winnie Naut, Psion, Lavaridge, and Pi Chu, Stormblade, Oldale.
  Both intro, invite YES/NO, and roster card frames screenshot proven.
  Named recruits total now 61.
- Gap: if the bag is full, the generic species deed item can be lost.
  Wynaut and Pichu ownership flags still record the pet.

## Lane 2: FRLG remap

- 380 placements remapped in 91 FRLG maps, 25 text replacements,
  112 files changed. Verified after apply: 380 of 380 target placements
  now carry a different adult body graphics id.
- Reachability audit rerun: 419 FRLG maps, 0 FRLG maps reachable from
  Littleroot, 0 Hoenn to FRLG graph edges.
- Proof warp into Celadon Gym rendered black and Pallet Town capture
  failed in the Emerald build, consistent with unreachable FRLG data.
  No Hoenn entry point was added.
- Not remapped by design: FRLG maps, warps, layouts, music, region map,
  heal and fly points, Seagallop, 624 FRLG trainers, 264 wild encounter
  maps, 18 givemon, FRLG daycare, translator signs. If Kanto ever gets
  a Hoenn entry, those need their own batch. Entry point is Git-FED call.
- Female FRLG pool is only 4 bodies for 141 female placements, so
  repetition remains visible if FRLG ever opens.

## Lane 3: GUILDNAV

- Player visible PokeNav renamed to GUILDNAV: 97 occurrences
  (90 GUILDNAV, 6 GUILDNAVS, 1 debug GuildNav), plus comment cleanup.
  Post apply grep: 0 PokeNav spellings left in data, src, include.
- Special line reads "It's a GUILD NAVIGATOR, or GUILDNAV".
- Header graphic redrawn: top banner and footer both read
  GUILD NAVIGATOR. Retiled to 53 tiles, same count as before.
- In game proof: start menu GUILDNAV entry, cursor on GUILDNAV,
  device screen with GUILD NAVIGATOR banner, HOENN MAP, CONDITION,
  SWITCH OFF.
- Easy Chat word is GUILDNAV but still sorts under P, same as the
  FIELD GUIDE precedent. Word id unchanged. DEXNAV left alone, disabled.

## Lane 4: filler cry prefix

- Next9 count 827 was stale. Rederived set: 823 unique labels.
  Verdicts: PREFIX 719, PREFIX_SERVICE 58, MANUAL 38, SYSTEM 6,
  HUMAN 2.
- Applied: 777 labels prefixed in 168 files, patch bytes 225,976.
  Idempotence rerun: 0 labels to prefix, 777 already prefixed.
- Filler Pokemon now cry first, then the translator collar line,
  then fluent text. Proven in game with the Lavaridge egg woman
  (Cleffa cry) and the Route 117 dispatch woman (Jirachi cry,
  "We can train people for you.").
- MANUAL 38 named, key, service, and read-object labels stay fluent
  with no cry by design. Humanizing those placements is a future call.
- PREFIX_SERVICE 58 assumes dispatch, breeder, relearner, interviewer,
  rest stop, Cave of Origin, and energy guru stay Pokemon. If any are
  humanized later, remove their prefixes in the same change.
- Multi box conversations re-cry on each message box, one extra A
  press per box. First box only was not prepared.

## Lane 5: identity pool widening

- Overworld: 36 new palette clone graphics ids, info structs, externs,
  and pointer entries. 284 assignments applied exactly.
- Hoenn named body recount after apply: TEALA 0, SCOTT 7, MOM 3,
  DAISY 1. Max pool variant 11. Key anchors preserved.
- Correction during integration: 10 pool sheets (DAISY, WORKER_F,
  WORKER_M, NURSE_FRLG, UNION_ROOM_RECEPTIONIST, SCIENTIST,
  SAILOR_FRLG, MG_DELIVERYMAN, TRAINER_TOWER_DUDE, TEACHY_TV_HOST)
  were inside IS_FRLG guards and compiled out of Emerald, which also
  meant the DAISY key placement already had NULL graphics. Their pic
  gfx, pic tables, info structs, and pointer entries were moved out
  of the guards. First main build failed exit 2 before this fix,
  exit 0 after.
- Correction after screenshot proof: 16 clones used special palettes
  (blue, pink, green, white) that compete for one special palette
  slot, so attendants rendered with black faces when several shared
  a map. Those 16 clone palette tags were remapped to the standard
  NPC 1 to 4 palettes. Identity scene rerun shows three attendants
  with different hair and clothes and normal faces.
- Battle: 110 species moved to 16 more adult donors, donor cap 16
  except swimming triathlete male at 20 for Vivillon forms.
  121 front rows byte changed, 163 back files derived, 169 icon
  files derived, 83 shiny palettes written.
- 5 front rows are byte identical after remap because the FRLG donor
  silhouette matches the old donor: urshifu, nihilego, relicanth
  front and female front, kubfu.
- Backs are flipped front derivations because no FRLG back pics exist
  in the tree. Icons are scaled front derivations. Shiny palette
  method preserves skin indices and rotates hair and clothes, but
  species whose normal palette face color is not skin-like can shift
  face tint in shiny, seen on Pawmo.
- Palette clones widen identity, not silhouette. 12 overworld
  silhouettes carry the 284 placements. True widening needs new
  sprite assets not in the tree.
- Names and classes untouched: 386 full names unique, 18 classes
  one to one with 18 types.

## Screenshots

All under `batch-next10-last/shots/`, native 240x160 plus `-3x.png`
copies, pixel checked at capture. Key proof frames:

- Egg offer cry and text: `shots/next10-egg-offer-talk-3x.png`,
  `shots/next10-egg-offer-advance-0-3x.png`,
  `shots/next10-egg-offer-advance-5-3x.png`
- PET EGG party slot: `shots/next10-egg-party-3x.png`
- Hatch shell and deed message: `shots/next10-egg-hatch5-3x.png`
- Party after hatch, egg gone, no person added:
  `shots/next10-egg-party-after-3x.png`
- Winnie intro, invite, roster card:
  `shots/next10-winnie-talk-3x.png`,
  `shots/next10-winnie-advance-1-3x.png`,
  `shots/next10-winnie-advance-2-3x.png`
- Pi intro and invite: `shots/next10-pi-talk-3x.png`,
  `shots/next10-pi-advance-1-3x.png`
- GUILDNAV menu, cursor, device:
  `shots/next10-guildnav-menu0-3x.png`,
  `shots/next10-guildnav-cursor-3x.png`,
  `shots/next10-guildnav-device-3x.png`
- Header graphic before and after: `shots/header-before-3x.png`,
  `shots/header-after-3x.png`, `shots/header-footer-zoom.png`
- Dispatch cry: `shots/next10-dispatch-talk-3x.png`,
  `shots/next10-dispatch-advance-1-3x.png`
- Identity attendants: `shots/next10-identity-3x.png`
- Normal and shiny Pawmo summary:
  `shots/next10-normal-summary-3x.png`,
  `shots/next10-shiny-summary-3x.png`
- FRLG unreachable warp frame: `shots/next10-frlg-gym-3x.png`
  (black frame, plus graph audit 0 edges)

## Community

Existing pokeai-community worker only. No new worker, no private
host URL in this report.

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
- Embed HTTP 200: Log In, Sign Up, Super Muse present, batch-next10
  copy present (61 named, GUILDNAV, pet eggs, Winnie), zero private
  host strings, zero local home paths.
- All 34 covers HTTP 200 with bytes. Demoted cover exact hash above.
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

- Player patch blocked on a clean retail Emerald dump from Git-FED.
  No fake patch, no ROM, no release asset.
- FRLG entry point: leave unreachable, strip, or open Kanto later.
  Remap is done in data either way.
- MANUAL 38 filler labels: humanize placements or accept fluent text.
- PREFIX_SERVICE 58: confirm dispatch and service Pokemon stay Pokemon.
- Cry repetition per message box: accept extra A presses or fund
  first box only work.
- Identity silhouettes: palette clones only. New adult overworld
  sheets would be needed for true silhouette widening.
- Battle backs are flipped fronts, not true back sprites.
- Egg deed bag full edge for generic species.
- Repo description and topics cannot be set through the connector.
