#!/usr/bin/env python3
"""Rebuild the boss attack effect sheets in assets/fx/ from the unpacked
"Pixel Magic Effects" pack by Foozle (CC0).

Usage:
    python3 tools/build_fx.py /path/to/Foozle_2DE0001_Pixel_Magic_Effects

Each animation folder (64x64 frames) is packed into one horizontal strip
(one row, one column per frame). The game (js/fxart.js) reads these strips.
"""
import os
import sys
from PIL import Image

# output name -> folder inside the pack
SHEETS = [
    ("fireball", "Fire_Ball"),
    ("water", "Water"),
    ("spear", "Molten_Spear"),
    ("rocks", "Rocks"),
    ("explosion", "Explosion"),
    ("earth_spike", "Earth_Spike"),
    ("geyser", "Water_Geyser"),
    ("tornado", "Tornado"),
    ("wind", "Wind"),
    ("portal", "Portal"),
]

OUT_DIR = os.path.join(os.path.dirname(__file__), "..", "assets", "fx")


def pack(src, folder, out_path):
    d = os.path.join(src, folder)
    files = sorted(f for f in os.listdir(d) if f.lower().endswith(".png"))
    if not files:
        raise SystemExit("no frames in " + d)
    frames = [Image.open(os.path.join(d, f)).convert("RGBA") for f in files]
    fw = max(f.width for f in frames)
    fh = max(f.height for f in frames)
    sheet = Image.new("RGBA", (fw * len(frames), fh), (0, 0, 0, 0))
    for i, fr in enumerate(frames):
        sheet.paste(fr, (i * fw, (fh - fr.height) // 2))
    sheet.save(out_path, optimize=True)
    return len(frames), fw, fh


def main():
    if len(sys.argv) < 2:
        raise SystemExit(__doc__)
    src = sys.argv[1]
    os.makedirs(OUT_DIR, exist_ok=True)
    for name, folder in SHEETS:
        out = os.path.abspath(os.path.join(OUT_DIR, name + ".png"))
        n, fw, fh = pack(src, folder, out)
        print("%-12s %2d frames  %dx%d  %6d bytes" % (name, n, fw, fh, os.path.getsize(out)))


if __name__ == "__main__":
    main()
