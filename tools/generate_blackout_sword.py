#!/usr/bin/env python3
"""Generate the compact Blackout Berserker netherite sword texture."""
from io import BytesIO
from pathlib import Path
from urllib.request import urlopen
from PIL import Image

SOURCE = "https://raw.githubusercontent.com/InventivetalentDev/minecraft-assets/26.1.2/assets/minecraft/textures/item/netherite_sword.png"
OUTPUT = Path("assets/minecraft/textures/item/netherite_sword.png")

# Restrained near-black palette: highlights stay charcoal, never bright silver.
PALETTE = [
    (8, 10, 13),
    (13, 16, 20),
    (20, 24, 30),
    (29, 34, 41),
    (39, 45, 53),
    (51, 58, 67),
]

def main():
    with urlopen(SOURCE, timeout=30) as response:
        original = Image.open(BytesIO(response.read())).convert("RGBA")
    if original.size != (16, 16):
        raise ValueError(f"Unexpected vanilla netherite sword size: {original.size}")

    # Slightly broaden the blade toward the hilt, along the sword's diagonal.
    # Vanilla item sprites point from upper-left (tip) to lower-right (grip).
    alpha = original.getchannel("A")
    widened = original.copy()
    px = widened.load()
    src = original.load()
    for y in range(16):
        for x in range(16):
            r, g, b, a = src[x, y]
            if a == 0:
                continue
            t = max(0.0, min(1.0, (x + y - 3.0) / 22.0))
            if t < 0.22:
                continue
            # One-pixel perpendicular additions grow gradually toward the guard.
            if t > 0.34:
                for nx, ny in ((x - 1, y + 1), (x + 1, y - 1)):
                    if 0 <= nx < 16 and 0 <= ny < 16 and src[nx, ny][3] == 0:
                        old = px[nx, ny]
                        if old[3] == 0:
                            px[nx, ny] = (r, g, b, a)

    result = Image.new("RGBA", (16, 16), (0, 0, 0, 0))
    out = result.load()
    for y in range(16):
        for x in range(16):
            r, g, b, a = px[x, y]
            if a == 0:
                continue
            luminance = (r * 299 + g * 587 + b * 114) // 1000
            index = min(len(PALETTE) - 1, luminance * len(PALETTE) // 256)
            out[x, y] = (*PALETTE[index], a)

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    result.save(OUTPUT, format="PNG", optimize=False)
    print(f"Generated {OUTPUT} ({result.width}x{result.height})")

if __name__ == "__main__":
    main()
