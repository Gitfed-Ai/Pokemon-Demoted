#!/usr/bin/env python3
"""Apply Pokemon Emerald Demoted starter people sprites to pokeemerald-expansion.

Prepared sources: sprites/starters/ (9 fronts 64x64 indexed, 9 back frame-1
64x64 RGBA; see SPRITE-STARTERS.md). Destination tree (NOT touched unless
--apply is passed):
    build/pokeemerald-expansion/graphics/pokemon/<species>/

Why this is not a plain file copy (verified against the cloned tree):
  * Front slot is anim_front.png, 64x128 = two stacked 64x64 frames
    (P_TWO_FRAME_FRONT_SPRITES TRUE). The single prepared front is
    duplicated into both frames, so the idle animation flips between
    identical frames.
  * Icon slot is icon.png, 32x64 = two stacked 32x32 frames. No icons were
    prepared, so a placeholder icon is generated from the front (bbox crop,
    nearest-neighbour fit to 32x32, duplicated) and mapped onto the species'
    existing shared icon palette (iconPalIndex in gen_3_families.h:
    Treecko line 1, Torchic line 0, Mudkip line 0). Replace with hand-drawn
    icons later; do not treat these as final art.
  * Front and back share ONE species palette (normal.pal / shiny.pal).
    Prepared front+back colour unions are 26-28 opaque colours, over the
    15+transparency GBA limit, so both are jointly median-cut quantized to
    15 colours, snapped to GBA 15-bit steps, and re-indexed to that shared
    palette. Expect some colour merging; a hand recolor pass that shares
    skin/hair/clothing shades between front and back would beat this.
  * Both graphics sets are written: default (anim_front/back/icon +
    normal/shiny.pal) and GBA-style (anim_front_gba/back_gba/icon_gba +
    normal_gba/shiny_gba.pal), because include/config/pokemon.h can flip
    P_GBA_STYLE_SPECIES_GFX / P_GBA_STYLE_SPECIES_ICONS (currently FALSE).
  * Female-difference slots in the Torchic line (torchic/backf.png,
    combusken+blaziken anim_frontf.png/backf.png, P_GENDER_DIFFERENCES
    TRUE) get the same people sprites, otherwise female Torchic-line
    people would revert to animal sprites.
  * shiny.pal / shiny_gba.pal are written identical to normal (placeholder;
    the gifted-aura variant in SPRITE-STARTERS.md is not implemented).
  * NOT touched: mega/ subfolders (Sceptile/Blaziken/Swampert Mega stay
    animal sprites until a decision is made), overworld.png,
    overworld*_normal/shiny.pal, footprint.png.

Recolor fixes (SPRITE-STARTERS.md), only with --recolor:
  * 252 Treecko (Druid greens): white top + red plaid skirt -> greens.
  * 258 Mudkip (Cleric blues): orange jacket -> sky/deep blues. Only the
    two dominant jacket oranges are remapped; hat/shading warm tones may
    remain and need a visual check.
  * Extra, not in the doc: 259 Marshtomp magenta psychic aura (#FF00F6)
    and 260 Swampert green psychic aura (#00FF00) -> Cleric blues.
  Without --recolor the script prints these as outstanding warnings and
  applies the sprites as-is. Exact source colours are asserted present;
  if a colour is missing (already recolored upstream) it warns instead
  of silently doing nothing.

Species coords: people fill the full 64x64 canvas but current
frontPicSize/backPicSize/YOffset in
src/data/pokemon/species_info/gen_3_families.h are smaller animal windows
(e.g. Torchic 32x48), which would clip them in battle. Graphics alone do
not fix that. Pass --patch-species-coords (with --apply, or with
--out-dir to preview the patched file) to set front/back (and female)
pic size to MON_COORDS_SIZE(64, 64) and YOffset to 0 for the 9 species.

Usage:
    python3 apply-starter-sprites.py                 # dry run, writes nothing
    python3 apply-starter-sprites.py --recolor       # dry run incl. recolor plan
    python3 apply-starter-sprites.py --out-dir /tmp/stage --recolor \
        --patch-species-coords                       # stage outputs, tree untouched
    python3 apply-starter-sprites.py --apply --recolor --patch-species-coords
                                                     # write into the tree (backs up first)

Requires Pillow. No posting/upload; local files only.
"""
import argparse
import collections
import pathlib
import re
import shutil
import sys
import time

try:
    from PIL import Image
except ImportError:
    sys.exit("Pillow required: pip install pillow (or use a venv that has it)")

ROOT = pathlib.Path(__file__).resolve().parent
SRC_DIR = ROOT / "sprites" / "starters"
TREE = ROOT / "build" / "pokeemerald-expansion"
GFX = TREE / "graphics" / "pokemon"
SPECIES_INFO = TREE / "src/data/pokemon/species_info/gen_3_families.h"

# num, species dir, front source, back frame-1 source, iconPalIndex, female slots
SPECIES = [
    (252, "treecko",   "252_treecko_front_rs_lass.png",
     "252_treecko_back_frame1_leaf.png", 1, []),
    (253, "grovyle",   "253_grovyle_front_rs_picnicker.png",
     "253_grovyle_back_frame1_leaf.png", 1, []),
    (254, "sceptile",  "254_sceptile_front_rs_pokemaniac.png",
     "254_sceptile_back_frame1_leaf.png", 1, []),
    (255, "torchic",   "255_torchic_front_rs_pokemon_breeder_f.png",
     "255_torchic_back_frame1_red.png", 0, ["backf.png"]),
    (256, "combusken", "256_combusken_front_rs_pokemon_breeder_m.png",
     "256_combusken_back_frame1_red.png", 0, ["anim_frontf.png", "backf.png"]),
    (257, "blaziken",  "257_blaziken_front_rs_pokemon_ranger_f.png",
     "257_blaziken_back_frame1_red.png", 0, ["anim_frontf.png", "backf.png"]),
    (258, "mudkip",    "258_mudkip_front_rs_pokemon_ranger_m.png",
     "258_mudkip_back_frame1_ruby_sapphire_brendan.png", 0, []),
    (259, "marshtomp", "259_marshtomp_front_rs_psychic_f.png",
     "259_marshtomp_back_frame1_ruby_sapphire_brendan.png", 0, []),
    (260, "swampert",  "260_swampert_front_rs_psychic_m.png",
     "260_swampert_back_frame1_ruby_sapphire_brendan.png", 0, []),
]

# Exact-colour recolor maps, applied to the front only, before quantization.
RECOLORS = {
    "treecko": {  # Druid greens: white top -> light leaf, red plaid -> deep green
        (255, 255, 255): (168, 216, 120),
        (222, 230, 238): (120, 184, 96),
        (197, 65, 65): (40, 104, 56),
        (255, 98, 90): (72, 160, 80),
    },
    "mudkip": {  # Cleric blues: orange jacket -> sky blue / light sky
        (197, 82, 74): (64, 144, 200),
        (238, 139, 82): (120, 184, 232),
    },
    "marshtomp": {(255, 0, 246): (64, 96, 216)},   # magenta aura -> blue
    "swampert": {(0, 255, 0): (64, 160, 216)},     # green aura -> blue
}
RECOLOR_NOTES = {
    "treecko": "252 Treecko Druid greens (white top, red plaid skirt)",
    "mudkip": "258 Mudkip Cleric blues (orange jacket; hat/shading may stay warm)",
    "marshtomp": "259 Marshtomp magenta psychic aura -> blue (extra, not in doc)",
    "swampert": "260 Swampert green psychic aura -> blue (extra, not in doc)",
}

# destination filename -> expected (width, height); .pal handled separately
PNG_DESTS = {
    "anim_front.png": (64, 128), "anim_front_gba.png": (64, 128),
    "back.png": (64, 64), "back_gba.png": (64, 64),
    "icon.png": (32, 64), "icon_gba.png": (32, 64),
    "anim_frontf.png": (64, 128), "backf.png": (64, 64),
}
PAL_DESTS = ["normal.pal", "normal_gba.pal", "shiny.pal", "shiny_gba.pal"]


def opaque_colors(img):
    return collections.Counter(px[:3] for px in img.convert("RGBA").getdata()
                               if px[3] > 0)


def snap_gba(rgb):
    return tuple(min(248, round(v / 8) * 8) for v in rgb)


def load_source(path, expect=(64, 64)):
    if not path.is_file():
        raise SystemExit(f"MISSING source: {path}")
    img = Image.open(path)
    if img.size != expect:
        raise SystemExit(f"BAD SIZE {path.name}: {img.size}, expected {expect}")
    colors = opaque_colors(img)
    if len(colors) > 15:
        raise SystemExit(f"TOO MANY COLOURS {path.name}: {len(colors)} opaque > 15")
    return img.convert("RGBA"), colors


def apply_recolor(img, species, enabled, warnings):
    mapping = RECOLORS.get(species)
    if not mapping:
        return img
    if not enabled:
        warnings.append(f"RECOLOR NOT APPLIED: {RECOLOR_NOTES[species]} "
                        f"(pass --recolor)")
        return img
    present = set(opaque_colors(img))
    for src in mapping:
        if src not in present:
            warnings.append(f"RECOLOR SOURCE COLOUR ABSENT in {species} front: "
                            f"#{src[0]:02X}{src[1]:02X}{src[2]:02X} "
                            f"(already recolored upstream?)")
    px = [(*mapping.get(p[:3], p[:3]), p[3]) if p[3] > 0 else p
          for p in img.getdata()]
    out = Image.new("RGBA", img.size)
    out.putdata(px)
    return out


def joint_palette(front, back):
    """Median-cut front+back opaque pixels to <=15 GBA-snapped colours."""
    pixels = [p[:3] for img in (front, back) for p in img.getdata() if p[3] > 0]
    union = set(pixels)
    if len(union) <= 15:
        return sorted(union), len(union)
    strip = Image.new("RGB", (len(pixels), 1))
    strip.putdata(pixels)
    q = strip.quantize(colors=15, method=Image.MEDIANCUT)
    raw = q.getpalette()[:45]
    palette = []
    for i in range(0, 45, 3):
        c = snap_gba(tuple(raw[i:i + 3]))
        if c not in palette:
            palette.append(c)
    return palette, len(union)


def index_image(img, palette):
    """RGBA -> mode P, index 0 = transparency, nearest palette colour."""
    out = Image.new("P", img.size, 0)
    flat = [0, 0, 0]
    for c in palette:
        flat += list(c)
    flat += [0] * (768 - len(flat))
    out.putpalette(flat)
    cache = {}
    data = []
    for p in img.getdata():
        if p[3] == 0:
            data.append(0)
            continue
        rgb = p[:3]
        if rgb not in cache:
            cache[rgb] = 1 + min(
                range(len(palette)),
                key=lambda i: sum((a - b) ** 2 for a, b in zip(rgb, palette[i])))
        data.append(cache[rgb])
    out.putdata(data)
    out.info["transparency"] = 0
    return out


def stack2(frame):
    out = Image.new("P", (frame.width, frame.height * 2), 0)
    out.putpalette(frame.getpalette())
    out.paste(frame, (0, 0))
    out.paste(frame, (0, frame.height))
    out.info["transparency"] = 0
    return out


def read_jasc_pal(path):
    lines = path.read_text().splitlines()
    assert lines[0] == "JASC-PAL" and int(lines[2]) == 16, f"bad .pal: {path}"
    return [tuple(map(int, ln.split())) for ln in lines[3:19]]


def write_jasc_pal(path, palette15):
    colors = [(0, 0, 0)] + list(palette15)
    colors += [(0, 0, 0)] * (16 - len(colors))
    path.write_text("JASC-PAL\n0100\n16\n" +
                    "".join(f"{r} {g} {b}\n" for r, g, b in colors[:16]))


def make_icon(front_rgba, icon_palette):
    """Placeholder 32x64 icon: bbox crop of front, nearest fit, duplicated,
    mapped to the shared icon palette (index 0 transparent)."""
    bbox = front_rgba.getbbox()
    crop = front_rgba.crop(bbox)
    scale = min(32 / crop.width, 32 / crop.height)
    size = (max(1, round(crop.width * scale)), max(1, round(crop.height * scale)))
    small = crop.resize(size, Image.NEAREST)
    frame_rgba = Image.new("RGBA", (32, 32), (0, 0, 0, 0))
    frame_rgba.paste(small, ((32 - size[0]) // 2, 32 - size[1]), small)
    return stack2(index_image(frame_rgba, icon_palette[1:]))


def validate_written(path, expect_size):
    img = Image.open(path)
    assert img.size == expect_size, f"{path}: size {img.size} != {expect_size}"
    assert img.mode == "P", f"{path}: mode {img.mode} != P"
    assert img.info.get("transparency") == 0, f"{path}: transparency index != 0"
    used = set(img.getdata())
    assert max(used) < 16, f"{path}: palette index {max(used)} >= 16"


def patch_species_coords(text):
    """Set front/back/female pic size 64x64, YOffset 0, for the 9 species."""
    names = [s[1].upper() for s in SPECIES]
    for name in names:
        m = re.search(rf"\[SPECIES_{name}\] =\n(.*?)(?=\n    \[SPECIES_|\Z)",
                      text, re.S)
        if not m:
            raise SystemExit(f"species block not found: SPECIES_{name}")
        block = m.group(1)
        # whole-line match: values contain commas (MON_COORDS_SIZE(48, 48),
        # ternaries), so [^,]+ would truncate mid-value
        new = re.sub(r"\.(frontPicSize|backPicSize|frontPicSizeFemale|"
                     r"backPicSizeFemale) = .+,$",
                     r".\1 = MON_COORDS_SIZE(64, 64),", block, flags=re.M)
        new = re.sub(r"\.(frontPicYOffset|backPicYOffset|frontPicYOffsetFemale|"
                     r"backPicYOffsetFemale) = .+,$",
                     r".\1 = 0,", new, flags=re.M)
        text = text[:m.start(1)] + new + text[m.end(1):]
    return text


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--apply", action="store_true",
                    help="write into the expansion tree (default: dry run)")
    ap.add_argument("--out-dir", type=pathlib.Path,
                    help="stage outputs under DIR/graphics/pokemon/... instead")
    ap.add_argument("--recolor", action="store_true",
                    help="apply Treecko/Mudkip (+psychic aura) recolor maps")
    ap.add_argument("--patch-species-coords", action="store_true",
                    help="also patch front/back pic size+YOffset to 64x64/0")
    args = ap.parse_args()
    if args.apply and args.out_dir:
        ap.error("--apply and --out-dir are mutually exclusive")

    mode = "APPLY" if args.apply else ("STAGE" if args.out_dir else "DRY-RUN")
    print(f"mode={mode} recolor={args.recolor} "
          f"patch_coords={args.patch_species_coords}")
    print(f"sources: {SRC_DIR}\ntree:    {TREE}")
    if not GFX.is_dir():
        raise SystemExit(f"destination graphics dir missing: {GFX} (clone done?)")

    warnings, plan = [], []
    for num, species, front_name, back_name, icon_pal, female in SPECIES:
        front, fc = load_source(SRC_DIR / front_name)
        back, bc = load_source(SRC_DIR / back_name)
        front = apply_recolor(front, species, args.recolor, warnings)
        palette, union = joint_palette(front, back)
        dest_dir = GFX / species
        dests = ["anim_front.png", "anim_front_gba.png", "back.png",
                 "back_gba.png", "icon.png", "icon_gba.png"] + female
        for d in dests + PAL_DESTS:
            if not (dest_dir / d).is_file():
                raise SystemExit(f"MISSING destination: {dest_dir / d}")
            if d in PNG_DESTS:
                cur = Image.open(dest_dir / d)
                if cur.size != PNG_DESTS[d] or cur.mode != "P":
                    raise SystemExit(f"DEST FORMAT SURPRISE {dest_dir/d}: "
                                     f"{cur.size} {cur.mode}, expected "
                                     f"{PNG_DESTS[d]} P")
        icon_palette = read_jasc_pal(GFX / "icon_palettes" / f"pal{icon_pal}.pal")
        front_idx = index_image(front, palette)
        back_idx = index_image(back, palette)
        outputs = {
            "anim_front.png": stack2(front_idx),
            "anim_front_gba.png": stack2(front_idx),
            "back.png": back_idx, "back_gba.png": back_idx,
            "icon.png": make_icon(front, icon_palette),
            "icon_gba.png": make_icon(front, icon_palette),
        }
        for d in female:
            outputs[d] = stack2(front_idx) if "front" in d else back_idx
        plan.append((species, outputs, palette))
        print(f"{num} {species:10s} front {len(fc)}c back {len(bc)}c "
              f"union {union}c -> shared palette {len(palette)}c+transp; "
              f"icon pal{icon_pal}; dests {len(dests)} png + {len(PAL_DESTS)} pal"
              + (f"; female {female}" if female else ""))
        if union > 15:
            warnings.append(f"{species}: front+back union {union} colours > 15, "
                            f"joint quantization will merge colours")

    if args.patch_species_coords and not SPECIES_INFO.is_file():
        raise SystemExit(f"missing {SPECIES_INFO}")

    if mode == "DRY-RUN":
        print("\nDRY-RUN: nothing written. Re-run with --out-dir DIR to stage, "
              "or --apply to write the tree.")
    else:
        base = (args.out_dir / "graphics" / "pokemon") if args.out_dir else GFX
        if args.apply:
            backup = (ROOT / "sprites" / "starters" /
                      f"backup-pre-apply-{time.strftime('%Y%m%d-%H%M%S')}")
            for species, outputs, _ in plan:
                for d in list(outputs) + PAL_DESTS:
                    dst = backup / species / d
                    dst.parent.mkdir(parents=True, exist_ok=True)
                    shutil.copy2(GFX / species / d, dst)
            print(f"backup of originals: {backup}")
        for species, outputs, palette in plan:
            out_dir = base / species
            out_dir.mkdir(parents=True, exist_ok=True)
            for name, img in outputs.items():
                img.save(out_dir / name, transparency=0)
                validate_written(out_dir / name, PNG_DESTS[name])
            for name in PAL_DESTS:
                write_jasc_pal(out_dir / name, palette)
                assert len(read_jasc_pal(out_dir / name)) == 16
            print(f"wrote+validated {species}: {len(outputs)} png, "
                  f"{len(PAL_DESTS)} pal -> {out_dir}")
        if args.patch_species_coords:
            patched = patch_species_coords(SPECIES_INFO.read_text())
            if args.apply:
                shutil.copy2(SPECIES_INFO,
                             SPECIES_INFO.with_suffix(".h.pre-sprite-apply"))
                SPECIES_INFO.write_text(patched)
                print(f"patched coords in {SPECIES_INFO} "
                      f"(backup .h.pre-sprite-apply)")
            else:
                dst = (args.out_dir / "src/data/pokemon/species_info/"
                       "gen_3_families.h")
                dst.parent.mkdir(parents=True, exist_ok=True)
                dst.write_text(patched)
                print(f"staged patched coords: {dst}")

    print("\nWARNINGS / OUTSTANDING:")
    for w in warnings:
        print(f"  - {w}")
    print("  - shiny palettes identical to normal (gifted aura not implemented)")
    print("  - icons are generated placeholders, not hand-drawn")
    print("  - mega/ forms, overworld, footprint untouched (still animal)")
    if not args.patch_species_coords:
        print("  - species pic coords NOT patched: people will clip in battle "
              "(pass --patch-species-coords)")
    print("  - verify in battle screenshots after building; check Treecko/"
          "Mudkip recolors and quantization damage visually")


if __name__ == "__main__":
    main()
