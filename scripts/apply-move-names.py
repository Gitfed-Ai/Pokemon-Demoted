#!/usr/bin/env python3
"""Apply Pokemon Emerald Demoted move skill names to pokeemerald-expansion.

Source of truth: MOVE-SKILL-NAMES.md (51 distinct skills: Treecko/Torchic/
Mudkip level-up lines + 8 HMs). Names over the doc's 12-character cap use
the shorter alternative flagged in that file.

Target: src/data/moves_info.h, table gMovesInfo. Only the `.name` string
of each listed MOVE_* entry changes. Constants, learnsets, TMs, scripts,
and descriptions are untouched.

Safety:
  * Default mode is a dry-run check. Nothing is written without --apply.
  * Every entry is anchored to its MOVE_* constant, so a name string that
    also appears in a description or another entry can never be hit.
  * All 51 entries are validated before any write. One missing or
    ambiguous entry aborts the whole run with no partial edit.
  * Idempotent: an entry already carrying its new name counts as
    already-applied, not missing, so re-running is safe.
  * Length cap enforced: 12 chars (MOVE-SKILL-NAMES.md rule). The engine
    limit in this tree is MOVE_NAME_LENGTH 16
    (include/constants/global.h), so 12 is the stricter bound.
  * New names are checked for duplicates inside the 51 and for collisions
    with other moves already in the table. A collision is a loud warning
    (fatal with --strict), because the doc mapping is the authority and
    a duplicate display name does not break the build.
  * --apply writes via a temp file + os.replace in the same directory.
    No backup file is left in the tree; `git diff` is the backup.

Usage:
  python3 apply-move-names.py            # dry-run check (default)
  python3 apply-move-names.py --apply    # write the renames
  python3 apply-move-names.py --apply --strict
  python3 apply-move-names.py --root /path/to/pokeemerald-expansion
"""

import argparse
import os
import re
import sys
import tempfile
from pathlib import Path

MAX_NAME_LEN = 12  # MOVE-SKILL-NAMES.md cap; engine MOVE_NAME_LENGTH is 16.

# (MOVE_* constant, name in MOVE-SKILL-NAMES.md, actual .name string in
#  moves_info.h, new skill name, job/class)
# The doc name and the source string differ only for Sand-Attack: this
# tree already spells it "Sand Attack", which is also the target name,
# so that entry is a no-op. 9 doc names were flagged over 12 chars; the
# shorter alternative is used for each: Foresight Eye->Foresight,
# Takedown Rush->Takedown, Strength Feat->Strength,
# Flash Lantern->Flash Glow, Leafblade Arc->Leaf Blade,
# Tidal Crossing->Tide Cross, Waterfall Climb->Falls Climb,
# Bulk Up Stance->Bulk Up, Shadow Pursuit->Pursuit Mark.
RENAMES = [
    # Warrior (Normal)
    ("MOVE_POUND", "Pound", "Pound", "Pound Strike", "Warrior"),
    ("MOVE_LEER", "Leer", "Leer", "Leer Glare", "Warrior"),
    ("MOVE_QUICK_ATTACK", "Quick Attack", "Quick Attack", "Swift Attack", "Warrior"),
    ("MOVE_SCREECH", "Screech", "Screech", "Screech Cry", "Warrior"),
    ("MOVE_SLAM", "Slam", "Slam", "Slam Impact", "Warrior"),
    ("MOVE_FALSE_SWIPE", "False Swipe", "False Swipe", "False Swipe", "Warrior"),
    ("MOVE_SCRATCH", "Scratch", "Scratch", "Scratch Claw", "Warrior"),
    ("MOVE_GROWL", "Growl", "Growl", "Growl Roar", "Warrior"),
    ("MOVE_FOCUS_ENERGY", "Focus Energy", "Focus Energy", "Focus Spirit", "Warrior"),
    ("MOVE_SLASH", "Slash", "Slash", "Slash Arc", "Warrior"),
    ("MOVE_TACKLE", "Tackle", "Tackle", "Tackle Rush", "Warrior"),
    ("MOVE_BIDE", "Bide", "Bide", "Bide Stance", "Warrior"),
    ("MOVE_FORESIGHT", "Foresight", "Foresight", "Foresight", "Warrior"),
    ("MOVE_TAKE_DOWN", "Take Down", "Take Down", "Takedown", "Warrior"),
    ("MOVE_PROTECT", "Protect", "Protect", "Protect Ward", "Warrior"),
    ("MOVE_ENDEAVOR", "Endeavor", "Endeavor", "Endeavor Vow", "Warrior"),
    ("MOVE_CUT", "Cut", "Cut", "Cut Trail", "Warrior (HM01)"),
    ("MOVE_STRENGTH", "Strength", "Strength", "Strength", "Warrior (HM04)"),
    ("MOVE_FLASH", "Flash", "Flash", "Flash Glow", "Warrior (HM05)"),
    # Druid (Grass)
    ("MOVE_ABSORB", "Absorb", "Absorb", "Absorb Sap", "Druid"),
    ("MOVE_MEGA_DRAIN", "Mega Drain", "Mega Drain", "Mega Siphon", "Druid"),
    ("MOVE_GIGA_DRAIN", "Giga Drain", "Giga Drain", "Giga Siphon", "Druid"),
    ("MOVE_LEAF_BLADE", "Leaf Blade", "Leaf Blade", "Leaf Blade", "Druid"),
    # Pyromancer (Fire)
    ("MOVE_EMBER", "Ember", "Ember", "Ember Sigil", "Pyromancer"),
    ("MOVE_FIRE_SPIN", "Fire Spin", "Fire Spin", "Fire Vortex", "Pyromancer"),
    ("MOVE_FLAMETHROWER", "Flamethrower", "Flamethrower", "Flamethrower", "Pyromancer"),
    ("MOVE_FIRE_PUNCH", "Fire Punch", "Fire Punch", "Fire Punch", "Pyromancer"),
    ("MOVE_BLAZE_KICK", "Blaze Kick", "Blaze Kick", "Blaze Kick", "Pyromancer"),
    # Cleric (Water)
    ("MOVE_WATER_GUN", "Water Gun", "Water Gun", "Water Bolt", "Cleric"),
    ("MOVE_WHIRLPOOL", "Whirlpool", "Whirlpool", "Whirlpool", "Cleric"),
    ("MOVE_HYDRO_PUMP", "Hydro Pump", "Hydro Pump", "Hydro Cannon", "Cleric"),
    ("MOVE_MUDDY_WATER", "Muddy Water", "Muddy Water", "Muddy Water", "Cleric"),
    ("MOVE_SURF", "Surf", "Surf", "Tide Cross", "Cleric (HM03)"),
    ("MOVE_WATERFALL", "Waterfall", "Waterfall", "Falls Climb", "Cleric (HM07)"),
    ("MOVE_DIVE", "Dive", "Dive", "Dive Descent", "Cleric (HM08)"),
    # Brawler (Fighting)
    ("MOVE_DETECT", "Detect", "Detect", "Detect Guard", "Brawler"),
    ("MOVE_DOUBLE_KICK", "Double Kick", "Double Kick", "Double Kick", "Brawler"),
    ("MOVE_BULK_UP", "Bulk Up", "Bulk Up", "Bulk Up", "Brawler"),
    ("MOVE_SKY_UPPERCUT", "Sky Uppercut", "Sky Uppercut", "Sky Uppercut", "Brawler"),
    ("MOVE_ROCK_SMASH", "Rock Smash", "Rock Smash", "Rock Smash", "Brawler (HM06)"),
    # Geomancer (Ground)
    ("MOVE_SAND_ATTACK", "Sand-Attack", "Sand Attack", "Sand Attack", "Geomancer"),
    ("MOVE_MUD_SLAP", "Mud-Slap", "Mud-Slap", "Mud Slap", "Geomancer"),
    ("MOVE_MUD_SPORT", "Mud Sport", "Mud Sport", "Mud Sport", "Geomancer"),
    ("MOVE_MUD_SHOT", "Mud Shot", "Mud Shot", "Mud Volley", "Geomancer"),
    ("MOVE_EARTHQUAKE", "Earthquake", "Earthquake", "Earthquake", "Geomancer"),
    # Dragoon (Flying)
    ("MOVE_PECK", "Peck", "Peck", "Lance Peck", "Dragoon"),
    ("MOVE_MIRROR_MOVE", "Mirror Move", "Mirror Move", "Mirror Reply", "Dragoon"),
    ("MOVE_FLY", "Fly", "Fly", "Fly Passage", "Dragoon (HM02)"),
    # Assassin (Dark), Psion (Psychic), Ranger (Bug)
    ("MOVE_PURSUIT", "Pursuit", "Pursuit", "Pursuit Mark", "Assassin"),
    ("MOVE_AGILITY", "Agility", "Agility", "Agility Step", "Psion"),
    ("MOVE_FURY_CUTTER", "Fury Cutter", "Fury Cutter", "Fury Cutter", "Ranger"),
]

ENTRY_RE = re.compile(
    r'\[(MOVE_[A-Z0-9_]+)\]\s*=\s*\{\s*\.name\s*=\s*COMPOUND_STRING\("([^"]*)"\)'
)


def entry_pattern(constant, name):
    """Regex for one anchored entry: [MOVE_X] = { .name = COMPOUND_STRING("name")"""
    return re.compile(
        r"(\[" + re.escape(constant) + r"\]\s*=\s*\{\s*\.name\s*=\s*"
        r'COMPOUND_STRING\(")' + re.escape(name) + r'("\))'
    )


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--apply", action="store_true",
                    help="write the renames (default: dry-run check only)")
    ap.add_argument("--strict", action="store_true",
                    help="treat a new-name collision with another move as fatal")
    ap.add_argument("--root", type=Path,
                    default=Path(__file__).resolve().parent
                    / "build" / "pokeemerald-expansion",
                    help="pokeemerald-expansion tree root")
    args = ap.parse_args()

    target = args.root / "src" / "data" / "moves_info.h"
    if not target.is_file():
        print(f"ERROR: target not found: {target}")
        return 2
    text = target.read_text(encoding="utf-8")

    errors, warnings = [], []

    # --- mapping self-checks: count, uniqueness, length -----------------
    if len(RENAMES) != 51:
        errors.append(f"mapping has {len(RENAMES)} entries, expected 51")
    seen_const, seen_new = {}, {}
    for constant, _doc, _src, new, _job in RENAMES:
        if constant in seen_const:
            errors.append(f"duplicate constant in mapping: {constant}")
        seen_const[constant] = True
        if new in seen_new:
            errors.append(f"duplicate new name in mapping: {new!r} "
                          f"({seen_new[new]} and {constant})")
        seen_new[new] = constant
        if len(new) > MAX_NAME_LEN:
            errors.append(f"new name over {MAX_NAME_LEN} chars: "
                          f"{constant} -> {new!r} ({len(new)})")

    # --- existing table: collision check --------------------------------
    table = {name: const for const, name in ENTRY_RE.findall(text)}
    print(f"moves_info.h: {target}")
    print(f"parsed .name entries in table: {len(table)}")
    for constant, _doc, _src, new, _job in RENAMES:
        holder = table.get(new)
        if holder is not None and holder != constant:
            warnings.append(
                f"COLLISION: {constant} -> {new!r} duplicates existing "
                f"{holder} (two moves would display as {new!r})")

    # --- per-entry validation against the source text -------------------
    ready, noop, already, missing = [], [], [], []
    for constant, doc_name, src_name, new, job in RENAMES:
        n_src = len(entry_pattern(constant, src_name).findall(text))
        n_new = (len(entry_pattern(constant, new).findall(text))
                 if new != src_name else 0)
        if src_name == new:
            (noop if n_src == 1 else missing).append((constant, doc_name, new, job))
            if n_src != 1:
                errors.append(f"{constant}: no-op name {src_name!r} found "
                              f"{n_src} times under its constant, expected 1")
        elif n_src == 1 and n_new == 0:
            ready.append((constant, doc_name, src_name, new, job))
        elif n_src == 0 and n_new == 1:
            already.append((constant, doc_name, new, job))
        else:
            missing.append((constant, doc_name, new, job))
            errors.append(f"{constant}: source {src_name!r} found {n_src}x, "
                          f"new {new!r} found {n_new}x under its constant; "
                          f"expected exactly one of them")

    print(f"\nmapping entries:            {len(RENAMES)}")
    print(f"ready to rename:            {len(ready)}")
    print(f"no-op (name kept as-is):    {len(noop)}")
    print(f"already applied:            {len(already)}")
    print(f"missing/ambiguous:          {len(missing)}")
    print(f"max new-name length:        "
          f"{max(len(r[3]) for r in RENAMES)} (cap {MAX_NAME_LEN})")
    for constant, doc_name, src_name, new, job in ready:
        note = f" [doc: {doc_name}]" if doc_name != src_name else ""
        print(f"  RENAME {constant:22s} {src_name!r} -> {new!r} "
              f"({len(new)} chars, {job}){note}")
    for constant, doc_name, new, job in noop:
        note = f" [doc spells it {doc_name!r}]" if doc_name != new else ""
        print(f"  KEEP   {constant:22s} {new!r} ({len(new)} chars, {job}){note}")
    for constant, _doc, new, job in already:
        print(f"  DONE   {constant:22s} already {new!r} ({job})")
    for w in warnings:
        print(f"\nWARNING: {w}")
    for e in errors:
        print(f"ERROR: {e}")

    if errors or (args.strict and warnings):
        print("\nABORT: nothing written.")
        return 1

    if not args.apply:
        print(f"\nDRY RUN: nothing written. Re-run with --apply to rename "
              f"{len(ready)} moves ({len(noop)} kept, {len(already)} already done).")
        return 0

    # --- apply: exactly one anchored substitution per ready entry -------
    new_text = text
    for constant, _doc, src_name, new, _job in ready:
        new_text, n = entry_pattern(constant, src_name).subn(
            lambda m: m.group(1) + new + m.group(2), new_text, count=1)
        if n != 1:
            print(f"ERROR: substitution for {constant} made {n} changes; "
                  f"aborting before write.")
            return 1

    # Post-check the in-memory result before touching disk.
    for constant, _doc, _src, new, _job in RENAMES:
        n = len(entry_pattern(constant, new).findall(new_text))
        if n != 1:
            print(f"ERROR: post-check {constant} -> {new!r} found {n}x; "
                  f"aborting before write.")
            return 1
    if len(ENTRY_RE.findall(new_text)) != len(ENTRY_RE.findall(text)):
        print("ERROR: entry count changed; aborting before write.")
        return 1

    fd, tmp = tempfile.mkstemp(dir=target.parent, prefix=".moves_info.",
                               suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="") as f:
            f.write(new_text)
        os.replace(tmp, target)
    except BaseException:
        if os.path.exists(tmp):
            os.unlink(tmp)
        raise

    print(f"\nAPPLIED: {len(ready)} renamed, {len(noop)} kept as-is, "
          f"{len(already)} already applied, 0 missing. Wrote {target}")
    print("Verify with: git -C <tree> diff --stat && git -C <tree> diff")
    return 0


if __name__ == "__main__":
    sys.exit(main())
