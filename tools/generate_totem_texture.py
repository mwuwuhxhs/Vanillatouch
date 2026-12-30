#!/usr/bin/env python3
"""Build Vanilla Touch's silver-and-blue totem from the vanilla 26.1.2 texture."""
from io import BytesIO
from pathlib import Path
from urllib.request import urlopen
from PIL import Image

SOURCE = "https://raw.githubusercontent.com/InventivetalentDev/minecraft-assets/26.1.2/assets/minecraft/textures/item/totem_of_undying.png"
OUTPUT = Path("assets/minecraft/textures/item/totem_of_undying.png")

# Exact vanilla palette recolor: preserve every pixel and its alpha.
PALETTE = {
    (253, 251, 238): (238, 243, 248),  # brightest silver
    (248, 238, 165): (198, 209, 222),  # light steel
    (234, 219, 132): (158, 174, 194),  # silver midtone
    (209, 167, 93):  (119, 136, 157),  # steel shadow
    (197, 135, 66):  (88, 103, 124),   # dark steel
    (160, 91, 35):   (56, 68, 86),     # deep graphite
    (133, 64, 15):   (30, 38, 53),     # outline
    (65, 230, 127):  (92, 195, 255),   # bright blue eye
    (0, 187, 70):    (25, 112, 224),   # deep blue eye
}

def main():
    with urlopen(SOURCE, timeout=30) as response:
        original = Image.open(BytesIO(response.read())).convert("RGBA")
    if original.size != (16, 16):
        raise ValueError(f"Unexpected vanilla totem size: {original.size}")

    recolored = Image.new("RGBA", original.size, (0, 0, 0, 0))
    for y in range(original.height):
        for x in range(original.width):
            r, g, b, a = original.getpixel((x, y))
            recolored.putpixel((x, y), (*PALETTE.get((r, g, b), (r, g, b)), a))

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    recolored.save(OUTPUT, format="PNG", optimize=False)
    print(f"Generated {OUTPUT} ({original.width}x{original.height})")

if __name__ == "__main__":
    main()
