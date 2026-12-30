#!/usr/bin/env python3
"""Generate a chunky 3D steel crowbar replacing the iron hoe."""
import json
from pathlib import Path
from PIL import Image

ROOT = Path("assets/minecraft")
TEXTURE = ROOT / "textures/item/steel_crowbar.png"
MODEL = ROOT / "models/item/vanillatouch/steel_crowbar.json"
ITEM = ROOT / "items/iron_hoe.json"
PALETTE = [
    (28, 33, 39, 255),   # deep steel shadow
    (55, 63, 72, 255),   # dark steel
    (91, 103, 116, 255), # body
    (145, 158, 171, 255),# bevel
    (205, 215, 224, 255),# bright edge
    (39, 45, 52, 255),   # grip
    (112, 124, 137, 255)
]

def face(slot):
    return {"uv": [slot, 0, slot + 1, 1], "texture": "#all"}

def cuboid(bounds, shades, angle=None, origin=None):
    item = {
        "from": bounds[:3],
        "to": bounds[3:],
        "faces": {side: face(slot) for side, slot in shades.items()}
    }
    if angle is not None:
        item["rotation"] = {
            "origin": origin, "axis": "z", "angle": angle, "rescale": True
        }
    return item

def main():
    TEXTURE.parent.mkdir(parents=True, exist_ok=True)
    MODEL.parent.mkdir(parents=True, exist_ok=True)
    ITEM.parent.mkdir(parents=True, exist_ok=True)

    atlas = Image.new("RGBA", (16, 16), (0, 0, 0, 0))
    for index, color in enumerate(PALETTE):
        atlas.putpixel((index, 0), color)
    atlas.save(TEXTURE)

    steel = {"north": 3, "south": 2, "east": 1, "west": 3, "up": 4, "down": 0}
    e = [
        # Long, thick steel shaft.
        cuboid([7.0, -4.5, 6.0, 9.0, 15.8, 10.0], steel),
        cuboid([7.45, -4.0, 5.55, 8.55, 15.5, 10.45],
               {"north": 2, "south": 1, "east": 0, "west": 2, "up": 3, "down": 0}),
        # Dark wrapped grip section with raised bands.
        cuboid([6.85, 0.0, 5.8, 9.15, 7.0, 10.2],
               {"north": 5, "south": 5, "east": 0, "west": 1, "up": 2, "down": 0}),
        cuboid([6.7, 0.4, 5.65, 9.3, 0.95, 10.35],
               {"north": 6, "south": 5, "east": 1, "west": 2, "up": 3, "down": 0}),
        cuboid([6.7, 6.0, 5.65, 9.3, 6.55, 10.35],
               {"north": 6, "south": 5, "east": 1, "west": 2, "up": 3, "down": 0}),
        # Flattened chisel end opposite the hooked claw.
        cuboid([5.7, -5.8, 5.0, 10.3, -3.8, 11.0],
               {"north": 3, "south": 2, "east": 1, "west": 4, "up": 4, "down": 0}, 0, [8, -4.8, 8]),
        cuboid([6.2, -6.8, 5.2, 9.8, -5.2, 10.8],
               {"north": 4, "south": 3, "east": 1, "west": 4, "up": 4, "down": 0}, -8, [8, -5.8, 8]),
        # Forged neck and curved claw at the top.
        cuboid([6.2, 14.0, 5.0, 9.8, 17.0, 11.0],
               {"north": 3, "south": 2, "east": 1, "west": 4, "up": 4, "down": 0}),
        cuboid([7.0, 15.5, 4.7, 12.0, 18.0, 11.3],
               {"north": 3, "south": 2, "east": 1, "west": 4, "up": 4, "down": 0}, 24, [8.2, 16.4, 8]),
        cuboid([10.0, 16.2, 4.6, 15.8, 18.3, 11.4],
               {"north": 3, "south": 2, "east": 1, "west": 4, "up": 4, "down": 0}, -8, [11.5, 17.2, 8]),
        cuboid([13.5, 13.5, 4.8, 16.0, 17.8, 11.2],
               {"north": 3, "south": 2, "east": 1, "west": 4, "up": 4, "down": 0}, -35, [14.5, 16.0, 8]),
        # Split claw tips form the recognizable nail-puller fork.
        cuboid([14.0, 12.8, 4.7, 16.8, 14.4, 6.8],
               {"north": 4, "south": 3, "east": 2, "west": 4, "up": 4, "down": 0}, -28, [14.8, 14.0, 8]),
        cuboid([14.0, 12.8, 9.2, 16.8, 14.4, 11.3],
               {"north": 4, "south": 3, "east": 2, "west": 4, "up": 4, "down": 0}, -28, [14.8, 14.0, 8]),
        # Raised bright bevel on the outer curve.
        cuboid([7.0, 15.9, 4.45, 12.1, 16.6, 11.55],
               {"north": 4, "south": 3, "east": 2, "west": 4, "up": 4, "down": 0}, 24, [8.2, 16.4, 8]),
    ]

    model = {
        "parent": "minecraft:item/handheld",
        "textures": {"all": "minecraft:item/steel_crowbar"},
        "display": {
            "firstperson_righthand": {"rotation": [0, -90, 25], "translation": [1, 2, 1], "scale": [0.78, 0.78, 0.78]},
            "firstperson_lefthand": {"rotation": [0, 90, -25], "translation": [1, 2, 1], "scale": [0.78, 0.78, 0.78]},
            "thirdperson_righthand": {"rotation": [0, -90, 55], "translation": [0, 3, 0.5], "scale": [0.84, 0.84, 0.84]},
            "thirdperson_lefthand": {"rotation": [0, 90, -55], "translation": [0, 3, 0.5], "scale": [0.84, 0.84, 0.84]}
        },
        "elements": e
    }
    MODEL.write_text(json.dumps(model, indent=2) + "\n", encoding="utf-8")
    ITEM.write_text(json.dumps({
        "model": {"type": "minecraft:model", "model": "minecraft:item/vanillatouch/steel_crowbar"}
    }, indent=2) + "\n", encoding="utf-8")
    print(f"Generated 3D steel crowbar with {len(e)} cuboids")

if __name__ == "__main__":
    main()
