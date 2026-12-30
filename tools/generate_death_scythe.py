#!/usr/bin/env python3
"""Generate a chunky 3D Death Scythe to replace the netherite axe."""
import json
from pathlib import Path
from PIL import Image

ROOT = Path("assets/minecraft")
TEXTURE = ROOT / "textures/item/death_scythe.png"
MODEL = ROOT / "models/item/vanillatouch/death_scythe.json"
ITEM = ROOT / "items/netherite_axe.json"

# Dark iron with subtle cold steel edges; all colors remain in the blackout family.
PALETTE = [
    (6, 7, 9, 255),       # deep shadow
    (13, 15, 18, 255),    # black iron
    (22, 25, 30, 255),    # main steel
    (34, 39, 45, 255),    # bevel
    (49, 56, 64, 255),    # edge glint
    (17, 19, 23, 255),    # haft leather
    (27, 31, 36, 255),    # haft binding
]

def face(shade):
    return {"uv": [shade, 0, shade + 1, 1], "texture": "#all"}

def cuboid(bounds, shades, rotation=None):
    item = {
        "from": bounds[:3],
        "to": bounds[3:],
        "faces": {side: face(shade) for side, shade in shades.items()},
    }
    if rotation:
        item["rotation"] = rotation
    return item

def rz(angle, origin):
    return {"origin": origin, "axis": "z", "angle": angle, "rescale": True}

def main():
    TEXTURE.parent.mkdir(parents=True, exist_ok=True)
    MODEL.parent.mkdir(parents=True, exist_ok=True)
    ITEM.parent.mkdir(parents=True, exist_ok=True)

    atlas = Image.new("RGBA", (16, 16), (0, 0, 0, 0))
    for i, color in enumerate(PALETTE):
        atlas.putpixel((i, 0), color)
    atlas.save(TEXTURE)

    e = []
    # Long, thick haft: two overlapping dark cuboids give it visible side depth.
    e.append(cuboid([7.0, 0.4, 6.0, 9.0, 13.2, 10.0],
        {"north":2,"south":1,"east":0,"west":3,"up":4,"down":0}))
    e.append(cuboid([7.35, 1.0, 5.55, 8.65, 12.9, 10.45],
        {"north":1,"south":5,"east":0,"west":2,"up":3,"down":0}))
    # Wrapped grip bands and heavy pommel.
    for y in (1.7, 3.2, 4.7):
        e.append(cuboid([6.75, y, 5.75, 9.25, y + 0.42, 10.25],
            {"north":3,"south":5,"east":0,"west":2,"up":4,"down":1}))
    e.append(cuboid([6.2, 0.0, 5.2, 9.8, 1.35, 10.8],
        {"north":3,"south":2,"east":0,"west":4,"up":4,"down":1}))
    # Reinforced socket where the blade joins the haft.
    e.append(cuboid([6.2, 12.1, 4.9, 10.0, 14.2, 11.1],
        {"north":3,"south":2,"east":0,"west":4,"up":4,"down":1}))
    e.append(cuboid([6.8, 11.7, 4.4, 9.2, 14.6, 11.6],
        {"north":2,"south":1,"east":0,"west":3,"up":4,"down":1}))

    # Broad crescent blade, built from overlapping rotated iron segments.
    # Outer silhouette sweeps away from the pole and hooks down to a sharp tip.
    e.append(cuboid([8.0, 13.0, 4.1, 15.8, 15.3, 11.9],
        {"north":3,"south":2,"east":1,"west":4,"up":4,"down":0},
        rz(-18, [8.2, 13.0, 8.0])))
    e.append(cuboid([3.8, 13.1, 4.0, 11.0, 15.8, 12.0],
        {"north":3,"south":2,"east":1,"west":4,"up":4,"down":0},
        rz(8, [8.0, 14.0, 8.0])))
    e.append(cuboid([1.0, 10.0, 4.0, 6.8, 14.6, 12.0],
        {"north":3,"south":2,"east":1,"west":4,"up":4,"down":0},
        rz(30, [5.0, 13.0, 8.0])))
    # Inner dark channel and raised bevels emphasize a forged, thick blade.
    e.append(cuboid([7.9, 13.35, 3.75, 15.2, 14.0, 12.25],
        {"north":4,"south":3,"east":1,"west":4,"up":4,"down":1},
        rz(-18, [8.2, 13.0, 8.0])))
    e.append(cuboid([3.6, 13.45, 3.7, 10.7, 14.2, 12.3],
        {"north":4,"south":3,"east":1,"west":4,"up":4,"down":1},
        rz(8, [8.0, 14.0, 8.0])))
    e.append(cuboid([1.2, 10.2, 3.7, 6.5, 13.2, 12.3],
        {"north":4,"south":3,"east":1,"west":4,"up":4,"down":1},
        rz(30, [5.0, 13.0, 8.0])))
    # Sharp hooked terminal, with a second layer to show thickness in-hand.
    e.append(cuboid([0.2, 8.7, 4.7, 3.8, 11.5, 11.3],
        {"north":4,"south":2,"east":0,"west":4,"up":4,"down":1},
        rz(42, [2.4, 10.8, 8.0])))

    model = {
        "parent": "minecraft:item/handheld",
        "textures": {"all": "minecraft:item/death_scythe"},
        "display": {
            "firstperson_righthand": {"rotation": [0, -90, 25], "translation": [1.0, 3.0, 1.0], "scale": [0.76, 0.76, 0.76]},
            "firstperson_lefthand": {"rotation": [0, 90, -25], "translation": [1.0, 3.0, 1.0], "scale": [0.76, 0.76, 0.76]},
            "thirdperson_righthand": {"rotation": [0, -90, 55], "translation": [0, 4.0, 0.5], "scale": [0.9, 0.9, 0.9]},
            "thirdperson_lefthand": {"rotation": [0, 90, -55], "translation": [0, 4.0, 0.5], "scale": [0.9, 0.9, 0.9]}
        },
        "elements": e,
    }
    MODEL.write_text(json.dumps(model, indent=2) + "\n", encoding="utf-8")
    ITEM.write_text(json.dumps({
        "model": {
            "type": "minecraft:model",
            "model": "minecraft:item/vanillatouch/death_scythe"
        }
    }, indent=2) + "\n", encoding="utf-8")
    print(f"Generated Death Scythe with {len(e)} volumetric cuboids")

if __name__ == "__main__":
    main()
