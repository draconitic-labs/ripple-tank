#!/usr/bin/env python3
"""Turn a saved tank into two 96 by 40 pin pictures: python3 pins.py evolved.ripple.json OUTPUT_FOLDER"""
import json
import struct
import sys
import zlib
from pathlib import Path

LEFT, TOP, COLUMNS, ROWS = 8, 20, 96, 40  # the part of the 200 by 120 tank that is shown, two cells to a pin


def pool(field, width):
    def cell(row, column):
        at = [(TOP + 2 * row + i) * width + LEFT + 2 * column + j for i in (0, 1) for j in (0, 1)]
        return sum(float(field[k]) for k in at) / 4
    return [[cell(r, c) for c in range(COLUMNS)] for r in range(ROWS)]


def beside_nearby_peak(rows):
    peaks = [max(abs(rows[r][k]) for r in range(ROWS) for k in range(max(0, c - 6), min(COLUMNS, c + 7)))
             for c in range(COLUMNS)]
    return [[rows[r][c] / max(peaks[c], 1e-12) for c in range(COLUMNS)] for r in range(ROWS)]


def png(path, pins, scale=10):
    line = lambda row: b"\0" + b"".join((b"\0" if pin else b"\xff") * scale for pin in row)
    body = b"".join(line(row) * scale for row in pins)
    chunk = lambda name, data: struct.pack(">I", len(data)) + name + data + struct.pack(">I", zlib.crc32(name + data))
    size = struct.pack(">IIBBBBB", COLUMNS * scale, ROWS * scale, 8, 0, 0, 0, 0)
    path.write_bytes(b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", size) + chunk(b"IDAT", zlib.compress(body, 9)) + chunk(b"IEND", b""))


tank, folder = json.loads(Path(sys.argv[1]).read_text()), Path(sys.argv[2])
width = tank["config"]["nx"]
wall = [[value > 0.4 for value in row] for row in pool(tank["walls"], width)]
barrier = max(c for row in wall for c, solid in enumerate(row) if solid)
height = beside_nearby_peak(pool(tank["eta"], width))
motion = beside_nearby_peak([[max(value, 0) ** 0.5 for value in row] for row in pool(tank["intensity"], width)])
cells = [(r, c) for r in range(ROWS) for c in range(COLUMNS)]
crests, quiet = ([[False] * COLUMNS for _ in range(ROWS)] for _ in range(2))
for r, c in cells:
    crests[r][c] = wall[r][c] or height[r][c] > 0.45
    quiet[r][c] = wall[r][c] or (c > barrier and motion[r][c] < 0.30)
png(folder / "crests.png", crests)
png(folder / "quiet-lanes.png", quiet)
