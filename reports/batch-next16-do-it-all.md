# 💚 Pokemon Demoted batch-next16 do-it-all REPORT

Date: 2026-12-31 EST
Order: Git-FED 08:03 EST "do it all / go"
Rule 1: exact uploaded Emerald only. No expansion, no substitute.

## 🎮 Base and patch

- Base file: `Pokemon_-_Emerald_Version__USA__Europe__0_zz5y.gba`
- Base size: 16,777,216 bytes
- Base CRC32: `1f1c08fb`
- Base SHA1: `f3ae088181bf583e55daf962a92bb46f4f1d07b7`
- Edited output CRC32: `68b7962e`
- Edited output SHA256: `6edea8d1e612b82c6c9707162863baa2d90fa64c008a2f1e3629b816b48ca238`
- Changed bytes vs exact base: 240,628
- Patch: `deliver/Pokemon-Demoted-batch16.bps`, 86,757 bytes
- Patch SHA256: `03834745cc76a1c90c365b9527bd46e276ba18dcc12318e18b5da44fb4e2b34e`
- Zip: `deliver/Pokemon-Demoted-batch16-patch.zip`, 75,085 bytes, contains BPS + README only, no ROM
- Flips roundtrip on exact base: input CRC `1F1C08FB` -> output CRC `68B7962E`, hash identical, temp ROM deleted

## ✅ Integrated edits

Integration order: first slice -> systems -> world -> graphics last, so Enchanter/later species get class bodies.

### Graphics / title / grass (worker1)
- Title banner EMERALD VERSION replaced with amber DEMOTED. Final proof `final-play/shots/seg-title-demoted-final2-3x.png`
- 440 battle entries front/back repointed to human trainer bodies, 63 distinct bodies, 439 normal + 439 shiny class-tinted palettes, audit 0 retail species pics remain
- 440 party icons repointed to person icons, 18 class variants
- 31 living-Pokemon overworld IDs swapped to human donors, key humans untouched
- No tall grass: 13 metatiles in 4 tilesets plain-grass/normal behavior, audit 0 tall/long/ash behaviors

### World / dialogue / guild / truck / recruitment / dispatch / pet shop (worker2)
- Dialogue sweep: 4,424 loadword refs, 4,029 unique strings, 755 relocated, 816 refs updated, 234 rewrapped, 20 curated, 9 in-place system
- Truck script Littleroot -> Oldale, recruitment/invitation script, dispatch board/pay/report script, 2 stationary posts
- Guild hall nurse text, guild registry sign, pet shop inventory
- Worker proof shots in `worker2-world/shots/` (truck 17/18, recruitment 06/14, guild 21, dispatch 25/30/31, petshop 35/37)

### Systems / Fairy Enchanter / later species / skill / equipment (worker3)
- Type slot 9 ??? -> ENCHAN, 18 species retyped, 6 Enchanter skills, type chart 108 -> 120 entries relocated, 10 refs repointed
- 25 gap species slots 252-276 filled with later species data, 20 evolution links
- Skill trees: 18 classes x 3 branches x 4 nodes = 216-node table in free space; TM class gate enforced in data (3,479 kept, 4,578 off-class removed, 2,750 on-class added, HM kept)
- Equipment: 44 held items renamed weapon/armor/accessory, type boosts 10 -> 20, ENCHANT CHARM created
- Dispatch items: 12 mail -> DISPATCH E1-S2, 12 dummy -> JOB ORDER E1-S2
- Moves 263/354 renamed, items 87 renamed/reviewed + 67/67 dummy assigned, abilities 6 renamed

### Play worker (worker4, first slice)
- Route 103 May beaten, Pokedex + balls, Running Shoes, Route 102 Calvin/Allen/Rick beaten, final Route 102 grass Lv9
- 1,412 shots, 555 savestates, 218 LOG-SCAN clean

### Release audit (worker5)
- Repo head before update `5ea6912a`, Community 34 games/covers, login counts, exact Demoted cover hash, patch v0.5.3.9 present, BPS tooling flips only

## 🕹️ Final integrated play proof (CRC 68b7962e)

Segmented, disclosed: fresh power-on title leg, then old savestates loaded into final ROM for neighbor/Route103/Route102 legs. Continuous power-on replay diverged at clock/Mom dialogue and is not claimed.
- Fresh boot DEMOTED title: `final-play/shots/seg-title-demoted-final2-3x.png`, log clean
- Neighbor upstairs room, no restart/freeze: `final-play/shots/seg3-neighbor-room-entry-3x.png`, `seg3-neighbor-may-3x.png`
- Route 103 entry, no tall grass: `final-play/shots/seg103-261-route103-entry-full-3x.png`
- Route 103 May battle, human both sides: `final-play/shots/seg103e-may-menu-3x.png`, post-battle `seg103e-may-end-3x.png`
- Route 102 entry + trainer battle won, human, no tall grass: `final-play/shots/seg102c-entry-3x.png`, `seg102c-battle-3x.png`, `seg102c-end-3x.png`
- All final logs: LOG-SCAN bad lines none. One DMA invalid-source line repeats in state-load legs, no crash/freeze/restart observed.
- Periodic savestates saved in `final-play/states/`

## ⚠️ Honest impossible / approximation list

Demoted is NOT fully done. Retail binary limits:
- No true 18th Fairy type alongside everything: Enchanter reuses ??? slot, summary type icon still baked ??? graphic
- Skill-tree screen/points/known-vs-equipped/job change/AP: table + TM gate only, no retail code reads table. Needs new ARM code + save design
- Three-slot equipment menu/restrictions: renamed held items + boosts only
- Bench dispatch timer/rewards/loyalty/fame: script board/pay/report + items only, repeatable, no rank gating
- Recruitment/truck/pet shop script-level: truck one-way no fare/return/visible entity, pet shop sells items not pet entities, recruitment repeatable no choice/flag
- Human sprites: 63 bodies repeated for 440 entries, tint-only distinction, back sprites front-facing, idle frame identical, dual-type one body, no unique outfits/gear
- Pokemon filler NPCs at scale NOT done: living-Pokemon overworld IDs became human, filler townsfolk mostly remain human. Key humans human preserved.
- Shiny hair/clothes/skin role-split palettes not done: class tint only
- Later species: 25 gap slots only, human names + real sprites owed, Eevee evolutions blocked (5 slots full)
- Dialogue sweep script loadword only: menu/system strings remain, e.g. POKEMON menu, exterior P.C/MART/GYM sign art unchanged, Wally/catch mechanics unchanged
- Short grass/seaweed/cave/water encounters untouched; ash/long grass plain green
- Cries, ball animations, Pokemon logo/Rayquaza on title remain
- No FRLG/Kanto, Mega/Primal/regional forms, Gen4+ mechanics at scale in retail file
- Long names truncated by fixed tables (species 10, move 12, type 6 used)

## 📦 Repo / Community

Filled after push/deploy verification below in final coordinator update.
- Repository: https://github.com/Gitfed-Ai/Pokemon-Demoted
- Community: existing pokeai-community worker only, preserve Log In/Sign Up/Super Muse, exact Demoted cover, Pokemon Muse patch v0.5.3.9, 34 games. Private host never printed.
