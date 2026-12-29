#!/usr/bin/env python3
"""Convert Gen IV trainer sprites (80x80) to GBA people sprites:
64x64 indexed, index 0 transparent, max 15 colors.
Usage: convert_gen4.py raw/ gba64/  (PNGs in, PNGs out, same names)"""
import pathlib, sys
from PIL import Image

def convert(src, dst):
    im = Image.open(src).convert("RGBA")
    # trim transparent border, fit into 62x62, bottom-center on 64x64
    bbox = im.getchannel("A").getbbox()
    if bbox: im = im.crop(bbox)
    im.thumbnail((62, 62), Image.LANCZOS)
    canvas = Image.new("RGBA", (64, 64), (0, 0, 0, 0))
    canvas.paste(im, ((64 - im.width) // 2, 64 - im.height), im)
    # quantize opaque pixels to 15 colors, alpha < 128 = transparent
    rgb = Image.new("RGB", (64, 64), (0, 0, 0))
    rgb.paste(canvas, mask=canvas.getchannel("A"))
    q = rgb.quantize(colors=15, method=Image.MEDIANCUT)
    out = Image.new("P", (64, 64), 0)
    pal = [0, 0, 0] + q.getpalette()[:45]
    out.putpalette(pal + [0] * (768 - len(pal)))
    alpha = canvas.getchannel("A").load(); qp = q.load(); op = out.load()
    for y in range(64):
        for x in range(64):
            op[x, y] = qp[x, y] + 1 if alpha[x, y] >= 128 else 0
    out.save(dst, transparency=0)
    return len(set(out.getdata()))

if __name__ == "__main__":
    raw, outdir = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
    outdir.mkdir(parents=True, exist_ok=True)
    for f in sorted(raw.glob("*.png")):
        n = convert(f, outdir / f.name)
        print(f.name, "colors", n)
