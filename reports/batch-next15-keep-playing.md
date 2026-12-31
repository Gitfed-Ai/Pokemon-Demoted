# 🎮 Pokemon Demoted keep playing: neighbor upstairs to Oldale

Date: Dec 30, 2026 EST. 5 workers.

## 🚨 Rule 1
Exact uploaded game only: `Pokemon_-_Emerald_Version__USA__Europe__0_zz5y.gba`, 16,777,216 bytes, CRC32 `1f1c08fb`, SHA1 `f3ae088181bf583e55daf962a92bb46f4f1d07b7`. Patch `deliver/Pokemon-Demoted-first-slice.bps` 5,486 bytes SHA256 `e8410765a1529f506fb73c05af7e81bad66138be8c6634ee27504d84cf8eea8e`, output CRC32 `6bf79ab9`. No expansion build as deliverable or proof. Temp ROM deleted, nothing hosted.

## 🏠 Neighbor upstairs verdict
Git-FED predicted restart in neighbor room. **No restart, no freeze.** Screenshot before stairs (86, neighbor 1F), transition (87), room after (88), free movement (89/90), May scene complete with patched class dialogue (93-99), clean exit downstairs. No title reset, no illegal-opcode/crash log lines. Note: May sprite at desk looks glitched green/brown in shot 99 after scene, gameplay unaffected, flagged for audit eye. Every boot logs `GBA DMA: Invalid DMA source address` before savestate load, no gameplay effect, not compared to retail boot this run.

## ▶️ Route played
Power-on, Birch intro, name, truck, own house/clock/TV, neighbor house + upstairs May scene, Route 101 Birch chase, starter Torchic (TORI CHICK), first battle Lv2 Zigzagoon won (Emerald attacker, not Poochyena), lab, wild Lv3 Poochyena won, **Oldale Town reached** (shot 203, banner visible, coordinator visually verified 86/88/203). Route 102 west blocked by footprint man, normal pre-Pokedex retail gate, not a fault. 205 screenshots (240x160 + 3x, pixel-checked), 86 savestates incl. neighbor-room, starter-confirm, post-battle, oldale-town. Next leg from `worker1-play/states/oldale-town.ss1`: Route 103 May battle, Pokedex, Route 102 opens.

## 🔎 Support lanes
- Route research: step-counted plan, Torchic safest pick, Route 103 rival mandatory before Route 102, Calvin mandatory on 102, 29 checkpoints. `worker2-route/REPORT.md`
- Detection: restart-to-title pixel-diff, freeze streak, log scan, checkpoint store; tests 23/23 pass. `worker3-detect/REPORT.md`
- Crash audit: all 6,610 changed bytes text/name only, zero pointer/map/script/graphics/battle bytes changed, no definite defect, patch NOT changed, bisect tool self-tested. `worker4-audit/REPORT.md`
- Receipt prep: draft + verified BPS/zip (2 entries, no ROM), repo/Community text variants, nothing pushed/deployed this batch. `worker5-receipt/REPORT.md`

## ❌ Not claimed
Demoted done, Route 102 played, full systems ported. First slice only.
