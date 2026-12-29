# ✅ Pokemon Emerald Demoted: Build QA Checklist

Worker 5/5, QA/evidence. Prepared Dec 28, 2026 from `HOME.md`, the easiest-first batch in `CONCEPT.md`, and `BUILD-RESEARCH.md`.

Status of this file: checklist and evidence form only. Nothing in this file claims a build, screenshot, or patch has passed. Every box stays unchecked until the named evidence is pasted or linked beside it. A worker saying "done" is not evidence. No evidence line means not verified.

Scope covered here: easiest batch items 1 to 4 from `CONCEPT.md`.

1. Text relabels: 18 type names become class names, stat labels become Strength / Armor / Mind / Will / Agility, Pokemon Center becomes guild hall, trainer becomes guild member, catch language becomes invite language.
2. Move skill names: RPG names that keep the old move recognizable.
3. Title and opening dialogue: Pokemon Emerald Demoted title treatment, Birch as guild registrar, starter choice as class choice, Wally invitation tutorial dialogue.
4. Sprite swap: starter people use trainer front and back sprites, people party icons, cries and idle animation and ball send-out handled per design. Wild animals and pets keep Pokemon sprites.

Out of scope for this checklist pass: items 5 to 12 (item relabels, guild hall slice, pet shop, recruitment, equipment code, skill tree, dispatch/loyalty/fame, combos/migrations/professions/ending). Do not mark them passed from this batch.

## 🚦 Gate rules, read first

- [ ] Every PASS below has a quoted evidence line, a file path, a count, or a screenshot file beside it. "It worked" with nothing attached is recorded as NOT VERIFIED.
- [ ] Any FAIL stops the claim that depends on it. Later gates do not rescue an earlier failed gate.
- [ ] Clean-build evidence and edited-build evidence are kept separate. Never overwrite the clean ROM, clean hash, or clean log with the edited ones.
- [ ] The ROM is local test material only. It is never hosted, posted, uploaded, or shared. See the last section. The deliverable shape is a patch, per `CONCEPT.md` Phase 0 and `BUILD-RESEARCH.md`.
- [ ] Git-FED's names and numbers win over any script default. A script warning that conflicts with a design doc is flagged for his call, never silently accepted and never silently "fixed" by renaming his content.
- [ ] Long class names are a known risk from `BUILD-RESEARCH.md`: Necromancer (11), Dragon Knight (13 with space), Stormblade (10), Pyromancer (10), Geomancer (9), Juggernaut (10), Alchemist (9), Enchanter (9) all exceed the old 8-character type-name support. Truncation in any screenshot is a FAIL for that screen, not a cosmetic note.

## 1. 🧰 Install evidence

Record what was actually installed or already present. Do not install anything just to fill this section; if a tool is missing, record that as the finding.

- [ ] Source tree identified: path `~/workspace/pokemon-emerald-demoted/build/pokeemerald-expansion/`, remote URL quoted from `git remote -v`, current commit quoted from `git rev-parse HEAD`, branch quoted from `git branch --show-current`.
  - Note: `BUILD-RESEARCH.md` was written when this clone was still empty, and the apply scripts were validated against commit `e123b160`. If HEAD is not that commit, record the difference and re-grep every ⚠️ VERIFY ON CLONE path in `BUILD-RESEARCH.md` before editing.
  - Evidence: remote / commit / branch lines pasted here: ____
- [ ] Expansion version recorded from the tree itself (changelog, version file, or README line quoted), not from memory. Version matters: 1.8 moved move data, 1.9 moved type and nature data.
  - Evidence: ____
- [ ] Toolchain present and versioned, each with its actual `--version` output line: C compiler for the GBA target (agbcc or devkitARM, whichever `INSTALL.md` in the tree requires), `make`, `python3`, `git`.
  - Evidence lines: ____
- [ ] Tree's own `INSTALL.md` requirements checked one by one against what is present. Any missing dependency named exactly, with the error line that proves it is missing.
  - Evidence: ____
- [ ] Screenshot route tools present, per `BUILD-RESEARCH.md` verified-local list: mGBA 0.10.5 SDL binary at `~/workspace/pokemon-oak-crazy/tools/mgba-extracted/usr/bin/mgba` (bare `mgba` does not exist on this VM and the extracted binary does not run without its `LD_LIBRARY_PATH`), pyboy-venv python with `Xlib` and `PIL` imports clean, `/usr/bin/Xvfb` present.
  - Evidence: import check output and binary path check pasted here: ____
- [ ] No new account, signup, download from an unapproved source, or credential use was needed for install. If any was needed, it is named here and was approved before use: ____

PASS means: a second person could rebuild from the recorded commit plus recorded toolchain and get the same clean result in section 2.

## 2. 🧱 Clean build, before any edits

Purpose: prove the unmodified base builds, so any later break is caused by the Demoted edits and nothing else.

- [ ] Tree clean before building: `git status --porcelain` output is empty. Quote the command and its empty result, or list every pre-existing change and explain it before proceeding.
  - Evidence: ____
- [ ] Clean build command recorded exactly as run (from the tree's `INSTALL.md` / Makefile, not invented), with working directory.
  - Command: ____
- [ ] Build exit code is 0. Quote the final lines of the build log, including the line that names the produced ROM file. A build that "probably finished" is NOT VERIFIED.
  - Evidence log tail: ____
- [ ] Warnings counted, not ignored: total warning count from the clean log, and any warning that mentions a file the apply scripts will later touch, quoted.
  - Evidence: ____
- [ ] Clean ROM recorded: local path, size in bytes, SHA-256 hash, SHA-1 hash. Compare SHA-1 against the tree's `rom.sha1` if that file applies to this build target, and record match or mismatch with both values quoted. A mismatch on a supposedly clean expansion build is explained, not waved through, because expansion builds are not expected to match a retail Emerald hash.
  - Clean ROM path: ____
  - Clean ROM size (bytes): ____
  - Clean ROM SHA-256: ____
  - Clean ROM SHA-1: ____
- [ ] Clean ROM boots: one F12 screenshot of the title screen from the clean ROM, pixel-checked per section 6. This is the before picture for the title treatment claim.
  - Evidence file: ____

FAIL examples: non-zero exit code, ROM file missing or zero bytes, dirty tree before the build, hash not recorded. Any of these blocks section 3 claims.

## 3. 📜 Apply the 4 scripts

Scripts, in easiest-batch order:

1. `~/workspace/pokemon-emerald-demoted/apply-text-relabels.py`
2. `~/workspace/pokemon-emerald-demoted/apply-move-names.py`
3. `~/workspace/pokemon-emerald-demoted/apply-opening.py`
4. `~/workspace/pokemon-emerald-demoted/apply-starter-sprites.py`

For each script, all five lines below. Dry-run/check mode first, every time. Nothing is written without the script's explicit apply flag.

### 3a. apply-text-relabels.py

- [ ] Check/dry-run run first: exact command, exit code, and the script's own summary lines quoted (entries validated, files it would touch).
- [ ] Apply run: exact command, exit code, summary lines quoted.
- [ ] Warnings quoted in full, especially anything about `TYPE_NAME_LENGTH`, long class names, or skipped strings. Zero warnings must be shown as the script's own zero line, not asserted.
- [ ] Idempotence: check mode run again after apply reports already-applied / no further changes, exit code 0. Quote the line.
- [ ] Spot grep after apply: the 18 class names present in the type display table, stat labels Strength / Armor / Mind / Will / Agility present, and no blanket replacement damage (effectiveness/weather prose, code identifiers, and comments still use old type words where the design says they should). Quote grep counts per term.
  - Evidence: ____

### 3b. apply-move-names.py

- [ ] Check/dry-run run first: exact command, exit code, summary lines quoted, including parsed `.name` entry count and the 51-skill mapping validation result.
- [ ] Apply run: exact command, exit code, summary lines quoted.
- [ ] Every COLLISION warning quoted in full. See section 7 for the known Hydro Cannon flag; it must appear here verbatim if the script emits it, not summarized away.
- [ ] Idempotence: check mode again after apply, already-applied, exit code 0, quoted.
- [ ] Spot grep after apply: only `.name` strings changed in `src/data/moves_info.h`; move constants (`MOVE_EMBER` style), learnsets, and TM data untouched. Confirm with `git diff` on that file showing name-string lines only, or list every non-name line in the diff and explain it.
  - Evidence: ____

### 3c. apply-opening.py

- [ ] Check mode first: exact command, exit code, summary quoted (the script describes 30 exact-anchor edits across 6 files; record the actual numbers it reports, and flag any difference from 30 / 6).
- [ ] Apply run: exact command, exit code, summary quoted. Record whether the Wally text was included or skipped with `--no-wally`, and why. Skipped Wally text means the Wally screenshot claim in section 6 is out of scope for this batch.
- [ ] Warnings or anchor mismatches quoted in full. One missing anchor aborting the whole run is correct behavior; record it as a FAIL to fix, not as a partial pass.
- [ ] Idempotence: check mode again after apply, already-applied, exit code 0, quoted.
- [ ] Dialogue line lengths respected: no edited string exceeds the text box width used by the original. Proven by the Birch and starter-choice screenshots in section 6, not by eyeballing the script.
  - Evidence: ____

### 3d. apply-starter-sprites.py

- [ ] Check/dry-run first: exact command, exit code, summary quoted, including which species folders it would write (Treecko, Torchic, Mudkip lines) and which files per species (front, back, icon, palettes).
- [ ] Apply run: exact command, exit code, summary quoted.
- [ ] Palette and size constraints proven from script output or file inspection: front/back within 15 colors plus transparency on the shared species palette, front canvas and frame layout matching what the tree expects, icon frames present. Quote the numbers; "looks fine" is not a palette check.
- [ ] Placeholder honesty: if party icons are generated placeholders rather than hand-drawn people icons, that is stated in the report in plain words. Placeholder icons are not final art and must not be reported as finished people icons.
- [ ] Idempotence: check mode again after apply, no further changes, exit code 0, quoted.
- [ ] Wild animal sprites untouched: `git status` shows sprite changes only inside the starter species folders named above. Any other species folder in the changed list is a FAIL until explained.
  - Evidence: ____

### 3e. All four together

- [ ] Scripts were applied to the same tree state that produced the clean build in section 2, in the order above, with no hand edits in between. Any hand edit is listed here with file, reason, and diff summary: ____
- [ ] Re-running all four check modes after all applies still passes. This catches one script breaking another script's anchors.
  - Evidence: ____

## 4. 🔨 Edited rebuild

- [ ] Edited build command recorded exactly as run. State whether it was incremental or a full clean rebuild. A full clean rebuild is the stronger proof and is required before any patch claim in section 9; an incremental build alone supports screenshot claims only.
  - Command: ____
- [ ] Exit code 0, final log lines quoted, produced ROM file named in the log.
  - Evidence log tail: ____
- [ ] New warnings versus the clean build: count both, quote every warning that appears in the edited log but not the clean log. New warnings in edited files are explained one by one.
  - Clean warnings: ____ Edited warnings: ____ New warnings quoted: ____
- [ ] Build errors, if any, quoted with file and line, and the fix recorded. A fixed error still appears in the report; hiding a fixed error makes the next failure undebuggable.
  - Evidence: ____

## 5. 💾 ROM size and hash, edited versus clean

- [ ] Edited ROM local path recorded. It lives in the workspace build tree only. It is not copied to any public, shared, or hosted location.
  - Edited ROM path: ____
- [ ] Edited ROM size in bytes: ____
- [ ] Clean ROM size in bytes (from section 2): ____
- [ ] Size difference in bytes, with the arithmetic shown: ____
- [ ] Edited ROM SHA-256: ____
- [ ] Clean ROM SHA-256 (from section 2): ____
- [ ] Hashes differ. Identical hashes after four apply scripts means the edits did not reach the ROM, which is a FAIL even if the build exited 0.
- [ ] ROM header sanity: title/game code bytes read from the edited ROM header and quoted, so the file is provably the intended game and not a stray binary. Record the exact bytes or the tool output line.
  - Evidence: ____
- [ ] Save file, savestates, and emulator config from testing are listed with paths and kept out of any deliverable. They are test scratch, not product.
  - Evidence: ____

## 6. 📸 Screenshot pixel checks

Method is fixed by `BUILD-RESEARCH.md`. Do not substitute another capture route.

- [ ] Captures taken with mGBA's built-in F12 core screenshot (`mCoreTakeScreenshot`) under Xvfb, using the proven environment: SDL binary path, `LD_LIBRARY_PATH`, `DISPLAY=:98`, software rendering, dummy audio, scratch HOME, log line `Status: Screenshot saved` present per capture.
- [ ] x11grab or window capture was NOT used. The SDL viewport renders black under Xvfb on this VM, so window captures prove nothing.
- [ ] Key mapping verified on first Emerald run before any long blind sequence: Start, A, B, D-pad, L, R names read from the config mGBA wrote in the scratch HOME, quoted here: ____
- [ ] Each navigation leg screenshot-checked before chaining the next leg. The Emerald opening (gender choice, name entry, truck, Littleroot, rival house, Route 101 bag, starter choice, Zigzagoon battle, lab) is not run blind end to end on the first attempt.
- [ ] Dialogue text finished typing before F12. A box captured mid-sentence is retaken, not shipped as proof.

Per-screenshot checks, applied to every proof PNG, no exceptions:

- [ ] Dimensions exactly 240x160, read from the file with PIL or equivalent, quoted per file. Any other size means the capture route was wrong.
- [ ] Not black: non-black pixel percentage computed and quoted per file. The FireRed proof set measured 99.50% non-black; an Emerald screen with a legitimately dark scene still shows its real percentage and gets a visual read. A 0% or near-0% non-black frame is either a transition frame (retake it) or a capture failure (fix the route). It is never passed as proof of content.
- [ ] Unique color count and mean brightness quoted per file, so "not black" is a number, not an impression.
- [ ] Visual read done by a person or worker looking at the actual image: the claimed text or sprite is legible and is the new Demoted content, not the old content. Pixel numbers alone do not prove the right words are on screen.
- [ ] Native 240x160 original kept. Any enlarged copy for display is nearest-neighbor only, never smoothed, and the original is the evidence file.

Required screens for this batch, each with file path plus the numbers above:

- [ ] Title screen, edited ROM, showing Pokemon Emerald Demoted title treatment. Compared against the clean title shot from section 2.
  - File: ____ Size: ____ Non-black %: ____ Unique colors: ____
- [ ] Birch intro dialogue, at least the welcome box and the send-off box, showing guild registrar framing. Every box claimed as changed gets its own shot.
  - Files: ____
- [ ] Starter choice screen, showing class choice framing (Druid / Pyromancer / Cleric) and starter people sprites, with no truncated class name.
  - File: ____ Size: ____ Non-black %: ____ Unique colors: ____
- [ ] Party screen and summary screen for a starter person: class name, stat labels Strength / Armor / Mind / Will / Agility, people party icon, no truncation, no overflow into neighboring columns.
  - Files: ____
- [ ] First battle (Route 101 Zigzagoon or rival battle): person front/back trainer sprite on the player side, wild animal keeps its Pokemon sprite on the other side, move skill names in the fight menu, class name wherever the battle UI prints type.
  - Files: ____
- [ ] Oldale guild hall interior plus nurse/clerk dialogue showing guild hall relabel. Exterior sign is tileset graphics, not text; if the sign still reads as a Pokemon Center, that is recorded as a known leftover, not hidden.
  - Files: ____
- [ ] Wally invitation scene, only if Wally text was applied in section 3c. Long blind walk: savestate checkpoint before Petalburg Gym recorded, each leg shot separately. If Wally was skipped, write SKIPPED with the reason instead of leaving this blank.
  - Files or SKIPPED: ____
- [ ] Long-name stress shot: at least one screen printing Necromancer or Dragon Knight, or a written statement of why no such screen is reachable in this batch and when it will be proven. Silence on long names is a FAIL per the gate rules.
  - File or statement: ____

## 7. ⚠️ Hydro Cannon duplicate flag

Known issue, flagged before the build so it cannot be buried in a log.

- The mapping renames Hydro Pump to Hydro Cannon for the Mudkip line (`MOVE-SKILL-NAMES.md`: Hydro Pump, Mudkip line, Hydro Cannon, 12 chars). Hydro Cannon is already the display name of a different existing move in the expansion table.
- `apply-move-names.py` checks new names against the existing table. A collision is a loud warning by default and fatal with `--strict`, because a duplicate display name does not break the build but does make two different skills read identically in game.

Checklist:

- [ ] The collision warning for `MOVE_HYDRO_PUMP` -> `Hydro Cannon` is quoted verbatim in section 3b, including the existing holder constant the script names.
- [ ] Post-apply grep count recorded: number of `.name` entries reading `Hydro Cannon` in `src/data/moves_info.h` after apply. Expected 2 if the mapping was applied as written. Quote the grep output with both constants.
  - Evidence: ____
- [ ] Decision recorded, one of exactly these, with Git-FED's call noted:
  - [ ] Accept the duplicate display name for this batch, knowing two skills will read as Hydro Cannon in menus. His sign-off quoted or dated: ____
  - [ ] Rename the Mudkip-line skill to a distinct name he approves, update `MOVE-SKILL-NAMES.md` and the script mapping together, re-run section 3b and the edited rebuild. New name: ____
  - [ ] Defer: batch ships with the flag open, stated in the delivery report as an open item, not as done.
- [ ] If `--strict` was used anywhere in the run, its result is recorded. A strict run failing on this collision is expected behavior, not a script bug, and must not be "fixed" by deleting the check.
- [ ] No other duplicate display names exist after apply: full duplicate scan of `.name` values in `src/data/moves_info.h` run and quoted, listing every duplicated name or showing zero duplicates outside the Hydro Cannon case.
  - Evidence: ____

This section passes only when the duplicate is either resolved or explicitly accepted/deferred with the decision written down. A build that succeeds while the warning sits unread in a log is a FAIL for this section.

## 8. 🗂️ Files-changed count via git status

Run inside `~/workspace/pokemon-emerald-demoted/build/pokeemerald-expansion/` after all four applies, before any commit.

- [ ] Total changed count quoted from the actual command output, for example `git status --porcelain | wc -l`, with the command shown.
  - Command: ____ Count: ____
- [ ] Breakdown quoted: modified tracked files (`git diff --name-only | wc -l`), staged files if any (`git diff --cached --name-only | wc -l`), untracked files (`git ls-files --others --exclude-standard | wc -l`). The three numbers must add up to the total or the difference is explained.
  - Modified: ____ Staged: ____ Untracked: ____
- [ ] Full changed-file list pasted or saved to a named evidence file, grouped by area: text/data scripts, `src/` code, `src/data/` tables, `graphics/` starter sprites, anything else. Group counts shown.
  - Evidence file: ____
- [ ] Every changed file is attributable to one of the four scripts or to a hand edit declared in section 3e. Any file that cannot be attributed is named and investigated before the batch is called done.
- [ ] Build artifacts are not counted as source changes: ROM, object files, generated graphics (`.4bpp`, `.lz`), save files, and screenshots are either gitignored (quote the matching `.gitignore` lines) or listed separately as artifacts. If the ROM shows up as an untracked file in the tree, that is recorded here and it stays uncommitted and unhosted.
  - Evidence: ____
- [ ] `git diff --stat` tail quoted: files changed, insertions, deletions. Binary sprite changes show as binary in the stat; their count is stated separately so the line counts are not misread.
  - Evidence: ____
- [ ] No file outside the build tree was modified by the apply step. Design docs and scripts in `~/workspace/pokemon-emerald-demoted/` are inputs; if any changed during the run, the change is named and explained.
  - Evidence: ____

## 9. 🩹 Patch feasibility

The deliverable shape is a patch applied to a clean copy, never a hosted ROM (`CONCEPT.md` Phase 0, `BUILD-RESEARCH.md`). Feasibility must be proven, not assumed, because the edited ROM is built from pokeemerald-expansion source and may not line up byte for byte with a retail Emerald ROM.

- [ ] Patch base identified exactly: which clean file the patch is made against (clean expansion build from section 2, or a clean Emerald copy Git-FED supplies), with that base file's size and SHA-256 quoted. "A clean Emerald" with no hash is not an identified base.
  - Base: ____ Size: ____ SHA-256: ____
- [ ] If the intended base is a retail Emerald copy, the size/hash relationship between the retail base and the expansion-built edited ROM is stated plainly. If they differ in size or layout so a standard patch cannot transform one into the other, that is reported as the finding, with numbers, and the fallback (patch against the clean expansion build, or source-level distribution) is put to Git-FED. The fallback is never "just host the ROM."
- [ ] Patch format named (for example BPS or UPS) and the tool used to create it named with version.
  - Format: ____ Tool: ____
- [ ] Patch created locally from clean base to edited ROM. Patch file path, size in bytes, and SHA-256 recorded.
  - Patch path: ____ Size: ____ SHA-256: ____
- [ ] Patch size sanity: patch is meaningfully smaller than the edited ROM, or the reason it is not (large sprite/text churn across the whole ROM) is explained with the two sizes side by side. A patch the same size as the ROM is a red flag that it embeds most of the ROM.
  - Patch bytes: ____ Edited ROM bytes: ____
- [ ] Round-trip proof: patch applied to a fresh copy of the clean base in a scratch folder, producing a file whose SHA-256 equals the edited ROM SHA-256 from section 5, byte for byte. Both hashes quoted. This is the only proof the patch works.
  - Result SHA-256: ____ Matches edited ROM: yes / no
- [ ] Wrong-base behavior checked: applying the patch to a deliberately wrong or truncated base fails loudly or is rejected by the tool's checksum, rather than silently producing a broken ROM. Tool output quoted.
  - Evidence: ____
- [ ] Patch contains no hosted-ROM shortcut: the patch file is the only game artifact proposed for sharing, and only with Git-FED's approval to share it. Creating the patch locally is not approval to post it anywhere.
- [ ] Player instructions drafted only if Git-FED asks for release prep: base copy required, patch tool, apply steps, expected result hash. No instructions are published as part of this QA pass.

FAIL examples: patch made against an unidentified base, round-trip hash mismatch, patch size equal to ROM size with no explanation, feasibility asserted from tool choice alone with no round-trip.

## 10. 🚫 Never hosted

Hard rule for every stage above, restated as its own gate so it gets signed, not assumed.

- [ ] The edited ROM was not uploaded, hosted, posted, attached, or linked anywhere: no file host, no repository, no space/site, no chat attachment, no cloud drive share, no workers.dev or other public URL. Local workspace paths only.
- [ ] The clean ROM and any retail base copy were likewise never uploaded or shared. Hashes and sizes may be reported; the files may not move.
- [ ] No repository commit contains the ROM, save files, or savestates. Verified against the section 8 changed-file list.
- [ ] Screenshots and this checklist are the only visual/document evidence proposed for showing Git-FED, and showing them happens in chat or a place he directs, not by public posting.
- [ ] If a patch is ever shared, it is shared only on Git-FED's explicit order for that specific share, to the specific place he names. This checklist grants no sharing permission.
- [ ] Any accidental exposure, if it ever happens, is reported immediately with what file, where, and when, and taken down first and explained second. Silence is the failure.

Sign-off line for this section, filled by whoever ran the build: "ROM stayed local, nothing hosted." Name/date: ____

## 📋 Evidence bundle and final report shape

One folder or one report containing, in order:

- [ ] Install evidence (section 1): commit, version, toolchain lines.
- [ ] Clean build log tail, clean ROM size and hashes, clean title screenshot with pixel numbers.
- [ ] Four script runs: check output, apply output, warnings verbatim, idempotence lines.
- [ ] Edited build log tail, new-warnings comparison.
- [ ] Edited ROM size and hashes beside the clean ones, difference arithmetic shown.
- [ ] Screenshot set with per-file 240x160, non-black %, unique colors, and visual-read notes.
- [ ] Hydro Cannon flag: warning verbatim, grep count, decision recorded.
- [ ] git status counts: total, modified/staged/untracked breakdown, grouped file list, diff stat tail.
- [ ] Patch feasibility: base identified by hash, format and tool, patch size and hash, round-trip hash match, wrong-base behavior.
- [ ] Never-hosted sign-off line.
- [ ] Open items list: anything skipped, deferred, placeholder, or awaiting Git-FED's call, named plainly. An empty open-items list must be written as "none" explicitly, not left blank.

Final verdict wording, pick exactly one and support it with the bundle:

- PASS: every section passed with evidence attached.
- PASS WITH OPEN ITEMS: build and screenshots proven, named items (for example Hydro Cannon decision, placeholder icons, Wally skipped) still open.
- FAIL: at least one gate failed; the failing gate and its evidence line are quoted first in the report.
- NOT VERIFIED: evidence missing for a claimed result; the missing evidence is named. This is the default verdict for any claim without its line, count, hash, or screenshot attached.
