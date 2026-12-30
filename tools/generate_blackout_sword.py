#!/usr/bin/env python3
"""Generate a longer, slimmer, properly proportioned 3D Blackout sword."""
import json
from pathlib import Path
from PIL import Image

ROOT = Path("assets/minecraft")
TEXTURE = ROOT / "textures/item/blackout_berserker.png"
MODEL = ROOT / "models/item/vanillatouch/blackout_berserker.json"
ITEM = ROOT / "items/netherite_sword.json"
PALETTE = [
    (6, 7, 9, 255), (13, 15, 18, 255), (22, 25, 30, 255),
    (34, 39, 45, 255), (52, 59, 67, 255), (17, 19, 23, 255),
    (28, 32, 37, 255),
]

def face(i):
    return {"uv": [i, 0, i + 1, 1], "texture": "#all"}

def box(bounds, front=2, back=1, edge=0, bevel=3, top=4, bottom=1):
    return {"from": bounds[:3], "to": bounds[3:], "faces": {
        "north": face(front), "south": face(back), "east": face(edge),
        "west": face(bevel), "up": face(top), "down": face(bottom)}}

def main():
    TEXTURE.parent.mkdir(parents=True, exist_ok=True)
    MODEL.parent.mkdir(parents=True, exist_ok=True)
    ITEM.parent.mkdir(parents=True, exist_ok=True)
    atlas = Image.new("RGBA", (16, 16), (0, 0, 0, 0))
    for i, color in enumerate(PALETTE):
        atlas.putpixel((i, 0), color)
    atlas.save(TEXTURE)

    e = [
        # Long, narrow blade: nearly twice the previous visible blade length.
        box([7.0, 5.0, 6.0, 9.0, 28.5, 10.0], 2, 1, 0, 3),
        box([7.35, 7.0, 5.45, 8.65, 27.5, 10.55], 3, 2, 0, 4),
        # Narrow tapered point at the very top.
        box([7.45, 27.0, 6.1, 8.55, 31.5, 9.9], 3, 2, 0, 4, 4, 1),
        # Slim dark fuller down the centre, inset into the broad blade face.
        box([7.75, 9.0, 5.35, 8.25, 25.5, 5.75], 0, 1, 0, 2, 2, 1),
        # Compact crossguard, not wider than the blade by an absurd amount.
        box([3.2, 4.0, 5.3, 12.8, 5.5, 10.7], 3, 2, 0, 4),
        box([6.7, 3.5, 4.9, 9.3, 6.1, 11.1], 2, 1, 0, 3),
        # Long, narrow grip and small pommel.
        box([7.0, -7.5, 6.15, 9.0, 3.8, 9.85], 5, 1, 0, 2, 3, 0),
        box([6.8, -3.8, 5.95, 9.2, -3.1, 10.05], 3, 2, 0, 4),
        box([6.8, -1.0, 5.95, 9.2, -0.3, 10.05], 3, 2, 0, 4),
        box([6.25, -9.0, 5.45, 9.75, -7.0, 10.55], 3, 2, 0, 4),
    ]
    model = {
        "parent": "minecraft:item/handheld",
        "textures": {"all": "minecraft:item/blackout_berserker"},
        "display": {
            "firstperson_righthand": {"rotation": [0, -90, 15], "translation": [0, 2.0, 0.5], "scale": [0.58, 0.58, 0.58]},
            "firstperson_lefthand": {"rotation": [0, 90, -15], "translation": [0, 2.0, 0.5], "scale": [0.58, 0.58, 0.58]},
            "thirdperson_righthand": {"rotation": [0, -90, 55], "translation": [0, 3.0, 0.5], "scale": [0.72, 0.72, 0.72]},
            "thirdperson_lefthand": {"rotation": [0, 90, -55], "translation": [0, 3.0, 0.5], "scale": [0.72, 0.72, 0.72]}
        },
        "elements": e,
    }
    MODEL.write_text(json.dumps(model, indent=2) + "\n", encoding="utf-8")
    ITEM.write_text(json.dumps({"model":{"type":"minecraft:model","model":"minecraft:item/vanillatouch/blackout_berserker"}}, indent=2)+"\n", encoding="utf-8")
    print("Generated elongated Blackout sword: 31.5 units tall with slim blade and grip")

if __name__ == "__main__":
    main()
