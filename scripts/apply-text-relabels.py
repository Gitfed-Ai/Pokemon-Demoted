#!/usr/bin/env python3
"""Apply Pokemon Emerald Demoted text relabels to pokeemerald-expansion.

Source of truth: TEXT-RELABELS.md (18 type->class names, stat labels
Strength/Armor/Mind/Will/Agility, Pokemon Center->Guild Hall,
trainer->guild member, catch->invite) and BUILD-RESEARCH.md (where each
target lives). Validated against the tree at
build/pokeemerald-expansion, commit e123b160, Dec 28 2026.

Governing rule from TEXT-RELABELS.md: type word = elemental affinity,
class name = the job a person chooses. This script therefore renames
only the type *display-name table* (the skill-family label shown in
move info / summary / Pokedex search) and curated safe strings. It
never blanket-replaces type words, "trainer", or "catch" in prose:
effectiveness/immunity/weather text, code identifiers, comments,
item catch-rate text, fishing/pet/safari text, and "caught in a web"
style lines all keep their old wording on purpose.

Length limits found in this tree (the reason two non-text lines move):
  * include/constants/global.h: TYPE_NAME_LENGTH 8, and
    include/data.h: struct TypeInfo.name[TYPE_NAME_LENGTH + 1].
    8 of 18 class names exceed 8 chars (Geomancer/Alchemist/Enchanter
    9, Pyromancer/Cryomancer/Stormblade/Juggernaut 10, Necromancer 11,
    Dragon Knight 13). Script bumps TYPE_NAME_LENGTH 8 -> 13.
  * struct TypeInfo.generic[17] holds "a NORMAL move" style fallback
    move names. "a DRAGON KNIGHT skill" is 22 chars, so generic
    17 -> 24. No other code reads TYPE_NAME_LENGTH (grep-verified:
    only the define and the struct field), and generic is only copied
    into battle text buffers, so both bumps are contained. The UI
    boxes that print the name (summary type field, battle move info,
    Pokedex search list) still need screenshot proof for Necromancer
    and Dragon Knight; a name that fits the struct can still clip a
    fixed-width box. Do not shorten Dragon Knight to Dragon: Dragon
    is the affinity word.
  * TYPE_NONE ("None"), TYPE_MYSTERY ("???") and TYPE_STELLAR
    ("Stellar") have no class in TEXT-RELABELS.md and are left alone.
    Stellar is flagged in the report, not renamed.

Stat labels keep the case style of each site: Title case in
src/battle_message.c gStatNamesTable (battle stat-change messages),
ALL CAPS in src/strings.c (summary screen, level-up window, vitamin
text). Width warning: summary stat labels sit in 42px (left) and
36px (right) windows (src/pokemon_summary_screen.c PrintPageNames-
AndStats); STRENGTH (8) and AGILITY (7) are longer than ATTACK (6)
and SPEED (5) and must be screenshot-checked. If they clip, split
the summary constants from the vitamin/level-up constants and use
the short forms STR/ARM/MND/WIL/AGI from TEXT-RELABELS.md Table 2 on
the summary screen only; do not shorten everywhere.

Scopes and validated counts (old-string occurrences, Dec 28 2026):
  A. Types: 18 .name + 18 .generic in src/data/types_info.h,
     + TYPE_NAME_LENGTH and generic[17] bumps.        38 edits
  B. Stats: 5 in src/battle_message.c, 12 in src/strings.c.
     (easy_chat "ATTACK" vocab word deliberately excluded.) 17 edits
  C. POKéMON CENTER(S) -> GUILD HALL(S): display strings in
     src/**/*.c, src/**/*.h, data/**/*.inc, data/event_scripts.s,
     excluding src/data/text/gift_ribbon_descriptions.h (real-world
     POKéMON CENTER TOKYO/OSAKA/NAGOYA/NY ribbon text). GUILD HALL
     is shorter than POKéMON CENTER, so no line grows. 33 occurrences
     (25 singular + 8 plural) in 24 files.
  D. Trainer -> guild member, curated safe strings only:
     src/strings.c TRAINER CARD -> GUILD CARD (3, shorter),
     TRAINERS -> GUILD MEMBERS (1), TRAINER -> GUILD MEMBER (13);
     plus 3 exact battle strings in src/battle_message.c.
     Dialogue-wide trainer (1,139 occurrences in .string lines
     across data/) is NOT in the default scope: GUILD MEMBER is
     5 chars longer than TRAINER and Emerald dialogue lines break
     manually (\\n/\\l, no auto-wrap), so a blanket pass overflows
     text boxes. It is available behind --include-dialogue-trainer
     for a later pass that reflows lines, and the dry-run reports
     its count either way. Code identifiers/comments (1,284 lines
     mention Trainer/trainer in src+data) are never touched.
  E. Catch -> invite, exact recruitment strings only, all in
     src/battle_message.c: dodged-ball, appeared-caught, Gotcha
     (player + Wally), box-full, and the Catch/Don't catch prompt.
     Excluded as unsafe: sticky web / vortex "caught", item
     catch-rate descriptions, safari/fishing/pet text, Pokedex
     caught-species text, and all dialogue catch lines (356 lines
     mention catch/caught in src+data; most are story rewrites,
     not relabels). These 6 strings may become unreachable once
     catching is removed; relabeling them now keeps any reachable
     path on-vocabulary.

Safety:
  * Default mode is a dry-run check. Nothing is written without
    --apply. Do not run --apply while a clean build is running in
    the same tree.
  * Two-phase: every rule is validated against in-memory copies
    first; one missing/ambiguous target aborts the whole run with
    no partial edit.
  * Idempotent: a rule whose old string is gone and new string is
    present counts as already-applied, not missing.
  * --apply writes via temp file + os.replace per file. No backup
    file is left in the tree; `git diff` is the backup.
  * Patch-only project: this script edits local source text only.
    No posting, upload, or repository action.

Usage:
  python3 apply-text-relabels.py            # dry-run check (default)
  python3 apply-text-relabels.py --apply    # write the relabels
  python3 apply-text-relabels.py --apply --include-dialogue-trainer
  python3 apply-text-relabels.py --root /path/to/pokeemerald-expansion
"""

import argparse
import os
import re
import sys
from pathlib import Path

# ---------------------------------------------------------------- types
# (old .name, class name, old .generic, new .generic)
# Generic is the fallback move name: "used a FIRE move!" becomes
# "used a PYROMANCER skill!". Article fixed per class name.
TYPES = [
    ("Normal",   "Warrior",       "a NORMAL move",    "a WARRIOR skill"),
    ("Fighting", "Brawler",       "a FIGHTING move",  "a BRAWLER skill"),
    ("Flying",   "Dragoon",       "a FLYING move",    "a DRAGOON skill"),
    ("Poison",   "Alchemist",     "a POISON move",    "an ALCHEMIST skill"),
    ("Ground",   "Geomancer",     "a GROUND move",    "a GEOMANCER skill"),
    ("Rock",     "Juggernaut",    "a ROCK move",      "a JUGGERNAUT skill"),
    ("Bug",      "Ranger",        "a BUG move",       "a RANGER skill"),
    ("Ghost",    "Necromancer",   "a GHOST move",     "a NECROMANCER skill"),
    ("Steel",    "Knight",        "a STEEL move",     "a KNIGHT skill"),
    ("Fire",     "Pyromancer",    "a FIRE move",      "a PYROMANCER skill"),
    ("Water",    "Cleric",        "a WATER move",     "a CLERIC skill"),
    ("Grass",    "Druid",         "a GRASS move",     "a DRUID skill"),
    ("Electric", "Stormblade",    "an ELECTRIC move", "a STORMBLADE skill"),
    ("Psychic",  "Psion",         "a PSYCHIC move",   "a PSION skill"),
    ("Ice",      "Cryomancer",    "an ICE move",      "a CRYOMANCER skill"),
    ("Dragon",   "Dragon Knight", "a DRAGON move",    "a DRAGON KNIGHT skill"),
    ("Dark",     "Assassin",      "a DARK move",      "an ASSASSIN skill"),
    ("Fairy",    "Enchanter",     "a FAIRY move",     "an ENCHANTER skill"),
]
TYPE_NAME_LENGTH_NEW = 13   # len("Dragon Knight")
GENERIC_SIZE_NEW = 24       # len("a DRAGON KNIGHT skill") + 1

# ---------------------------------------------------------------- stats
# (file, constant name, old label, new label) -- anchored to the
# constant so identical labels elsewhere can never be hit.
STATS = [
    ("src/battle_message.c", "sText_Attack",    "Attack",   "Strength"),
    ("src/battle_message.c", "sText_Defense",   "Defense",  "Armor"),
    ("src/battle_message.c", "sText_Speed",     "Speed",    "Agility"),
    ("src/battle_message.c", "sText_SpAttack",  "Sp. Atk",  "Mind"),
    ("src/battle_message.c", "sText_SpDefense", "Sp. Def",  "Will"),
    ("src/strings.c", "gText_SpAtk3",   "SP. ATK", "MIND"),
    ("src/strings.c", "gText_SpDef3",   "SP. DEF", "WILL"),
    ("src/strings.c", "gText_Attack3",  "ATTACK",  "STRENGTH"),
    ("src/strings.c", "gText_Defense3", "DEFENSE", "ARMOR"),
    ("src/strings.c", "gText_SpAtk4",   "SP. ATK", "MIND"),
    ("src/strings.c", "gText_SpDef4",   "SP. DEF", "WILL"),
    ("src/strings.c", "gText_Speed2",   "SPEED",   "AGILITY"),
    ("src/strings.c", "gText_Attack",   "ATTACK",  "STRENGTH"),
    ("src/strings.c", "gText_Defense",  "DEFENSE", "ARMOR"),
    ("src/strings.c", "gText_Speed",    "SPEED",   "AGILITY"),
    ("src/strings.c", "gText_SpAtk",    "SP. ATK", "MIND"),
    ("src/strings.c", "gText_SpDef",    "SP. DEF", "WILL"),
]

# ------------------------------------------------- exact battle strings
# Trainer (3) and catch->invite (6), all src/battle_message.c.
# Wording follows TEXT-RELABELS.md Table 3: people join / decline,
# never caught; the other side is a guild member.
BATTLE_EXACT = [
    # trainer -> guild member
    ("No! There's no running from a Trainer battle!",
     "No! There's no running from a duel!"),
    ("The Trainer blocked your Poké Ball!",
     "The guild member blocked your invitation!"),
    ("became fully charged due to its bond with its trainer!",
     "became fully charged due to its bond with its partner!"),
    # catch -> invite / joined / declined
    ("It dodged your thrown Poké Ball! This Pokémon can't be caught!",
     "They declined your invitation! This person can't be invited!"),
    ("Aww! It appeared to be caught!",
     "Aww! They almost joined!"),
    ("Gotcha! {B_DEF_NAME} was caught!{WAIT_SE}{PLAY_BGM MUS_CAUGHT}\\p",
     "{B_DEF_NAME} joined the company!{WAIT_SE}{PLAY_BGM MUS_CAUGHT}\\p"),
    ("Gotcha! {B_DEF_NAME} was caught!{WAIT_SE}{PLAY_BGM MUS_CAUGHT}{PAUSE 127}",
     "{B_DEF_NAME} joined the company!{WAIT_SE}{PLAY_BGM MUS_CAUGHT}{PAUSE 127}"),
    ("The Box is full! You can't catch any more!",
     "The roster is full! You can't invite any more!"),
    ("Catch\\nDon't catch",
     "Invite\\nDon't invite"),
]

# ------------------------------------------------------- scoped regexes
# (label, file-glob scope, [(pattern, replacement, expected count)])
# Counts validated Dec 28 2026 on commit e123b160. A count mismatch
# aborts: the tree changed under the script and a human re-checks.
CENTER_SCOPE_EXCLUDE = {"src/data/text/gift_ribbon_descriptions.h"}
CENTER_RULES = [  # plural first, then singular (possessive rides along)
    (r"POKéMON CENTERS\b", "GUILD HALLS", 8),
    (r"POKéMON CENTER\b",  "GUILD HALL", 23),
]
TRAINER_STRINGS_RULES = [  # src/strings.c only, card first (shorter)
    (r"\bTRAINER CARD\b", "GUILD CARD", 3),
    (r"\bTRAINERS\b",     "GUILD MEMBERS", 1),
    (r"\bTRAINER\b",      "GUILD MEMBER", 13),
]
# Optional dialogue-wide pass (--include-dialogue-trainer), .string
# lines in data/ only, quoted part only. POKéMON TRAINER(S) first so
# it never becomes "POKéMON GUILD MEMBER" (TEXT-RELABELS.md forbids).
DIALOGUE_TRAINER_RULES = [
    (r"POKéMON TRAINERS\b", "GUILD MEMBERS", 10),
    (r"POKéMON TRAINER\b",  "GUILD MEMBER", 24),
    (r"\bTRAINERS\b",       "GUILD MEMBERS", 376),   # 386 - 10 above
    (r"\bTRAINER\b",        "GUILD MEMBER", 724),    # 750 - 24 above
    (r"\bTrainers\b",       "Guild Members", 3),
    (r"\bTrainer\b",        "Guild Member", 1),
]

UNSAFE_NOTES = [
    "TYPE_STELLAR 'Stellar' has no class in TEXT-RELABELS.md: left as-is.",
    "Type words in effectiveness/immunity/weather/STAB prose: untouched "
    "(affinity language). Only the gTypesInfo display table renames.",
    "gift_ribbon_descriptions.h POKéMON CENTER TOKYO/OSAKA/NAGOYA/NY: "
    "real-world places, excluded from Guild Hall scope.",
    "Dialogue trainer: 1,139 occurrences not in default scope "
    "(+5 chars each, manual line breaks overflow). "
    "Use --include-dialogue-trainer only with a line-reflow pass.",
    "Catch dialogue/items/safari/fishing/pet text: untouched. Only the "
    "6 exact battle recruitment strings relabel. Sticky-web/vortex "
    "'caught' stays.",
    "Summary STRENGTH/AGILITY in 42px/36px windows and Necromancer/"
    "Dragon Knight in type boxes: screenshot proof required after apply.",
    "BATTLE TRAINERS -> BATTLE GUILD MEMBERS (src/strings.c): check "
    "that menu label width on screen.",
]


class Abort(Exception):
    pass


def load(root, rel, cache):
    if rel not in cache:
        path = root / rel
        if not path.is_file():
            raise Abort(f"missing file: {rel}")
        cache[rel] = path.read_text(encoding="utf-8")
    return cache[rel]


def exact_rule(cache, root, rel, old, new, label, report):
    """Replace one exact string, expected exactly once (or already done)."""
    text = load(root, rel, cache)
    n_old, n_new = text.count(old), text.count(new)
    if n_old == 1:
        cache[rel] = text.replace(old, new, 1)
        report.append((label, rel, 1, "apply"))
    elif n_old == 0 and n_new >= 1:
        report.append((label, rel, 0, "already-applied"))
    else:
        raise Abort(f"{label} in {rel}: old x{n_old}, new x{n_new} "
                    f"(expected old x1): {old!r}")


def regex_scope(cache, root, files, rules, label, report):
    """Apply ordered regex rules across a file scope, count-checked."""
    for pattern, repl, expected in rules:
        total = 0
        touched = 0
        for rel in files:
            text = load(root, rel, cache)
            new_text, n = re.subn(pattern, repl, text)
            if n:
                cache[rel] = new_text
                total += n
                touched += 1
        if total == expected:
            report.append((f"{label}: {pattern} -> {repl}",
                           f"{touched} files", total, "apply"))
        elif total == 0:
            report.append((f"{label}: {pattern} -> {repl}",
                           "0 files", 0, "already-applied? verify"))
        else:
            raise Abort(f"{label} {pattern}: found {total}, "
                        f"expected {expected}; tree changed, re-validate")


def dialogue_trainer(cache, root, apply_it, report):
    """Count (and optionally apply) trainer in data .string lines.

    Only the quoted part of each .string line is touched, so script
    labels and comments containing TRAINER are never hit.
    """
    files = sorted(
        str(p.relative_to(root))
        for p in (root / "data").rglob("*.inc"))
    files.append("data/event_scripts.s")
    counts = [0] * len(DIALOGUE_TRAINER_RULES)
    for rel in files:
        text = load(root, rel, cache)
        out_lines = []
        for line in text.split("\n"):
            if ".string" in line:
                m = re.search(r'"(.*)"', line)
                if m:
                    body = m.group(1)
                    for i, (pattern, repl, _exp) in enumerate(
                            DIALOGUE_TRAINER_RULES):
                        body, n = re.subn(pattern, repl, body)
                        counts[i] += n
                    if apply_it:
                        line = line[:m.start(1)] + body + line[m.end(1):]
            out_lines.append(line)
        if apply_it:
            cache[rel] = "\n".join(out_lines)
    for (pattern, repl, expected), got in zip(DIALOGUE_TRAINER_RULES, counts):
        status = "apply" if apply_it else "NOT applied (flag off)"
        if got != expected and not (apply_it and got == 0):
            raise Abort(f"dialogue trainer {pattern}: found {got}, "
                        f"expected {expected}; tree changed, re-validate")
        report.append((f"dialogue trainer: {pattern} -> {repl}",
                       "data .string lines", got, status))


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--apply", action="store_true",
                    help="write changes (default: dry-run check only)")
    ap.add_argument("--include-dialogue-trainer", action="store_true",
                    help="also relabel trainer in all data dialogue "
                         "(overflows manual line breaks; reflow needed)")
    ap.add_argument("--root", default=str(
        Path(__file__).resolve().parent / "build" / "pokeemerald-expansion"),
        help="pokeemerald-expansion tree root")
    args = ap.parse_args()
    root = Path(args.root)
    if not (root / "src/data/types_info.h").is_file():
        print(f"ABORT: no pokeemerald-expansion tree at {root}",
              file=sys.stderr)
        return 2

    # Length guards before touching anything.
    for _old, cls, _og, new_generic in TYPES:
        assert len(cls) <= TYPE_NAME_LENGTH_NEW, cls
        assert len(new_generic) < GENERIC_SIZE_NEW, new_generic

    cache, report = {}, []
    try:
        # A. length bumps, then type display names
        exact_rule(cache, root, "include/constants/global.h",
                   "#define TYPE_NAME_LENGTH 8",
                   f"#define TYPE_NAME_LENGTH {TYPE_NAME_LENGTH_NEW}",
                   "TYPE_NAME_LENGTH 8->13", report)
        exact_rule(cache, root, "include/data.h",
                   "u8 generic[17];", f"u8 generic[{GENERIC_SIZE_NEW}];",
                   "TypeInfo.generic[17]->[24]", report)
        for old, cls, old_g, new_g in TYPES:
            exact_rule(cache, root, "src/data/types_info.h",
                       f'.name = _("{old}"),', f'.name = _("{cls}"),',
                       f"type name {old}->{cls}", report)
            exact_rule(cache, root, "src/data/types_info.h",
                       f'.generic = _("{old_g}"),',
                       f'.generic = _("{new_g}"),',
                       f"type generic {old}->{cls}", report)

        # B. stat labels, anchored to constant names
        for rel, const, old, new in STATS:
            exact_rule(cache, root, rel,
                       f'{const}[] = _("{old}")',
                       f'{const}[] = _("{new}")',
                       f"stat {const} {old}->{new}", report)

        # C. Pokemon Center -> Guild Hall (scoped display strings)
        center_files = sorted(
            str(p.relative_to(root))
            for pat in ("src/**/*.c", "src/**/*.h", "data/**/*.inc")
            for p in root.glob(pat))
        center_files.append("data/event_scripts.s")
        center_files = [f for f in center_files
                        if f not in CENTER_SCOPE_EXCLUDE]
        regex_scope(cache, root, center_files, CENTER_RULES,
                    "Guild Hall", report)

        # D. trainer -> guild member, curated
        regex_scope(cache, root, ["src/strings.c"],
                    TRAINER_STRINGS_RULES, "guild member (strings.c)",
                    report)
        # E. exact battle strings (trainer 3 + catch->invite 6)
        for old, new in BATTLE_EXACT:
            exact_rule(cache, root, "src/battle_message.c", old, new,
                       f"battle string: {old[:44]}...", report)

        # D2. dialogue-wide trainer: count always, apply only on flag
        dialogue_trainer(cache, root, args.include_dialogue_trainer,
                         report)
    except Abort as e:
        print(f"ABORT, nothing written: {e}", file=sys.stderr)
        return 1

    changed = []
    for rel, text in sorted(cache.items()):
        if text != (root / rel).read_text(encoding="utf-8"):
            changed.append(rel)

    total = sum(n for _l, _w, n, s in report if s == "apply")
    print(f"{'APPLY' if args.apply else 'DRY-RUN'}: {total} replacements "
          f"validated, {len(changed)} files would change"
          f"{'' if args.apply else ' (nothing written)'}")
    for label, where, n, status in report:
        print(f"  [{status:>22}] x{n:<4} {label}  ({where})")
    print("Unsafe / deliberately untouched:")
    for note in UNSAFE_NOTES:
        print(f"  - {note}")

    if args.apply:
        for rel in changed:
            path = root / rel
            tmp = path.with_suffix(path.suffix + ".tmp-relabel")
            tmp.write_text(cache[rel], encoding="utf-8")
            os.replace(tmp, path)
        print(f"Wrote {len(changed)} files. Next: build, then screenshot "
              "summary stats, type boxes (Necromancer/Dragon Knight), "
              "Guild Hall nurse, and the invite prompt.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
