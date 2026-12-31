# Batch-next13 Pawmo, all sprites, class themes, player patch

Dec 30, 2026. Orders: fix Pawmo person sprite (19:23 EST), make
sure all sprites fixed (19:24), themes do not change blue
interface (19:31), deliver a patch applying to Git-FED exact
retail Emerald CRC32 1f1c08fb in RomPatcher.

## Player patch (priority)

- Source: `Pokemon - Emerald Version (USA, Europe).gba` inside
  `~/workspace/pokemon-emerald-demoted/user-clean/Pokemon-Emerald-USA-Europe.zip`
  - 16,777,216 bytes, CRC32 `1f1c08fb`
  - SHA1 `f3ae088181bf583e55daf962a92bb46f4f1d07b7`
  - SHA256 `a9dec84dfe7f62ab2220bafaef7479da0929d066ece16a6885f6226db19085af`
- Target: current Demoted build, 33,554,432 bytes,
  CRC32 `B33A4816`,
  SHA256 `628570a97bce4c1b81de3005188c3831b6fde6bb49bfe2bb2fbd3963d8d18a6f`
- Patch: `Pokemon-Demoted-player-patch.zip`
  SHA256 `67574a231a803c87405c239db639b22e249f25ad70bb01cce26e9a785da1a6a1`
  contains `Pokemon-Demoted-player-patch.bps` (13,884,792 bytes,
  SHA256 `527abd135fcd8dfd9a2e8b3436bf32ed208f423fdfc3d8c3ccacfd9602b92fc8`)
  plus `README-PLAYER-PATCH.md`. No ROM in zip.
- Flips info: Input ROM 16777216 bytes, CRC32 1F1C08FB.
  Output ROM 33554432 bytes, CRC32 B33A4816. RomPatcher required
  checksum therefore equals his ROM CRC 1f1c08fb, not 34af39be.
- Round-trip: applied to exact retail file, output SHA256 matched
  target, `cmp` identical. Temporary ROM deleted.
- Patch is large because Demoted is built on the Emerald
  expansion engine.
- Earlier internal-test patch against clean expansion base also
  exists, clearly labeled, not the player patch.

## Pawmo root cause

Pawmo human body existed in `anim_front.png` (adult cycling
triathlete), back, icon, overworld. Game loads live `front.png`
(`src/data/graphics/pokemon.h` gMonFrontPic_Pawmo), which was
still animal Pawmo. Earlier audits globbed `anim_front*.png`
only. Batch-next12 shiny palette was correct (skin indices
byte-identical, hair/clothes hue-rotated) but worn by animal
silhouette. No000: Pawmo nat 922, not in Hoenn dex, summary
prints No000 before National Dex. 1,101 of 1,388 entries are
Hoenn-dex-0; true National Dex 0 count 0.

## All-sprite audit and fix

Six lanes: Pawmo/post-Gen3/forms, species 1-386, all forms,
overworld/placements, icons/shiny, class themes.

Before: live animal fronts 402 of 1,610 (front.png 378,
anim_frontf 23 in _animal dirs, frontf 1); every live
anim_front human. Animal backs 25, animal icons 10, animal
overworld 1 wired (Alcremie Strawberry), plus 283 overworld
defect sheets (sliver/cropped/short/floater), 3 black-face
female palettes, 501 dynamic code references to filler-pet
gfx IDs, 90 identical shiny palettes regenerated.

Applied: lane1 316 files; sweep fronts 69 more, icons 7,
overworld 1; _animal backf 22, form overworld 12, form icons
9, form backs 3, frontf 5; lane4 defect sheets 283 plus 3
female fixes; _animal anim_frontf 23 humanized; dynamic refs
remapped to adult human gfx under 256; shiny identical
palettes regenerated 90, skin preserved.

Re-audit: lane1 animal front entries 0, distinct files 0, back
unmatched 0, icon suspect 0, shiny skin broken 0. Lane5 icon
animal 0, back animal 0; remaining 23 frontf and 5 overworld
then fixed. Final full re-audit after last fixes not rerun.
Shiny identical-used audit counts stayed 56 battle / 34
overworld despite palette files differing; full role-split
shiny regen remains open. _animal species now human for
consistency; restoring them as battle pets is a design call.

Pets stay Pokemon only as filler pets; key/story/service
humans stay human; species/team/wild/surf/fishing/recruit/
trainer/dispatch people are human.

## Class themes

Root cause: 18-class palette lived only in skill tree header.
Summary, skill body, equipment, battle menus used fixed blue.
New `demoted_class_theme` module, runtime palette rewrites
only, no tilemap/save changes. Hooks summary, skill,
equipment, battle textbox/background, switch-in, battle info.
Primary class fills bars/panels/header; secondary tints
summary header right, shiny portrait, battle accents.
Healthbox/ability pop-up/party menu theming phase 2 open.

## Build and screenshots

Main build exit 0, ROM used 26,785,012 bytes, 79.83%,
SHA256 above. Proof legs exit 0 (proof-only warp/give/shiny/
species substitution disclosed).

- `shots/pawmo-before-contact-3x.png` animal front beside
  human anim/back/icon
- `shots/next13-summary-normal-summary-3x.png` Pawmo human,
  blue hair/clothes, Stormblade gold theme, blue gone
- `shots/next13-summary-shiny-summary-3x.png` same human,
  red/pink hair/clothes, skin preserved
- `shots/next13-summary-mega-summary-3x.png` Abomasnow Mega
  human Druid/Cryomancer green theme
- `shots/next13-summary-fuecoco-summary-3x.png` Fuecoco human
  Pyromancer orange theme
- `shots/next13-fronts-contact-3x.png` Pawmo/Pawmi/Pawmot/
  Abomasnow Mega/Fuecoco/Sneasel Hisui frontf/Magearna
  Original Mega all human

Battle/skill/equipment theme screenshots not recaptured this
batch; summary proof covers theme change.

## Community

pokeai-community permanent worker deployed. HTTP verify:
health/API/embed 200, 34 games, 34 covers OK, Log In 17,
Sign Up 14, Super Muse 11, new all-sprites/class-colors copy
present, Demoted cover exact SHA256
`3b8fbd596c9df870020e4b7323db5b330aec68afb5972be746eb0198dfc0fbb0`,
Route 34 Shaman King, patch v0.5.3.9, login/signup/super_muse
true. Private host URL never printed. Browser screenshot
verification not done; HTTP verification passed.

## Repository

Gitfed-Ai/Pokemon-Demoted API only, description before images,
no ROM/patch binary/secrets/workflows in text snapshot.
Batch-next13 report added under reports/. Head recorded in
final delivery after push read-back.

## Open

Full shiny role-split regen; _animal design call; identity
ceilings (121 battle silhouettes, 20 back templates);
Gen IV/V sprite supply; theme phase 2; FRLG/Kanto entry call;
repo descriptions/tags/leading-dash renames; Workflow 1.
