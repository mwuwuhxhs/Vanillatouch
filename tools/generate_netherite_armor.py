#!/usr/bin/env python3
"""Recolor vanilla netherite armor into a detailed white/silver/gray palette."""
from io import BytesIO
from pathlib import Path
from urllib.request import urlopen

from PIL import Image

BASE = "https://raw.githubusercontent.com/InventivetalentDev/minecraft-assets/26.1.2/assets/minecraft/textures/entity/equipment"
FILES = (("humanoid/netherite.png", "humanoid/netherite.png"), ("humanoid_leggings/netherite.png", "humanoid_leggings/netherite.png"))
OUT = Path("assets/minecraft/textures/entity/equipment")

def silver(r, g, b):
    # Preserve the vanilla texture's pixel structure and luminance shading,
    # while removing the warm/dark netherite hue.
    luminance = 0.2126 * r + 0.7152 * g + 0.0722 * b
    # Lift the darkest material pixels without flattening highlights/shadows.
    t = max(0.0, min(1.0, luminance / 255.0))
    value = 112 + 136 * (t ** 0.72)
    # A very subtle cool-silver tint keeps the result from looking flat white.
    return (min(255, round(value * 0.985)),
            min(255, round(value * 0.995)),
            min(255, round(value * 1.015)))

def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for source_name, output_name in FILES:
        url = f"{BASE}/{source_name}"
        with urlopen(url, timeout=30) as response:
            original = Image.open(BytesIO(response.read())).convert("RGBA")
        pixels = []
        for r, g, b, a in original.getdata():
            if a == 0:
                pixels.append((0, 0, 0, 0))
            else:
                pixels.append((*silver(r, g, b), a))
        recolored = Image.new("RGBA", original.size)
        recolored.putdata(pixels)
        target = OUT / output_name
        target.parent.mkdir(parents=True, exist_ok=True)
        recolored.save(target, format="PNG", optimize=False)
        print(f"Generated {target} ({original.width}x{original.height})")

if __name__ == "__main__":
    main()
