#!/usr/bin/env python3
"""Generate a 192x192 pixel-art grass block app icon (PNG) using only stdlib."""
import struct, sys, zlib

W = H = 192

def h(x, y):
    n = (x * 374761393 + y * 668265263) & 0xFFFFFFFF
    n = ((n ^ (n >> 13)) * 1274126177) & 0xFFFFFFFF
    n ^= n >> 16
    return (n & 0xFFFFFF) / float(0xFFFFFF)

def in_poly(px, py, poly):
    inside = False
    j = len(poly) - 1
    for i in range(len(poly)):
        xi, yi = poly[i]
        xj, yj = poly[j]
        if ((yi > py) != (yj > py)) and (px < (xj - xi) * (py - yi) / float(yj - yi) + xi):
            inside = not inside
        j = i
    return inside

TOP = [(96, 26), (170, 60), (96, 94), (22, 60)]
LEFT = [(22, 60), (96, 94), (96, 166), (22, 132)]
RIGHT = [(96, 94), (170, 60), (170, 132), (96, 166)]

def clamp(v):
    return 0 if v < 0 else 255 if v > 255 else int(v)

rows = []
for y in range(H):
    row = bytearray([0])  # filter type 0
    for x in range(W):
        # sky gradient background
        t = y / float(H)
        r, g, b = 70 + 90 * t, 140 + 70 * t, 210 + 30 * t
        px, py = x + 0.5, y + 0.5
        if in_poly(px, py, TOP):
            f = 0.85 + h(x // 6, y // 6) * 0.3
            r, g, b = 92 * f, 168 * f, 58 * f
            if ((x // 12) + (y // 12)) % 5 == 0:
                r, g, b = r * 0.82, g * 0.82, b * 0.82
        elif in_poly(px, py, LEFT):
            # grass lip on top ~ 14px, then dirt
            lip = 94 + ((x - 22) * (166 - 94)) / 74.0
            f = 0.82 + h(x // 5, y // 5) * 0.3
            if y < lip - 6 + (h(x // 3, 7) * 14 - 7):
                r, g, b = 84 * f, 152 * f, 54 * f
            else:
                r, g, b = 137 * 0.92 * f, 92 * 0.92 * f, 58 * 0.92 * f
        elif in_poly(px, py, RIGHT):
            f = 0.82 + h(x // 5, y // 5) * 0.3
            r, g, b = 122 * f, 80 * f, 50 * f
        # subtle rounded corners
        cx, cy = min(x, W - 1 - x), min(y, H - 1 - y)
        if cx < 18 and cy < 18 and (cx - 18) ** 2 + (cy - 18) ** 2 > 18 ** 2:
            row += bytes((0, 0, 0, 0))
        else:
            row += bytes((clamp(r), clamp(g), clamp(b), 255))
    rows.append(bytes(row))

def chunk(tag, data):
    return struct.pack(">I", len(data)) + tag + data + struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF)

raw = b"".join(rows)
png = b"\x89PNG\r\n\x1a\n"
png += chunk(b"IHDR", struct.pack(">IIBBBBB", W, H, 8, 6, 0, 0, 0))
png += chunk(b"IDAT", zlib.compress(raw, 9))
png += chunk(b"IEND", b"")

out = sys.argv[1] if len(sys.argv) > 1 else "ic_launcher.png"
with open(out, "wb") as f:
    f.write(png)
print("wrote", out, len(png), "bytes")
