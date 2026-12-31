# Pokemon Demoted

The first Pokemon game in which the Pokemon are completely demoted.

Trainers learned how to steal the power of Pokemon. It was outlawed, but over time Pokemon became powerless and humans became the power users. Professors help hopefuls get their first teammate because hiring one is expensive. The rival town kids hate the protagonist: rivals and enemies.

<img width="1920" height="1280" alt="Pokemon Demoted cover" src="https://github.com/user-attachments/assets/93d47f74-4f3b-44c8-8d4d-185169b4a890" />

## Gallery

![Oldale guild town proof](assets/proof-oldale.svg)

![Dispatch mission proof](assets/proof-dispatch.svg)

![Professor Birch lab coat proof](assets/proof-birch.svg)

## Game data dump

- [Concept](docs/CONCEPT.md)
- [Home](docs/HOME.md)
- [Job map: 18 types, 18 classes](docs/JOB-MAP.md)
- [People map: all 386](docs/PEOPLE-MAP.md)
- [Every detail](docs/POKEMON-EMERALD-EVERY-DETAIL.md)
- [Sprite batches](docs/SPRITE-BATCHES.md)
- [Source changes and patch notes](SOURCE-CHANGES.md)
- [Cover reference](COVER.md)
- Reports: [batch-next](reports/batch-next.md), [batch-next2](reports/batch-next2.md), [batch-next3](reports/batch-next3.md), [batch-next4](reports/batch-next4.md), [skill-tree fix](reports/skill-tree-fix.md), [community feature](reports/community-feature.md), [rename pass](reports/rename-pass.md), [batch-next7 all](reports/batch-next7-final.md), [batch-next8 all](reports/batch-next8-final.md), [batch-next9 all](reports/batch-next9-final.md), [batch-next10 last](reports/batch-next10-final.md), [batch-next11 pet overworld](reports/batch-next11-pet-overworld.md), [batch-next12 next](reports/batch-next12-next.md), [batch-next13 Pawmo](reports/batch-next13-pawmo.md), [batch-next14 restart first slice](reports/batch-next14-neighbor-crash.md)

## Rules of the build

- People fight. Pokemon are animals and pets.
- No catching people. Invite them.
- No tall grass. Visible animals.
- 18 types become 18 classes, one for one.
- Unlock a job for its skills. You do not change into that job.
- Equipment teaches skills. Skill tree node unlock gates equipping.
- Guild halls, missions, dispatch, trucks, pet shop.
- 61 named recruits across every town, route, guild hall, and gym. Winnie and Pi join by invitation, never by egg.
- Shiny people wear different hair and clothes colors; skin stays the same.
- Recruit, trainer, story, and service NPCs stand as adult people; pointless town filler stays Pokemon with translator collars.
- Licensed gym apprentices join after defeat; dispatch is balanced at 2,048 steps per mission day with a flat 100 pickup fee.
- Pet eggs hatch pets, never people. Hatching grants a pet ribbon deed and ownership flag; pets never duel.
- Town and route Pokemon stand full size now. Filler pets were rebuilt at native overworld size (102 sheets): no more tiny half-scale pets in human frames, walk frames face the right way, and colours are remapped to the palette the engine loads. Named and service people stand as adult humans (37 placements), and the Oldale pet shop shows Miso and Biscuit. The pet you see is the pet you hear.
- The PokeNav is the GUILDNAV, banner included. Filler Pokemon cry first, then their translator collar translates.
- Named and service people stand as adult humans everywhere now (54 more placements, pet shop keeper, Move Relearner, Wanda in the tunnel included), and filler pets cry once on the first dialogue box only. A hatched pet deed is never lost to a full bag: bag first, then PC storage, then held at the Oldale pet shop. Generic attendants and battle people widened again: 24 restored overworld bodies, 8 duo-split battle bodies, cap 14 per battle silhouette, backs re-templated.
- Generic attendants no longer all share the Mom, Daisy, Teala, and Scott bodies; battle bodies widened across 16 more adult donors.
- FRLG placements remapped to adult bodies in data; Kanto stays unreachable from Hoenn for now.
- All sprites fixed: every species and form front, back, icon and overworld is a person, Pawmo included. Summary, skill, equipment and battle menus wear class colors for all 18 classes, no leftover blue interface.
- Restart first slice: direct edits to exact supplied Emerald only, neighbor house play-proven with no restart. Expansion build is not the deliverable.
- Patch-only. No ROM is hosted here. Bring your own clean Emerald copy (USA, Europe, CRC32 1f1c08fb).

Binary note: screenshots, sprites, patches and ROM files are binary and are not in this text snapshot. The cover image above is the repository cover already attached to this repo. See COVER.md.

## Release

Release asset is the BPS patch only, never a ROM. Restart first-slice BPS built against exact supplied Emerald CRC32 1f1c08fb, output CRC32 6bf79ab9, round-trip and neighbor-house play verified; binary patch is not in this text snapshot.
