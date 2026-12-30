#!/usr/bin/env python3
"""Generate a recognisable long-hafted 3D Death Scythe for the netherite axe."""
import json
from pathlib import Path
from PIL import Image

ROOT = Path("assets/minecraft")
TEXTURE = ROOT / "textures/item/death_scythe.png"
MODEL = ROOT / "models/item/vanillatouch/death_scythe.json"
ITEM = ROOT / "items/netherite_axe.json"
PALETTE = [
    (5, 6, 8, 255), (12, 14, 17, 255), (21, 24, 29, 255),
    (34, 39, 46, 255), (54, 62, 71, 255), (16, 18, 22, 255),
    (27, 31, 37, 255),
]

def face(i):
    return {"uv": [i, 0, i + 1, 1], "texture": "#all"}

def box(bounds, front=2, back=1, edge=0, bevel=3, top=4, bottom=1, rotation=None):
    item = {"from": bounds[:3], "to": bounds[3:], "faces": {
        "north": face(front), "south": face(back), "east": face(edge),
        "west": face(bevel), "up": face(top), "down": face(bottom)}}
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

    e = [
        # Extended pole: unmistakably a long scythe handle, not an axe haft.
        box([7.1, -8.0, 6.1, 8.9, 25.0, 9.9], 2, 1, 0, 3),
        box([7.4, -7.0, 5.65, 8.6, 24.0, 10.35], 1, 5, 0, 2),
        # Lower grip and separated metal collars.
        box([6.8, -8.0, 5.7, 9.2, -6.5, 10.3], 3, 2, 0, 4),
        box([6.8, -3.5, 5.7, 9.2, -2.9, 10.3], 3, 2, 0, 4),
        box([6.8, 1.0, 5.7, 9.2, 1.6, 10.3], 3, 2, 0, 4),
        box([6.1, -10.0, 5.0, 9.9, -7.8, 11.0], 3, 2, 0, 4),
        # Long socket and transverse blade mount.
        box([6.1, 21.5, 4.8, 10.0, 26.0, 11.2], 3, 2, 0, 4),
        box([4.0, 23.0, 4.6, 12.0, 25.0, 11.4], 3, 2, 0, 4),
        # Crescent blade follows an obvious curved arc to the left of the pole.
        # Overlapping thick segments form the outer cutting edge and pointed tip.
        box([9.0, 24.0, 4.0, 16.0, 27.0, 12.0], 3, 2, 1, 4, 4, 1,
            rz(-8, [9.0, 24.0, 8.0])),
        box([5.0, 25.0, 3.8, 13.0, 28.0, 12.2], 3, 2, 1, 4, 4, 1,
            rz(-18, [8.0, 26.0, 8.0])),
        box([1.0, 23.0, 3.7, 9.5, 26.0, 12.3], 3, 2, 1, 4, 4, 1,
            rz(-30, [5.0, 25.0, 8.0])),
        box([-3.0, 19.0, 3.8, 5.5, 22.0, 12.2], 3, 2, 1, 4, 4, 1,
            rz(-42, [1.0, 21.0, 8.0])),
        # Inner curved ridge follows the blade and catches a thin steel highlight.
        box([8.8, 24.5, 3.6, 15.0, 25.2, 12.4], 4, 3, 1, 4, 4, 1,
            rz(-8, [9.0, 24.0, 8.0])),
        box([4.8, 25.5, 3.5, 12.0, 26.2, 12.5], 4, 3, 1, 4, 4, 1,
            rz(-18, [8.0, 26.0, 8.0])),
        box([0.8, 23.5, 3.4, 8.5, 24.2, 12.6], 4, 3, 1, 4, 4, 1,
            rz(-30, [5.0, 25.0, 8.0])),
        # Thin, pointed terminal makes the hooked crescent silhouette clear.
        box([-5.0, 16.0, 4.8, 0.5, 19.0, 11.2], 4, 2, 0, 4, 4, 1,
            rz(-48, [-2.0, 18.0, 8.0])),
    ]
    model = {
        "parent": "minecraft:item/handheld",
        "textures": {"all": "minecraft:item/death_scythe"},
        "display": {
            "firstperson_righthand": {"rotation": [0, -90, 15], "translation": [0, 2.0, 0.5], "scale": [0.62, 0.62, 0.62]},
            "firstperson_lefthand": {"rotation": [0, 90, -15], "translation": [0, 2.0, 0.5], "scale": [0.62, 0.62, 0.62]},
            "thirdperson_righthand": {"rotation": [0, -90, 55], "translation": [0, 3.0, 0.5], "scale": [0.78, 0.78, 0.78]},
            "thirdperson_lefthand": {"rotation": [0, 90, -55], "translation": [0, 3.0, 0.5], "scale": [0.78, 0.78, 0.78]}
        },
        "elements": e,
    }
    MODEL.write_text(json.dumps(model, indent=2) + "\n", encoding="utf-8")
    ITEM.write_text(json.dumps({"model":{"type":"minecraft:model","model":"minecraft:item/vanillatouch/death_scythe"}}, indent=2)+"\n", encoding="utf-8")
    print(f"Generated elongated Death Scythe with {len(e)} cuboids")

if __name__ == "__main__":
    main()
