#!/usr/bin/env python3
"""Generate an animated 2D cyan energy blade on the vanilla diamond sword sprite."""
from io import BytesIO
from pathlib import Path
from urllib.request import urlopen
import colorsys
import json
from PIL import Image

SOURCE = "https://raw.githubusercontent.com/InventivetalentDev/minecraft-assets/26.1.2/assets/minecraft/textures/item/diamond_sword.png"
OUT = Path("assets/minecraft/textures/item/diamond_sword.png")
META = Path("assets/minecraft/textures/item/diamond_sword.png.mcmeta")
FRAMES = 8

def blade_pixel(r, g, b):
    # The vanilla diamond blade is cool blue/cyan; keep the brown/gold hilt.
    h, s, v = colorsys.rgb_to_hsv(r / 255, g / 255, b / 255)
    return s > 0.12 and 0.43 <= h <= 0.72

def main():
    with urlopen(SOURCE, timeout=30) as response:
        original = Image.open(BytesIO(response.read())).convert("RGBA")
    if original.size != (16, 16):
        raise ValueError(f"Unexpected vanilla diamond sword texture size: {original.size}")

    sheet = Image.new("RGBA", (16, 16 * FRAMES), (0, 0, 0, 0))
    blade_coords = [(x, y) for y in range(16) for x in range(16)
                    if original.getpixel((x, y))[3] and blade_pixel(*original.getpixel((x, y))[:3])]
    for frame in range(FRAMES):
        for y in range(16):
            for x in range(16):
                r, g, b, a = original.getpixel((x, y))
                if not a:
                    continue
                if (x, y) in blade_coords:
                    # Animated specular line travels along the blade axis.
                    # x+y follows the diagonal from guard toward the tip.
                    axis = x + y
                    sweep = (frame * 4) % 20
                    distance = min(abs(axis - sweep), abs(axis - sweep + 20), abs(axis - sweep - 20))
                    if distance <= 1:
                        color = (245, 255, 255)
                    elif distance <= 3:
                        color = (112, 246, 255)
                    else:
                        lum = (r + g + b) / 3
                        color = (66, 218, 255) if lum > 145 else (24, 126, 202)
                else:
                    # Keep the original hilt silhouette; recolor it graphite.
                    lum = r * 0.2126 + g * 0.7152 + b * 0.0722
                    color = ((173, 190, 207) if lum > 170 else
                             (83, 105, 129) if lum > 95 else (27, 38, 55))
                sheet.putpixel((x, frame * 16 + y), (*color, a))

    OUT.parent.mkdir(parents=True, exist_ok=True)
    sheet.save(OUT, format="PNG", optimize=False)
    META.write_text(json.dumps({
        "animation": {"frametime": 3, "frames": list(range(FRAMES)), "interpolate": True}
    }, indent=2) + "\n", encoding="utf-8")
    print(f"Generated {FRAMES}-frame 2D animated diamond light sword texture")

if __name__ == "__main__":
    main()
