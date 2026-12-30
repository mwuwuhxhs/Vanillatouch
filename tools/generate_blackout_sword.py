#!/usr/bin/env python3
"""Build a compact, chunky 3D Blackout Berserker model for the netherite sword."""
import json
from pathlib import Path
from PIL import Image

ROOT = Path("assets/minecraft")
TEXTURE = ROOT / "textures/item/blackout_berserker.png"
MODEL = ROOT / "models/item/vanillatouch/blackout_berserker.json"
ITEM = ROOT / "items/netherite_sword.json"

# Near-black charcoal palette. Each palette entry is a 1x1 UV swatch.
PALETTE = [
    (7, 8, 10, 255),      # almost-black side
    (13, 15, 18, 255),    # dark steel
    (22, 25, 29, 255),    # body
    (32, 36, 41, 255),    # bevel
    (45, 50, 56, 255),    # restrained edge highlight
    (18, 20, 24, 255),    # grip / dark inset
]

def face(shade):
    u = shade
    return {"uv": [u, 0, u + 1, 1], "texture": "#all"}

def element(name, bounds, shades, rotation=None):
    item = {
        "from": bounds[:3],
        "to": bounds[3:],
        "faces": {side: face(shade) for side, shade in shades.items()},
    }
    if rotation:
        item["rotation"] = rotation
    return item

def main():
    TEXTURE.parent.mkdir(parents=True, exist_ok=True)
    MODEL.parent.mkdir(parents=True, exist_ok=True)
    ITEM.parent.mkdir(parents=True, exist_ok=True)

    atlas = Image.new("RGBA", (16, 16), (0, 0, 0, 0))
    for i, color in enumerate(PALETTE):
        atlas.putpixel((i, 0), color)
    atlas.save(TEXTURE)

    # Every component is a real cuboid with front/back/side faces, not a flat sprite.
    # The blade grows wider toward the guard and has a raised central spine.
    e = []
    e.append(element("blade_lower", [4.5, 5.2, 5.0, 11.5, 9.0, 11.0],
        {"north":3,"south":2,"east":0,"west":3,"up":4,"down":1}))
    e.append(element("blade_mid", [5.2, 8.7, 5.35, 10.8, 13.0, 10.65],
        {"north":3,"south":2,"east":0,"west":3,"up":4,"down":1}))
    e.append(element("blade_upper", [6.0, 12.6, 5.7, 10.0, 14.7, 10.3],
        {"north":3,"south":2,"east":0,"west":3,"up":4,"down":1}))
    e.append(element("blade_tip", [7.0, 14.2, 6.0, 9.0, 15.8, 10.0],
        {"north":4,"south":2,"east":0,"west":3,"up":4,"down":1}))
    # Raised ridge and dark inset create visible depth when viewed at an angle.
    e.append(element("raised_spine", [7.1, 6.1, 4.45, 8.9, 13.8, 11.55],
        {"north":4,"south":3,"east":1,"west":3,"up":4,"down":2}))
    e.append(element("fuller_inset", [7.55, 7.0, 4.35, 8.45, 12.5, 4.6],
        {"north":0,"south":1,"east":0,"west":0,"up":1,"down":0}))
    # Wide, thick guard with slightly stepped shoulders.
    e.append(element("guard_left", [2.4, 4.0, 4.7, 7.2, 5.8, 11.3],
        {"north":3,"south":2,"east":0,"west":4,"up":4,"down":1}))
    e.append(element("guard_right", [8.8, 4.0, 4.7, 13.6, 5.8, 11.3],
        {"north":3,"south":2,"east":4,"west":0,"up":4,"down":1}))
    e.append(element("guard_center", [6.2, 3.65, 4.35, 9.8, 6.1, 11.65],
        {"north":2,"south":1,"east":0,"west":3,"up":4,"down":1}))
    # Thick, balanced grip and pommel.
    e.append(element("grip", [6.55, 0.9, 5.15, 9.45, 4.25, 10.85],
        {"north":5,"south":1,"east":0,"west":2,"up":2,"down":0}))
    e.append(element("grip_wrap_1", [6.35, 1.45, 4.95, 9.65, 1.9, 11.05],
        {"north":2,"south":1,"east":0,"west":3,"up":3,"down":0}))
    e.append(element("grip_wrap_2", [6.35, 2.55, 4.95, 9.65, 3.0, 11.05],
        {"north":2,"south":1,"east":0,"west":3,"up":3,"down":0}))
    e.append(element("pommel", [5.8, 0.0, 4.7, 10.2, 1.35, 11.3],
        {"north":3,"south":2,"east":0,"west":4,"up":4,"down":1}))

    model = {
        "parent": "minecraft:item/handheld",
        "textures": {"all": "minecraft:item/blackout_berserker"},
        "elements": e,
    }
    MODEL.write_text(json.dumps(model, indent=2) + "\n", encoding="utf-8")
    ITEM.write_text(json.dumps({
        "model": {
            "type": "minecraft:model",
            "model": "minecraft:item/vanillatouch/blackout_berserker"
        }
    }, indent=2) + "\n", encoding="utf-8")
    print(f"Generated chunky 3D model with {len(e)} cuboids, texture {TEXTURE}")

if __name__ == "__main__":
    main()
