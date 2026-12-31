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
- Reports: [batch-next](reports/batch-next.md), [batch-next2](reports/batch-next2.md), [batch-next3](reports/batch-next3.md), [batch-next4](reports/batch-next4.md), [skill-tree fix](reports/skill-tree-fix.md), [community feature](reports/community-feature.md), [rename pass](reports/rename-pass.md), [batch-next7 all](reports/batch-next7-final.md), [batch-next8 all](reports/batch-next8-final.md), [batch-next9 all](reports/batch-next9-final.md), [batch-next10 last](reports/batch-next10-final.md), [batch-next11 pet overworld](reports/batch-next11-pet-overworld.md), [batch-next12 next](reports/batch-next12-next.md), [batch-next13 Pawmo](reports/batch-next13-pawmo.md), [batch-next14 restart first slice](reports/batch-next14-neighbor-crash.md), [batch-next15 keep-playing](reports/batch-next15-keep-playing.md), [batch-next16 do-it-all](reports/batch-next16-do-it-all.md)

## Rules of the build

- People fight. Pokemon are animals and pets.
- No catching people. Invite them.
- No tall grass in batch-next16 retail build: 13 metatiles plain grass, 0 tall/long/ash behaviors.
- 18 types become 18 classes, one for one. Enchanter reuses the ??? type slot in retail.
- Unlock a job for its skills. You do not change into that job.
- Batch-next16 direct retail edits only: DEMOTED title, human battle bodies/icons, class tints, dialogue sweep, guild/truck/recruitment/dispatch/pet-shop scripts, 216-node skill table + TM class gate, equipment renames/boosts, 25 later species in gap slots.
- Honest limits: no skill-tree screen, no three-slot equipment menu, no bench dispatch timer, filler Pokemon NPCs at scale not done, shiny hair/clothes role-split not done. See batch-next16 report.
- Restart first slice + batch-next16: exact supplied Emerald only, neighbor room / Route 103 / Route 102 play-proven segmented, no restart. Expansion build is not the deliverable.
- Patch-only. No ROM is hosted here. Bring your own clean Emerald copy (USA, Europe, CRC32 1f1c08fb).

Binary note: screenshots, sprites, patches and ROM files are binary and are not in this text snapshot. The cover image above is the repository cover already attached to this repo. See COVER.md.

## Release

Release asset is the BPS patch only, never a ROM. Batch-next16 BPS 86,757 bytes, sha256 03834745cc76a1c90c365b9527bd46e276ba18dcc12318e18b5da44fb4e2b34e, built against exact supplied Emerald CRC32 1f1c08fb, output CRC32 68b7962e, flips round-trip and segmented play verified; binary patch is not in this text snapshot.
