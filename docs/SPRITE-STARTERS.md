# 🌱🔥💧 Starter people sprite prep

🎨 Sprite swap prep only. No game source edited yet.
📁 Files: `sprites/starters/` — 9 fronts, 9 back strips, 9 back frame-1 crops, 1 contact sheet.
🖼️ Contact sheet: `sprites/starters/contact-sheet-starters.png` (1290×750, front + back per person, class-color bands).
🧑 Front bodies are the ones already assigned in SPRITE-BATCHES.md #252–260, palette round 2. Back bodies are new picks, one per line, recolored per stage.
👕 Clothing matches the job: Druid greens, Pyromancer reds, Cleric blues. Two fronts start off-color and get fixed in the recolor pass, flagged ⚠️ below.

## 🌿 Druid line — Treecko, Grovyle, Sceptile

| # | 🐾 Person | 🔀 Class | 🧑 Front body | 🔙 Back body | 🎨 Clothing now |
|---|---|---|---|---|---|
| 252 | 🌿 Treecko — Trico Keen | 🌿 Druid | `252_treecko_front_rs_lass.png` | `252_treecko_back_leaf.png` | ⚠️ White top, red plaid skirt — not green yet |
| 253 | 🌿 Grovyle — Grover Vyle | 🌿 Druid | `253_grovyle_front_rs_picnicker.png` | `253_grovyle_back_leaf.png` | ✅ Teal-green outfit and cap |
| 254 | 🌿 Sceptile — Septimus Tyler | 🌿 Druid / 🐉 Dragon Knight | `254_sceptile_front_rs_pokemaniac.png` | `254_sceptile_back_leaf.png` | 🟢 Green hair, brown costume — bulky final-form body |

## 🔥 Pyromancer line — Torchic, Combusken, Blaziken

| # | 🐾 Person | 🔀 Class | 🧑 Front body | 🔙 Back body | 🎨 Clothing now |
|---|---|---|---|---|---|
| 255 | 🔥 Torchic — Tori Chick | 🔥 Pyromancer | `255_torchic_front_rs_pokemon_breeder_f.png` | `255_torchic_back_red.png` | ✅ Red apron and bandana |
| 256 | 🔥 Combusken — Cal Buskin | 🔥 Pyromancer / 👊 Brawler | `256_combusken_front_rs_pokemon_breeder_m.png` | `256_combusken_back_red.png` | ✅ Red apron and bandana |
| 257 | 🔥 Blaziken — Blaise Kenner | 🔥 Pyromancer / 👊 Brawler | `257_blaziken_front_rs_pokemon_ranger_f.png` | `257_blaziken_back_red.png` | ✅ Orange-red jacket, dynamic fighting pose |

## 💧 Cleric line — Mudkip, Marshtomp, Swampert

| # | 🐾 Person | 🔀 Class | 🧑 Front body | 🔙 Back body | 🎨 Clothing now |
|---|---|---|---|---|---|
| 258 | 💧 Mudkip — Mud Kipp | 💧 Cleric | `258_mudkip_front_rs_pokemon_ranger_m.png` | `258_mudkip_back_ruby_sapphire_brendan.png` | ⚠️ Orange jacket — not blue yet |
| 259 | 💧 Marshtomp — Marsha Tompkins | 💧 Cleric / 🌍 Geomancer | `259_marshtomp_front_rs_psychic_f.png` | `259_marshtomp_back_ruby_sapphire_brendan.png` | ✅ Blue outfit, purple hair |
| 260 | 💧 Swampert — Sam Pert | 💧 Cleric / 🌍 Geomancer | `260_swampert_front_rs_psychic_m.png` | `260_swampert_back_ruby_sapphire_brendan.png` | ✅ Blue outfit, purple hair |

## 🔙 Back bodies, one per line

- 🌿 Druid line: Leaf back — white hat, long brown hair. Recolor hat and top greens, deeper each stage.
- 🔥 Pyromancer line: Red back — red cap already matches the job. Deepen reds each stage.
- 💧 Cleric line: Ruby/Sapphire Brendan back — blue-black top already matches the job. Deepen blues each stage.
- 🎞️ Back pics are animation strips, not single sprites: Leaf and Red are 64×320 (5 frames), Brendan is 64×256 (4 frames).
- ✂️ A `*_back_frame1_*.png` 64×64 crop of the first frame sits next to every strip, ready for the species back-sprite slot. The full strip stays for a throw animation later.

## ✅ Verified with PIL

- 🧑 All 9 fronts: 64×64, indexed PNG (mode P), 13–15 opaque colors — inside the GBA 16-color palette limit with transparency.
- 🔙 Back strips: 64×320 Leaf/Red, 64×256 Brendan, indexed PNG, 14–15 opaque colors.
- ✂️ Back frame-1 crops: 64×64 RGBA, 13–15 opaque colors. Re-index to a 16-color palette during the swap pass.
- 🖼️ Contact sheet eyeballed: every front and back renders, labels match bodies, no blank or broken sprites.
- 📋 Raw verify dump: `sprites/starters/_verify.json`.

## 🎨 Recolor plan, clothing matches the job

### 🌿 Druid greens
- 252 Treecko ⚠️: white top → light leaf green, red plaid skirt → deep green plaid, shoes → brown. Youngest, lightest greens of the line.
- 253 Grovyle ✅: keep teal-green, push cap and scarf toward true leaf green, add a small wooden staff or leaf pin.
- 254 Sceptile 🟢: brown costume → dark forest green with bark-brown trim, gold scale trim for 🐉 Dragon Knight. Darkest greens of the line.
- 🔙 Leaf back ×3: hat band and top greens, light → mid → dark across the three stages.

### 🔥 Pyromancer reds
- 255 Torchic ✅: keep red apron, bandana → flame orange-red, add a small rod. Lightest, brightest reds.
- 256 Combusken ✅: apron → deeper red, add 👊 Brawler hand wraps and belt.
- 257 Blaziken ✅: jacket orange → crimson with gold trim, 👊 Brawler wraps on both fists. Darkest reds.
- 🔙 Red back ×3: cap and jacket reds deepen stage by stage, backpack trim goes gold at Blaziken.

### 💧 Cleric blues
- 258 Mudkip ⚠️: orange jacket → sky blue, cap → deep blue, keep the rope as a staff sling. Lightest blues.
- 259 Marshtomp ✅: keep blue outfit, purple hair → blue-violet, add 🌍 Geomancer earth-brown sash and a staff.
- 260 Swampert ✅: outfit → deep sea blue, earth-brown 🌍 Geomancer trim heavier than Marshtomp.
- 🔙 Brendan back ×3: top blues deepen stage by stage, gold trim at Swampert.

### 🧰 Recolor rules for the swap pass
- 🎨 Palette swap only, no redraw: same body, class colors and gear separate the person, per HOME.md and SPRITE-BATCHES.md.
- 🔢 Stay at 15 opaque colors max plus transparency, so every sprite still fits one GBA palette.
- ✨ Gifted aura variant later: one more palette swap per person, no new art.
- 🧑 Stage read: light colors stage 1, mid stage 2, dark plus second-class trim stage 3, so evolution reads at a glance.

## ⏭️ Next step, not done here

- 🔀 Swap pass: recolor per plan, re-index back frame-1 crops, drop fronts and backs into the species sprite slots, build, screenshot all 9 in battle.
- 🚫 Nothing posted, uploaded, or committed. Game source untouched.
