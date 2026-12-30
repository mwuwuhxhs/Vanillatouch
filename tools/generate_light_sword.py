#!/usr/bin/env python3
"""Generate a polished cyan energy-sword texture with an occasional diagonal glint."""
from io import BytesIO
from pathlib import Path
from urllib.request import urlopen
import colorsys
import json
from PIL import Image

SOURCE = "https://raw.githubusercontent.com/InventivetalentDev/minecraft-assets/26.1.2/assets/minecraft/textures/item/diamond_sword.png"
OUT = Path("assets/minecraft/textures/item/diamond_sword.png")
META = Path("assets/minecraft/textures/item/diamond_sword.png.mcmeta")

# One calm frame for 104 ticks, then four quick frames (2 ticks each):
# 112 ticks total = 5.6 seconds at 20 game ticks per second.
GLINT_FRAMES = 4
HOLD_TICKS = 104
GLINT_TICKS = 2


def is_blade_pixel(r, g, b, a):
    if a == 0:
        return False
    h, s, v = colorsys.rgb_to_hsv(r / 255, g / 255, b / 255)
    return s > 0.16 and 0.43 <= h <= 0.72 and v > 0.16


def polished_blade_color(r, g, b):
    luminance = (r * 0.2126 + g * 0.7152 + b * 0.0722) / 255.0
    # Retain the source sprite's pixel shading, but shift it into a deeper,
    # glassy cyan/blue palette instead of flattening every pixel to one color.
    if luminance < 0.28:
        return (12, 57, 100)
    if luminance < 0.48:
        return (18, 105, 160)
    if luminance < 0.68:
        return (31, 166, 207)
    if luminance < 0.84:
        return (89, 215, 239)
    return (185, 247, 255)


def blend(a, b, amount):
    amount = max(0.0, min(1.0, amount))
    return tuple(round(x * (1.0 - amount) + y * amount) for x, y in zip(a, b))


def main():
    with urlopen(SOURCE, timeout=30) as response:
        original = Image.open(BytesIO(response.read())).convert("RGBA")
    if original.size != (16, 16):
        raise ValueError(f"Unexpected vanilla diamond sword texture size: {original.size}")

    blade = {}
    for y in range(16):
        for x in range(16):
            pixel = original.getpixel((x, y))
            if is_blade_pixel(*pixel):
                blade[(x, y)] = pixel

    if len(blade) < 5:
        raise ValueError("Could not identify the diamond sword blade pixels")

    # Pick the diagonal projection that runs along the blade's long axis.
    projections = {
        "x-y": [x - y for x, y in blade],
        "x+y": [x + y for x, y in blade],
    }
    axis_name = max(projections, key=lambda key: max(projections[key]) - min(projections[key]))
    axis_values = projections[axis_name]
    axis_min, axis_max = min(axis_values), max(axis_values)
    span = max(1, axis_max - axis_min)

    total_frames = 1 + GLINT_FRAMES
    sheet = Image.new("RGBA", (16, 16 * total_frames), (0, 0, 0, 0))

    for frame in range(total_frames):
        progress = None if frame == 0 else (frame - 1) / max(1, GLINT_FRAMES - 1)
        sweep_position = None if progress is None else axis_min + span * progress

        for y in range(16):
            for x in range(16):
                r, g, b, alpha = original.getpixel((x, y))
                if alpha == 0:
                    continue

                if (x, y) in blade:
                    base = polished_blade_color(r, g, b)
                    if sweep_position is not None:
                        axis = x - y if axis_name == "x-y" else x + y
                        distance = abs(axis - sweep_position)
                        # A bright diagonal core with a softer cyan halo.
                        if distance <= 0.75:
                            base = blend(base, (255, 255, 255), 0.94)
                        elif distance <= 1.65:
                            base = blend(base, (164, 250, 255), 0.82)
                        elif distance <= 2.7:
                            base = blend(base, (77, 220, 255), 0.52)
                    color = base
                else:
                    # Dark graphite hilt, with subtle retained pixel shading.
                    lum = r * 0.2126 + g * 0.7152 + b * 0.0722
                    if lum > 175:
                        color = (155, 180, 198)
                    elif lum > 100:
                        color = (74, 99, 120)
                    else:
                        color = (20, 31, 45)

                sheet.putpixel((x, frame * 16 + y), (*color, alpha))

    OUT.parent.mkdir(parents=True, exist_ok=True)
    sheet.save(OUT, format="PNG", optimize=False)

    frames = [{"index": 0, "time": HOLD_TICKS}]
    frames.extend({"index": i, "time": GLINT_TICKS} for i in range(1, total_frames))
    META.write_text(json.dumps({
        "animation": {
            "frametime": 2,
            "frames": frames,
            "interpolate": False
        }
    }, indent=2) + "\n", encoding="utf-8")

    print("Generated polished cyan blade with a diagonal white-cyan glint every 5.6 seconds")


if __name__ == "__main__":
    main()
