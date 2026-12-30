# Pokemon Demoted batch-next12 receipt

Date: Dec 30, 2026 EST. All 4 lanes integrated into the shared tree
`build/pokeemerald-expansion` by one integrator. Backups:
`batch-next12-next/backup-before/` (899 distinct files in
`backup-manifest.json`, 24 of them new files).

## Build

- Main build exit 0 (`build-main.log`).
- ROM used: 26,809,096 bytes of 32 MB, 79.90%. EWRAM 86.63%, IWRAM 85.64%.
- ROM SHA256: `49fb5438b962cddad9c959ba059952aa426122dcdeefa01243b73c50dff70c81`
- Proof builds exit 0 for every leg (pet shop, Wanda tunnel, Move
  Relearner, cry first box, identity crowd, summary normal/shiny, egg
  bag-full to PC, egg bag-full held, claim, claim held).
- Player patch: BLOCKED on a clean retail Emerald dump from Git-FED.
  No fake patch made, no ROM hosted or released.

## Lane 1: named/service humanize

- 54 placements humanized to adult bodies (2 MANUAL remainder in
  Rusturf Tunnel, 27 talking named/service, 25 silent staff/stand-ins),
  including Interviewer and Gym Boy on adult bodies, the Lavaridge egg
  woman, and the Oldale pet shop keeper as a human.
- Exactly 100 cry labels stripped, only those. Shared mart label
  `gText_PleaseComeAgain` untouched. Tier C 18 keep-pet placements left
  as pets (Mechadolls, trend boy, info NPCs).

## Lane 2: cry on first dialogue box only

- After lane 1: cry labels 732 to 632 (exact reconciliation, the 100
  lane-1 labels are the whole difference).
- First-box script applied with coordinator flag: 45 later boxes
  stripped (44 labels plus 1 clone), 23 files. Re-run: STRIP 0, cry
  labels 588, cry sites 594. Idempotent.
- First box on every path keeps species cry plus translator collar;
  later boxes in the same conversation start fluent.

## Lane 3: identity silhouettes, bounded A+B+C

- A overworld: 24 clean generic sheets restored as new
  `demoted_<stem>.png` files, 24 of 36 palette-clone attendant ids
  repointed at them (2 per original group, gender matched, 1 palette
  clone per group kept). No map.json edits in this step, named anchors
  untouched. Clone placements 241 now span 24 restored bodies plus the
  12 originals.
- B battle: 8 duo-split adult bodies (interviewer, cool couple, old
  couple, young couple, each split into two singles). Cap rebalance
  per silhouette: 106 species dirs moved whole, front silhouettes
  113 to 121, max load 14 except the 20 Vivillon forms kept together
  on one body as the documented exception.
- C backs: 510 back rows re-templated (89 flipped-front, 315
  steven-template, 106 moved-front), all 20 template silhouettes used
  (10 back pics plus flips, gender/old pools). Flipped-front backs 0.
  Remaining template loads stay high outside the bounded pass
  (top back silhouette 334); a full back pass is a later call.
- Shiny: skin indices byte-identical normal vs shiny on every moved
  species, hair/clothes hue-rotated. Pawmo face-tint defect fixed the
  same way.

## Lane 4: pet-egg deed bag-full fix + flag relocation

- Hatch deed delivery is now bag, then PC item storage, then a
  pending-claim ledger collected at the Oldale pet shop. Hatch message
  names the real destination. Claim texts are fluent because the
  keeper is human now. No party person created, no nickname prompt.
- Ownership flags relocated out of the skill-tree borrowed-job block:
  Wynaut pet 0x264 to 0x1DE, Pichu pet 0x265 to 0x1DF, Winnie
  recruitment 0x266 to 0x1E0, Pi recruitment 0x267 to 0x1E1. Targets
  audited unused everywhere; all 8 references updated. Old saves that
  set the old flags will not carry those four bits over.
- Note: the lane-4 apply script is not safely re-applicable (6 anchors
  still match inside the new text). It was applied exactly once and
  verified in tree; do not run it again.

## Screenshots

All under `batch-next12-next/shots/`, native 240x160 plus `-3x.png`
copies, pixel-checked. Key proof frames:

- `next12-petshop-keeper-talk-3x.png` human keeper, fluent intro,
  Miso and Biscuit visible.
- `next12-wanda-tunnel-talk-3x.png` Wanda human in Rusturf Tunnel,
  fluent line, no cry.
- `next12-move-relearner-talk-3x.png` human Move Tutor, fluent.
- `next12-cry-first-box-talk-3x.png` Miso first page cries with
  translator collar; `next12-cry-first-box-advance-0-3x.png` second
  page fluent, no second cry.
- `next12-identity-crowd-3x.png` Battle Tower lobby attendants on
  distinct bodies; `lane3-identity-contact.png` restored overworld,
  duo-split fronts, re-templated backs.
- `next12-summary-normal-summary-3x.png` and
  `next12-summary-shiny-summary-3x.png` Pawmo normal/shiny, skin same,
  hair and clothes changed.
- `next12-egg-bagfull-pc-hatch4-3x.png` bag full, Pink Pet Ribbon to
  PC storage. `next12-egg-bagfull-held-hatch4-3x.png` bag and PC full,
  Green Pet Ribbon at Oldale pet shop.
  `next12-egg-claim-talk-3x.png` claim handed over.
  `next12-egg-claim-held-talk-3x.png` still held when bag and PC full.

Proof-only tweaks disclosed: warp/give blocks, Wanda hide flags
cleared, three wander movements frozen (keeper, Petalburg woman, Miso) so talk legs land. Main tree has
none of those.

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
- Embed HTTP 200: Log In x17, Sign Up x14, Super Muse x11, new copy
  present (cry once x3, pet shop keeper x1), zero private host
  strings, zero local home paths.
- All 34 covers HTTP 200 with bytes. Demoted cover exact hash above.
- Browser screenshot proof PASS: title Pokemon MuseAi Community,
  Log In, Sign Up, Super Muse visible, 34 cards, Route 34 Shaman King
  card, console errors none.
  Shots: `community-shots/community-title.png`,
  `community-shots/community-route-top.png`,
  `community-shots/community-route-middle.png`,
  `community-shots/community-route-bottom.png`.

## Gaps

- Player patch blocked on a clean retail Emerald dump from Git-FED.
  No fake patch, no ROM, no release asset.
- Backs ceiling in tree is 20 template silhouettes; outfit does not
  match the front. Bounded pass only; top back load still 334.
- Battle silhouette ceiling in tree is 121. More needs new art.
- Mechadolls x5 still pets (robots, no robot body in tree).
- Repo description and topics cannot be set through the connector.
- FRLG/Kanto left unreachable, untouched.

## Repository

- Repo: Gitfed-Ai/Pokemon-Demoted, API only, never browser GitHub.
- Head before push read back as
  `ee5cad19ea51c7a9aa736d7d96c46b514c9311a0`, matching batch-next11.
- Pushed 2 text files only: `README.md` and
  `reports/batch-next12-next.md`. Description stays before the cover
  image. No ROM, no patch, no binary, no secrets, no workflow.
- No release or tag. Player patch still blocked on clean retail dump.
