#!/usr/bin/env python3
"""Generate a 2D animated cyan light-sword texture for the diamond sword."""
from io import BytesIO
from pathlib import Path
from urllib.request import urlopen
import json
import colorsys
from PIL import Image

SOURCE = "https://raw.githubusercontent.com/InventivetalentDev/minecraft-assets/26.1.2/assets/minecraft/textures/item/diamond_sword.png"
OUT = Path("assets/minecraft/textures/item/diamond_sword.png")
META = Path("assets/minecraft/textures/item/diamond_sword.png.mcmeta")
ITEM = Path("assets/minecraft/items/diamond_sword.json")
FRAMES = 8

def is_blade(r, g, b):
    h, s, v = colorsys.rgb_to_hsv(r / 255, g / 255, b / 255)
    return s > 0.18 and 0.40 <= h <= 0.68

def recolor_pixel(r, g, b, x, y, frame):
    # Cyan/blue pixels in the vanilla sprite are the blade; warm/dark pixels
    # are the grip and guard. Keep the original 16x16 silhouette and alpha.
    if is_blade(r, g, b):
        projection = x - y
        center = -8 + frame * 3
        distance = abs(projection - center)
        if distance <= 1:
            return (235, 255, 255)
        if distance <= 2:
            return (105, 246, 255)
        # Bright inner energy core with darker cyan bevel pixels.
        brightness = (r + g + b) / 3
        if brightness > 150:
            return (73, 220, 255)
        return (24, 132, 205)
    # Dark graphite/silver hilt, with restrained cool highlights.
    lum = (r * 0.2126 + g * 0.7152 + b * 0.0722)
    if lum > 170:
        return (173, 190, 207)
    if lum > 95:
        return (83, 105, 129)
    return (27, 38, 55)

def main():
    with urlopen(SOURCE, timeout=30) as response:
        original = Image.open(BytesIO(response.read())).convert("RGBA")
    if original.size != (16, 16):
        raise ValueError(f"Unexpected vanilla diamond sword texture size: {original.size}")

    # Minecraft animated item textures are stacked vertically, one frame per
    # 16x16 tile. The only moving detail is a luminous specular streak.
    sheet = Image.new("RGBA", (16, 16 * FRAMES), (0, 0, 0, 0))
    for frame in range(FRAMES):
        for y in range(16):
            for x in range(16):
                r, g, b, a = original.getpixel((x, y))
                if a:
                    sheet.putpixel((x, frame * 16 + y),
                                   (*recolor_pixel(r, g, b, x, y, frame), a))
    OUT.parent.mkdir(parents=True, exist_ok=True)
    ITEM.parent.mkdir(parents=True, exist_ok=True)
    sheet.save(OUT, format="PNG", optimize=False)
    META.write_text(json.dumps({
        "animation": {
            "frametime": 3,
            "frames": list(range(FRAMES)),
            "interpolate": True
        }
    }, indent=2) + "\\n", encoding="utf-8")
    ITEM.write_text(json.dumps({
        "model": {"type": "minecraft:model", "model": "minecraft:item/diamond_sword"}
    }, indent=2) + "\\n", encoding="utf-8")
    print(f"Generated animated 2D light sword texture: {OUT} ({FRAMES} frames)")

if __name__ == "__main__":
    main()
