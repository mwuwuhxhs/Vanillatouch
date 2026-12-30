#!/usr/bin/env python3
"""Generate the tiny pixel-art chain texture used by Vanilla Touch."""
import os, struct, zlib

W = H = 16
pixels = [[(0, 0, 0, 0) for _ in range(W)] for _ in range(H)]

def put(x, y, color):
    if 0 <= x < W and 0 <= y < H:
        pixels[y][x] = color

outline = (35, 38, 42, 255)
shadow = (75, 82, 88, 255)
steel = (155, 164, 170, 255)
light = (218, 224, 226, 255)

# Two chunky, interlocking pixel-art chain links.
# Each link is deliberately angular to match Minecraft's pixel style.
for x, y in [(1, 2), (8, 7)]:
    # dark outer ring
    for dx in range(6):
        put(x + dx, y, outline); put(x + dx, y + 6, outline)
    for dy in range(7):
        put(x, y + dy, outline); put(x + 5, y + dy, outline)
    # steel body and inner opening
    for dx in range(1, 5):
        put(x + dx, y + 1, steel); put(x + dx, y + 5, shadow)
    put(x + 1, y + 2, light); put(x + 4, y + 2, steel)
    put(x + 1, y + 3, steel); put(x + 4, y + 3, shadow)
    put(x + 1, y + 4, shadow); put(x + 4, y + 4, steel)
    # hollow center
    for dy in (2, 3, 4):
        for dx in (2, 3):
            put(x + dx, y + dy, (0, 0, 0, 0))

# Small connecting rivets and highlights add a heavy forged-metal look.
for x, y in [(6, 5), (7, 6), (0, 10), (15, 1)]:
    put(x, y, light)

def chunk(tag, data):
    return struct.pack(">I", len(data)) + tag + data + struct.pack(">I", zlib.crc32(tag + data) & 0xffffffff)

raw = b"".join(b"\x00" + bytes(c for px in row for c in px) for row in pixels)
png = b"\x89PNG\r\n\x1a\n"
png += chunk(b"IHDR", struct.pack(">2I5B", W, H, 8, 6, 0, 0, 0))
png += chunk(b"IDAT", zlib.compress(raw, 9))
png += chunk(b"IEND", b"")

out = "assets/minecraft/textures/item/vanillatouch_chain.png"
os.makedirs(os.path.dirname(out), exist_ok=True)
with open(out, "wb") as f:
    f.write(png)
print(f"Generated {out} ({W}x{H})")
