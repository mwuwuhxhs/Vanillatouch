#!/usr/bin/env python3
"""Generate a mostly-static cyan energy blade on the vanilla diamond sword sprite."""
from io import BytesIO
from pathlib import Path
from urllib.request import urlopen
import colorsys
import json
from PIL import Image

SOURCE = "https://raw.githubusercontent.com/InventivetalentDev/minecraft-assets/26.1.2/assets/minecraft/textures/item/diamond_sword.png"
OUT = Path("assets/minecraft/textures/item/diamond_sword.png")
META = Path("assets/minecraft/textures/item/diamond_sword.png.mcmeta")
# One calm frame, followed by a brief three-frame glint.
FRAMES = 4

def blade_pixel(r, g, b):
    h, s, v = colorsys.rgb_to_hsv(r / 255, g / 255, b / 255)
    return s > 0.12 and 0.43 <= h <= 0.72

def main():
    with urlopen(SOURCE, timeout=30) as response:
        original = Image.open(BytesIO(response.read())).convert("RGBA")
    if original.size != (16, 16):
        raise ValueError(f"Unexpected vanilla diamond sword texture size: {original.size}")

    sheet = Image.new("RGBA", (16, 16 * FRAMES), (0, 0, 0, 0))
    blade_coords = {
        (x, y) for y in range(16) for x in range(16)
        if original.getpixel((x, y))[3] and blade_pixel(*original.getpixel((x, y))[:3])
    }

    # Frame 0 is the normal, non-flashing appearance. Frames 1-3 contain
    # a short highlight that sweeps along the blade.
    for frame in range(FRAMES):
        for y in range(16):
            for x in range(16):
                r, g, b, a = original.getpixel((x, y))
                if not a:
                    continue

                if (x, y) in blade_coords:
                    lum = (r + g + b) / 3
                    color = (66, 218, 255) if lum > 145 else (24, 126, 202)
                    if frame:
                        axis = x + y
                        sweep = (frame - 1) * 9 + 7
                        distance = abs(axis - sweep)
                        if distance <= 1:
                            color = (245, 255, 255)
                        elif distance <= 3:
                            color = (112, 246, 255)
                else:
                    lum = r * 0.2126 + g * 0.7152 + b * 0.0722
                    color = ((173, 190, 207) if lum > 170 else
                             (83, 105, 129) if lum > 95 else (27, 38, 55))

                sheet.putpixel((x, frame * 16 + y), (*color, a))

    OUT.parent.mkdir(parents=True, exist_ok=True)
    sheet.save(OUT, format="PNG", optimize=False)
    META.write_text(json.dumps({
        "animation": {
            "frametime": 2,
            "frames": [
                {"index": 0, "time": 160},
                {"index": 1, "time": 2},
                {"index": 2, "time": 2},
                {"index": 3, "time": 2}
            ],
            "interpolate": False
        }
    }, indent=2) + "\n", encoding="utf-8")
    print("Generated mostly-static 2D light sword texture with a brief glint every 8 seconds")

if __name__ == "__main__":
    main()
