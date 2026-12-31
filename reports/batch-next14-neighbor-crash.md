# Pokemon Demoted restart first slice and neighbor house proof

Date: Dec 30, 2026 EST

## Rule 1 restart

Expansion build stopped as deliverable and proof. Editing restarted from exact uploaded game only: `Pokemon_-_Emerald_Version__USA__Europe__0_zz5y.gba`, 16,777,216 bytes, CRC32 `1f1c08fb`, SHA1 `f3ae088181bf583e55daf962a92bb46f4f1d07b7`, SHA256 `a9dec84dfe7f62ab2220bafaef7479da0929d066ece16a6885f6226db19085af`.

Neighbor restart root cause in discarded expansion build: rival sibling used `OBJ_EVENT_GFX_CLERK`; Clerk graphics pointer was FRLG-only and NULL in Emerald, so entering neighbor house dereferenced it. Restart slice does not use that build or its object data.

## Direct edits in exact retail file

- Species slots: 385 human names written; 279 full, 62 space-dropped, 44 truncated to retail 10-character limit, zero duplicates.
- Move slots: 35 skill renames from 51-name list; 16 already kept.
- Item name fields: 178 renames.
- Type slots: 17 abbreviated class names; retail `???` untouched.
- Dialogue/UI: 15 sites. Birch guild registrar and demotion speech, guild hopeful name prompt, neighbor mom, May and Brendan class dialogue in both duplicated copies, rival repeat, GUIDE/PEOPLE/NAV menu labels.
- Total changed bytes: 6,610. Output stays 16,777,216 bytes, CRC32 `6bf79ab9`, SHA256 `c771248309bb5a9ba672af2fbb80fe593af0267ca37f2d00f57698f93c321491`.

## Patch

- `Pokemon-Demoted-first-slice.bps`: 5,486 bytes, SHA256 `e8410765a1529f506fb73c05af7e81bad66138be8c6634ee27504d84cf8eea8e`.
- Flips info: input 16,777,216 bytes CRC32 `1F1C08FB`; output 16,777,216 bytes CRC32 `6BF79AB9`.
- Roundtrip: BPS applied back to exact uploaded file, output hash identical to direct-edited output. Temporary ROM deleted.
- Zip contains BPS and README only, no ROM.

## Play proof

BPS applied to exact uploaded file, patched output played in mGBA from power-on: title, NEW GAME, edited Birch intro, boy/name, truck, mom, own house, bedroom clock, downstairs TV, exit, neighbor doorstep, neighbor interior and rival-mom scene, dialogue, START menu inside. No restart. mGBA log had 0 illegal/invalid-opcode/crash lines. Screenshots in `worker1-repro/patched-shots/`, including `29-neighbor-interior-3x.png` and `34-start-menu-3x.png`.

## Cannot port honestly yet

- Fairy/Enchanter as true 18th type with Fairy moves and abilities alongside all retail content. Retail has 17 types plus `???`; repurposing `???` is a design call and loses mystery typing.
- Later species/forms at scale, including Pawmo/Fuecoco/Megas and 1,610 expansion entries, into 386 retail slots.
- Duplicate person plus animal slot per species.
- Full skill trees, dispatch, equipment, recruitment systems, themes, and full sprite swap without substantial binary code/menu/save work.
- FRLG maps are not in retail Emerald.
- Full class names do not fit 6-character type slots; abbreviations need approval or later UI code.
- 44 people names truncate at 10 characters.

This is a playable restart first slice, not Demoted done.
