# Vanilla Touch

Vanilla Touch is a subtle pixel-art resource pack for Minecraft Java 26.1.2.

## Current totem style

- Keeps the original vanilla Totem of Undying silhouette and 16×16 pixel layout.
- Recolors the gold/brown palette into cool silver, steel, and graphite shades.
- Changes the green eyes to vivid blue with light-cyan highlights.
- Does not add geometry or change the item model.

The build downloads the exact vanilla 26.1.2 totem texture and recolors its palette without moving pixels or changing transparency.

## Build

Run `python3 -m pip install Pillow`, then `python3 tools/generate_totem_texture.py`.


## Blackout Berserker netherite sword

- Replaces only the netherite sword texture; other swords remain vanilla.
- Uses a compact 16×16 silhouette with a slightly broader blade toward the guard.
- Recolors the sword into a restrained near-black charcoal palette.
- The build downloads the exact vanilla 26.1.2 sword texture and generates the replacement.


## White/silver netherite armor

- Recolors both vanilla netherite armor layer textures into a detailed white, silver, and gray palette.
- Preserves the original pixel layout, alpha transparency, shading, and texture details.
- Applies to the complete netherite armor set only; other armor materials are unchanged.
- Generated from the vanilla Minecraft Java 26.1.2 armor textures during the release build.


## Steel crowbar (iron hoe replacement)

- Replaces only the iron hoe with a chunky, volumetric steel crowbar.
- Includes a long shaft, dark wrapped grip, flattened chisel end, and a split curved nail-puller claw.
- Uses a cool steel palette with shaded bevels; other hoe materials remain unchanged.


## Animated light sword (diamond sword replacement)

- Replaces only the diamond sword with a 2D cyan energy blade and a dark graphite hilt.
- Preserves the vanilla 16×16 sword silhouette and uses a vertically stacked animated texture.
- A bright white-cyan highlight sweeps along the blade; the animation is texture-based, with no custom 3D geometry.
- The release build downloads the vanilla Minecraft Java 26.1.2 diamond sword texture and generates all animation frames.
