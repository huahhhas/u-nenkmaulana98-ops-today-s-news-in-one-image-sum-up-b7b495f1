#!/usr/bin/env python3
"""THE SUNDAY EDITION -- 6 December 2026.

A procedural newspaper front page summing up world news of Sunday
6 December 2026 (UTC). Pure Python stdlib: a small built-in 5x7 bitmap
font, pure-Python raster drawing, and a zlib/struct PNG writer.
No network, no randomness, no clock -- output is deterministic.
Writes ONE PNG to $MAKEFUN_OUTPUT_DIR/entry.png (default /output).
"""
import os
import struct
import zlib

W, H = 1024, 1024

# ---------------------------------------------------------------- font 5x7
# Each glyph: 7 rows of 5 cells, '#' = ink, '.' = empty.
FONT = {
    'A': ("01110", "10001", "10001", "11111", "10001", "10001", "10001"),
    'B': ("11110", "10001", "10001", "11110", "10001", "10001", "11110"),
    'C': ("01110", "10001", "10000", "10000", "10000", "10001", "01110"),
    'D': ("11110", "10001", "10001", "10001", "10001", "10001", "11110"),
    'E': ("11111", "10000", "10000", "11110", "10000", "10000", "11111"),
    'F': ("11111", "10000", "10000", "11110", "10000", "10000", "10000"),
    'G': ("01110", "10001", "10000", "10111", "10001", "10001", "01111"),
    'H': ("10001", "10001", "10001", "11111", "10001", "10001", "10001"),
    'I': ("01110", "00100", "00100", "00100", "00100", "00100", "01110"),
    'J': ("00111", "00010", "00010", "00010", "00010", "10010", "01100"),
    'K': ("10001", "10010", "10100", "11000", "10100", "10010", "10001"),
    'L': ("10000", "10000", "10000", "10000", "10000", "10000", "11111"),
    'M': ("10001", "11011", "10101", "10101", "10001", "10001", "10001"),
    'N': ("10001", "11001", "10101", "10011", "10001", "10001", "10001"),
    'O': ("01110", "10001", "10001", "10001", "10001", "10001", "01110"),
    'P': ("11110", "10001", "10001", "11110", "10000", "10000", "10000"),
    'Q': ("01110", "10001", "10001", "10001", "10101", "10010", "01101"),
    'R': ("11110", "10001", "10001", "11110", "10100", "10010", "10001"),
    'S': ("01111", "10000", "10000", "01110", "00001", "00001", "11110"),
    'T': ("11111", "00100", "00100", "00100", "00100", "00100", "00100"),
    'U': ("10001", "10001", "10001", "10001", "10001", "10001", "01110"),
    'V': ("10001", "10001", "10001", "10001", "10001", "01010", "00100"),
    'W': ("10001", "10001", "10001", "10101", "10101", "10101", "01010"),
    'X': ("10001", "10001", "01010", "00100", "01010", "10001", "10001"),
    'Y': ("10001", "10001", "01010", "00100", "00100", "00100", "00100"),
    'Z': ("11111", "00001", "00010", "00100", "01000", "10000", "11111"),
    'a': ("00000", "00000", "01110", "00001", "01111", "10001", "01111"),
    'b': ("10000", "10000", "10110", "11001", "10001", "10001", "11110"),
    'c': ("00000", "00000", "01110", "10000", "10000", "10001", "01110"),
    'd': ("00001", "00001", "01101", "10011", "10001", "10001", "01111"),
    'e': ("00000", "00000", "01110", "10001", "11111", "10000", "01110"),
    'f': ("00110", "01001", "01000", "11110", "01000", "01000", "01000"),
    'g': ("00000", "01111", "10001", "10001", "01111", "00001", "01110"),
    'h': ("10000", "10000", "10110", "11001", "10001", "10001", "10001"),
    'i': ("00100", "00000", "01100", "00100", "00100", "00100", "01110"),
    'j': ("00010", "00000", "00110", "00010", "00010", "10010", "01100"),
    'k': ("10000", "10000", "10010", "10100", "11000", "10100", "10010"),
    'l': ("01100", "00100", "00100", "00100", "00100", "00100", "01110"),
    'm': ("00000", "00000", "11010", "10101", "10101", "10101", "10101"),
    'n': ("00000", "00000", "10110", "11001", "10001", "10001", "10001"),
    'o': ("00000", "00000", "01110", "10001", "10001", "10001", "01110"),
    'p': ("00000", "00000", "10110", "11001", "10001", "11110", "10000"),
    'q': ("00000", "00000", "01101", "10011", "10001", "01111", "00001"),
    'r': ("00000", "00000", "10110", "11001", "10000", "10000", "10000"),
    's': ("00000", "00000", "01111", "10000", "01110", "00001", "11110"),
    't': ("00100", "00100", "11110", "00100", "00100", "00100", "00011"),
    'u': ("00000", "00000", "10001", "10001", "10001", "10011", "01101"),
    'v': ("00000", "00000", "10001", "10001", "10001", "01010", "00100"),
    'w': ("00000", "00000", "10001", "10101", "10101", "10101", "01010"),
    'x': ("00000", "00000", "10001", "01010", "00100", "01010", "10001"),
    'y': ("00000", "00000", "10001", "10001", "01111", "00001", "01110"),
    'z': ("00000", "00000", "11111", "00010", "00100", "01000", "11111"),
    '0': ("01110", "10001", "10011", "10101", "11001", "10001", "01110"),
    '1': ("00100", "01100", "00100", "00100", "00100", "00100", "01110"),
    '2': ("01110", "10001", "00001", "00110", "01000", "10000", "11111"),
    '3': ("11111", "00010", "00100", "00010", "00001", "10001", "01110"),
    '4': ("00010", "00110", "01010", "10010", "11111", "00010", "00010"),
    '5': ("11111", "10000", "11110", "00001", "00001", "10001", "01110"),
    '6': ("00110", "01000", "10000", "11110", "10001", "10001", "01110"),
    '7': ("11111", "00001", "00010", "00100", "01000", "01000", "01000"),
    '8': ("01110", "10001", "10001", "01110", "10001", "10001", "01110"),
    '9': ("01110", "10001", "10001", "01111", "00001", "00010", "01100"),
    ' ': ("00000", "00000", "00000", "00000", "00000", "00000", "00000"),
    '.': ("00000", "00000", "00000", "00000", "00000", "01100", "01100"),
    ',': ("00000", "00000", "00000", "00000", "01100", "00100", "01000"),
    ';': ("00000", "01100", "00000", "01100", "01100", "00100", "01000"),
    ':': ("00000", "01100", "00000", "01100", "01100", "00000", "00000"),
    '!': ("00100", "00100", "00100", "00100", "00100", "00000", "00100"),
    '?': ("01110", "10001", "00001", "00010", "00100", "00000", "00100"),
    '-': ("00000", "00000", "00000", "01110", "00000", "00000", "00000"),
    '\u2014': ("00000", "00000", "00000", "11111", "00000", "00000", "00000"),
    "'": ("00100", "00100", "01000", "00000", "00000", "00000", "00000"),
    '"': ("01010", "01010", "00000", "00000", "00000", "00000", "00000"),
    '(': ("00010", "00100", "01000", "01000", "01000", "00100", "00010"),
    ')': ("01000", "00100", "00010", "00010", "00010", "00100", "01000"),
    '&': ("01100", "10010", "10100", "01000", "10101", "10010", "01101"),
    '%': ("11001", "11010", "00010", "00100", "01000", "01011", "10011"),
    '$': ("00100", "01111", "10100", "01110", "00101", "11110", "00100"),
    '#': ("01010", "01010", "11111", "01010", "11111", "01010", "01010"),
    '@': ("01110", "10001", "10111", "10101", "10110", "10000", "01110"),
    '*': ("00000", "10101", "01110", "10101", "00000", "00000", "00000"),
    '+': ("00000", "00100", "00100", "11111", "00100", "00100", "00000"),
    '=': ("00000", "00000", "11111", "00000", "11111", "00000", "00000"),
    '/': ("00001", "00010", "00010", "00100", "01000", "01000", "10000"),
    '\\': ("10000", "01000", "01000", "00100", "00010", "00010", "00001"),
    '<': ("00010", "00100", "01000", "10000", "01000", "00100", "00010"),
    '>': ("01000", "00100", "00010", "00001", "00010", "00100", "01000"),
    '\u2022': ("00000", "00000", "01100", "01100", "01100", "00000", "00000"),
    '\u2019': ("00100", "00100", "01000", "00000", "00000", "00000", "00000"),
    '\u2018': ("00100", "00100", "00010", "00000", "00000", "00000", "00000"),
    '\u201c': ("01010", "01010", "00100", "00000", "00000", "00000", "00000"),
    '\u201d': ("01010", "01010", "00100", "00000", "00000", "00000", "00000"),
}
BLANK = ("00000",) * 7


def text_width(s, scale):
    return sum(6 for _ in s) * scale - scale if s else 0


def wrap(text, max_w, scale):
    """Greedy word wrap; returns list of lines, each <= max_w px."""
    lines, cur = [], ""
    for word in text.split(" "):
        trial = word if not cur else cur + " " + word
        if text_width(trial, scale) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


# ------------------------------------------------------------------ canvas
PAPER = (253, 246, 233)
INK = (26, 26, 26)
RED = (163, 22, 33)
BLUE = (28, 58, 112)
GREY = (110, 105, 95)
LIGHT = (238, 228, 210)
SKY = (183, 214, 232)
GREEN = (46, 110, 66)
ORANGE = (214, 96, 24)
GOLD = (201, 162, 39)


class Canvas:
    def __init__(self, w, h, bg):
        self.w, self.h = w, h
        self.px = bytearray(bg * (w * h))

    def set(self, x, y, c):
        if 0 <= x < self.w and 0 <= y < self.h:
            i = (y * self.w + x) * 3
            self.px[i:i + 3] = bytes(c)

    def rect(self, x, y, w, h, c):
        for yy in range(max(0, y), min(self.h, y + h)):
            i = (yy * self.w + max(0, x)) * 3
            n = min(self.w, x + w) - max(0, x)
            if n > 0:
                self.px[i:i + n * 3] = bytes(c) * n

    def hline(self, x, y, w, c, t=1):
        self.rect(x, y, w, t, c)

    def vline(self, x, y, h, c, t=1):
        self.rect(x, y, t, h, c)

    def box(self, x, y, w, h, c, t=2):
        self.hline(x, y, w, c, t)
        self.hline(x, y + h - t, w, c, t)
        self.vline(x, y, h, c, t)
        self.vline(x + w - t, y, h, c, t)

    def disc(self, cx, cy, r, c):
        for yy in range(cy - r, cy + r + 1):
            dx = int((r * r - (yy - cy) ** 2) ** 0.5)
            self.rect(cx - dx, yy, 2 * dx + 1, 1, c)

    def tri(self, x0, y0, x1, y1, x2, y2, c):
        # filled triangle via scanlines
        ys = sorted([(x0, y0), (x1, y1), (x2, y2)], key=lambda p: p[1])
        (ax, ay), (bx, by), (cx, cy) = ys
        def edge(xa, ya, xb, yb, y):
            if yb == ya:
                return xa
            return xa + (xb - xa) * (y - ya) / (yb - ya)
        for y in range(ay, cy + 1):
            if y < by:
                xa, xb = edge(ax, ay, bx, by, y), edge(ax, ay, cx, cy, y)
            else:
                xa, xb = edge(bx, by, cx, cy, y), edge(ax, ay, cx, cy, y)
            if xa > xb:
                xa, xb = xb, xa
            self.rect(int(xa), y, int(xb) - int(xa) + 1, 1, c)

    def glyph(self, x, y, ch, scale, c):
        g = FONT.get(ch, BLANK)
        for r in range(7):
            row = g[r]
            for col in range(5):
                if row[col] == '1':
                    self.rect(x + col * scale, y + r * scale, scale, scale, c)

    def text(self, x, y, s, scale, c, align="left"):
        if align == "center":
            x -= text_width(s, scale) // 2
        elif align == "right":
            x -= text_width(s, scale)
        cx = x
        for ch in s:
            self.glyph(cx, y, ch, scale, c)
            cx += 6 * scale
        return cx

    def para(self, x, y, text, max_w, scale, c, pitch=None):
        pitch = pitch or (7 * scale + 4)
        yy = y
        for line in wrap(text, max_w, scale):
            self.text(x, yy, line, scale, c)
            yy += pitch
        return yy


def write_png(path, cv):
    raw = bytearray()
    stride = cv.w * 3
    for y in range(cv.h):
        raw.append(0)
        raw += cv.px[y * stride:(y + 1) * stride]
    comp = zlib.compress(bytes(raw), 9)

    def chunk(typ, data):
        c = struct.pack(">I", len(data)) + typ + data
        return c + struct.pack(">I", zlib.crc32(typ + data) & 0xFFFFFFFF)

    png = b"\x89PNG\r\n\x1a\n"
    png += chunk(b"IHDR", struct.pack(">IIBBBBB", cv.w, cv.h, 8, 2, 0, 0, 0))
    png += chunk(b"IDAT", comp)
    png += chunk(b"IEND", b"")
    with open(path, "wb") as f:
        f.write(png)
    return len(png)


# ------------------------------------------------------------------ scenes
def scene_whitehouse(cv, x, y, w, h):
    """White House facade with flag, drawn from rectangles/triangles."""
    cv.rect(x, y, w, h, SKY)
    cv.disc(x + w - 46, y + 26, 22, (255, 236, 170))          # sun
    cv.rect(x, y + h - 26, w, 26, (120, 160, 110))            # lawn
    # flag pole + US flag
    px, py = x + 22, y + 18
    cv.vline(px, py, 96, INK, 3)
    for i in range(7):
        cv.rect(px + 3, py + i * 6, 52, 6, (178, 34, 52) if i % 2 == 0 else (255, 255, 255))
    cv.rect(px + 3, py, 22, 24, BLUE)
    for r in range(3):
        for c in range(4):
            cv.disc(px + 6 + c * 5, py + 4 + r * 7, 1, (255, 255, 255))
    # building
    bx, by, bw, bh = x + 70, y + 78, w - 96, h - 104
    cv.rect(bx, by, bw, bh, (245, 240, 228))
    cv.box(bx, by, bw, bh, INK, 2)
    cv.tri(bx + 8, by, bx + bw // 2, by - 34, bx + bw - 8, by, (235, 228, 210))
    cv.rect(bx + 8, by - 2, bw - 16, 4, INK)
    for i in range(5):
        cx0 = bx + 18 + i * ((bw - 36) // 4)
        cv.rect(cx0, by + 26, 12, bh - 52, (210, 202, 184))
        cv.rect(cx0 - 2, by + 22, 16, 6, INK)
        cv.rect(cx0 - 2, by + bh - 30, 16, 6, INK)
    cv.rect(bx + bw // 2 - 14, by + bh - 34, 28, 34, (90, 70, 50))
    cv.disc(bx + bw // 2 + 8, by + bh - 17, 2, GOLD)


def scene_skyline(cv, x, y, w, h):
    """Beirut skyline with a raised placard; fits inside the band."""
    cv.rect(x, y, w, h, (226, 214, 190))
    cv.disc(x + w - 30, y + 16, 12, (255, 236, 170))
    base = y + h - 6
    bw = max(18, w // 8)
    heights = [20, 34, 26, 42, 28, 38, 22, 32]
    for i in range(8):
        bx = x + i * bw
        if bx + bw - 4 > x + w:
            break
        bh = heights[i]
        cv.rect(bx + 2, base - bh, bw - 4, bh, (96, 96, 104) if i % 2 else (70, 70, 80))
        for wy in range(base - bh + 5, base - 3, 10):
            for wx in range(bx + 6, bx + bw - 8, 9):
                cv.rect(wx, wy, 3, 4, (255, 220, 120))
    cv.rect(x, base, w, 6, (120, 160, 110))
    # placard, left
    px = x + 12
    cv.vline(px + 18, y + 22, 24, INK, 2)
    cv.rect(px, y + 6, 38, 22, (255, 255, 255))
    cv.box(px, y + 6, 38, 22, RED, 2)
    cv.hline(px + 6, y + 13, 26, RED, 2)
    cv.hline(px + 6, y + 20, 26, RED, 2)


def scene_chip(cv, x, y, w, h):
    """A microchip with a falling chart line; fits inside the band."""
    cv.rect(x, y, w, h, (214, 228, 238))
    cx, cy = x + 14, y + 12
    for i in range(4):
        cv.vline(cx + 6 + i * 11, y + 4, 8, INK, 2)
        cv.vline(cx + 6 + i * 11, cy + 32, 8, INK, 2)
        cv.hline(x + 6, cy + 6 + i * 8, 8, INK, 2)
        cv.hline(cx + 46, cy + 6 + i * 8, 8, INK, 2)
    cv.rect(cx, cy, 54, 32, INK)
    cv.rect(cx + 5, cy + 5, 44, 22, (30, 90, 70))
    cv.text(cx + 15, cy + 10, "AI", 2, (120, 200, 160))
    # falling line chart on the right
    ox, oy = x + 84, y + 8
    cw2 = w - 100
    cv.hline(ox, oy + 36, cw2, INK, 2)
    cv.vline(ox, oy, 38, INK, 2)
    pts = [(ox + 4, oy + 4), (ox + cw2 // 3, oy + 10),
           (ox + 2 * cw2 // 3, oy + 8), (ox + cw2 - 6, oy + 30)]
    for (ax, ay), (bx, by) in zip(pts, pts[1:]):
        steps = max(abs(bx - ax), abs(by - ay), 1)
        for s in range(steps + 1):
            cv.disc(ax + (bx - ax) * s // steps, ay + (by - ay) * s // steps, 2, RED)
    for px_, py_ in pts:
        cv.disc(px_, py_, 3, RED)


def scene_peace(cv, x, y, w, h):
    """Dove over tents: Gaza stabilisation force; fits inside the band."""
    cv.rect(x, y, w, h, SKY)
    cv.disc(x + w - 30, y + 16, 12, (255, 236, 170))
    cv.rect(x, y + h - 10, w, 10, (196, 178, 140))
    for tx in (x + 10, x + 52, x + 94):
        cv.tri(tx, y + h - 10, tx + 30, y + h - 10, tx + 15, y + h - 30, (240, 236, 222))
        cv.rect(tx + 11, y + h - 20, 7, 10, INK)
    dx, dy = x + w // 2 + 30, y + 22
    cv.disc(dx, dy, 11, (255, 255, 255))
    cv.tri(dx - 20, dy - 4, dx - 2, dy, dx - 15, dy + 8, (255, 255, 255))
    cv.tri(dx + 4, dy - 16, dx + 20, dy - 22, dx + 10, dy - 4, (240, 240, 240))
    cv.disc(dx + 12, dy - 5, 6, (255, 255, 255))
    cv.disc(dx + 15, dy - 7, 1, INK)
    cv.tri(dx + 18, dy - 5, dx + 26, dy - 3, dx + 18, dy - 1, GOLD)
    cv.hline(dx - 30, dy + 24, 44, GREEN, 2)
    for lx in range(dx - 27, dx + 12, 8):
        cv.disc(lx, dy + 21, 3, GREEN)


def scene_tunnel(cv, x, y, w, h):
    """Expressway tunnel with flames and a lorry; fits inside the band."""
    cv.rect(x, y, w, h, (60, 62, 72))
    cx = x + w // 2
    cv.disc(cx, y + h, 42, (40, 40, 48))
    cv.disc(cx, y + h, 30, (140, 140, 150))
    cv.rect(x, y + h - 10, w, 10, (90, 90, 96))
    cv.hline(x, y + h - 10, w, (255, 220, 120), 2)
    for lx in range(x + 8, x + w - 8, 22):
        cv.rect(lx, y + h - 5, 10, 3, (255, 255, 255))
    lx, ly = cx - 26, y + h - 26
    cv.rect(lx, ly, 38, 14, (200, 60, 40))
    cv.rect(lx + 38, ly + 4, 14, 10, (220, 90, 50))
    cv.rect(lx + 41, ly + 6, 8, 5, SKY)
    cv.disc(lx + 8, ly + 15, 4, INK)
    cv.disc(lx + 30, ly + 15, 4, INK)
    cv.disc(lx + 46, ly + 15, 4, INK)
    for fx, fh in [(lx + 4, 12), (lx + 16, 16), (lx + 28, 11)]:
        cv.tri(fx, ly, fx + 7, ly, fx + 3, ly - fh, ORANGE)
        cv.tri(fx + 2, ly, fx + 5, ly, fx + 3, ly - fh + 6, (255, 200, 60))


def scene_cricket(cv, x, y, w, h):
    """Cricket stumps, bat and ball on a green outfield; fits the band."""
    cv.rect(x, y, w, h, SKY)
    cv.rect(x, y + h - 14, w, 14, (96, 160, 96))
    cv.hline(x, y + h - 14, w, (255, 255, 255), 2)
    sx = x + w // 2 - 14
    for i in range(3):
        cv.vline(sx + i * 10, y + h - 40, 26, (240, 220, 160), 4)
    cv.hline(sx - 2, y + h - 42, 24, (240, 220, 160), 3)
    bx, by = x + 34, y + h - 16
    for s in range(24):
        cv.disc(bx + s // 2, by - s, 4, (190, 150, 100))
    cv.rect(bx + 10, by - 24, 5, 12, (120, 85, 50))
    cv.disc(x + w - 40, y + h - 28, 8, RED)
    cv.hline(x + w - 46, y + h - 31, 12, (255, 255, 255), 2)
    cv.rect(x + 10, y + 8, 104, 22, (255, 255, 255))
    cv.box(x + 10, y + 8, 104, 22, INK, 2)
    cv.text(x + 17, y + 14, "IND v SL", 2, INK)


# ------------------------------------------------------------------- page
LEAD = {
    "kicker": "LEAD STORY  •  WASHINGTON",
    "headline": "TRUMP NAMES WALTZ AS PRESS SECRETARY",
    "deck": ("President Donald Trump late on Friday named United Nations "
             "Ambassador Mike Waltz as the next White House press secretary. "
             "Waltz, a former national security adviser, starts in the role "
             "on 1 January 2027."),
    "source": "Source: Associated Press — 6 December 2026",
}

CARDS = [
    {
        "kicker": "LEBANON",
        "headline": "Hezbollah vows more protests",
        "body": ("Naim Qassem vowed a political campaign of protests "
                 "against the Lebanese government."),
        "source": "Reuters",
        "scene": scene_skyline,
    },
    {
        "kicker": "TECH  •  MARKETS",
        "headline": "Nvidia delays quarterly filing",
        "body": ("The chipmaker delayed its 10-Q filing, citing weak "
                 "financial controls."),
        "source": "Reuters",
        "scene": scene_chip,
    },
    {
        "kicker": "MIDDLE EAST",
        "headline": "Gaza force may enter in a month",
        "body": ("The Board of Peace told the AP a stabilisation force "
                 "could enter Gaza within a month."),
        "source": "Associated Press",
        "scene": scene_peace,
    },
    {
        "kicker": "CHINA",
        "headline": "Tunnel truck fire kills 26",
        "body": ("A lorry caught fire inside an expressway tunnel in China, "
                 "killing 26 people, Chinese state media reported."),
        "source": "Xinhua",
        "scene": scene_tunnel,
    },
    {
        "kicker": "SPORT  •  CRICKET",
        "headline": "Rahul named India ODI vice-captain",
        "body": ("KL Rahul will be India's vice-captain for the one-day "
                 "series against Sri Lanka, replacing Shreyas Iyer."),
        "source": "The Daily Jagran",
        "scene": scene_cricket,
    },
]


def build():
    cv = Canvas(W, H, PAPER)
    M = 30
    # outer frame
    cv.box(14, 14, W - 28, H - 28, INK, 3)

    # ---- masthead
    cv.text(W // 2, 34, "THE SUNDAY EDITION", 6, INK, align="center")
    cv.hline(M, 96, W - 2 * M, INK, 3)
    cv.hline(M, 102, W - 2 * M, INK, 1)
    cv.text(W // 2, 112, "SUNDAY, 6 DECEMBER 2026  •  WORLD NEWS IN ONE PAGE",
            2, INK, align="center")

    # ---- lead story card
    lx, ly, lw, lh = M, 140, W - 2 * M, 300
    cv.rect(lx, ly, lw, lh, (255, 251, 242))
    cv.box(lx, ly, lw, lh, INK, 2)
    cv.hline(lx, ly + 2, lw, RED, 5)
    tx = lx + 20
    cv.text(tx, ly + 22, LEAD["kicker"], 2, RED)
    # headline, wrapped at scale 4 in the text column
    text_w = 600
    y = ly + 52
    for line in wrap(LEAD["headline"], text_w, 4):
        cv.text(tx, y, line, 4, INK)
        y += 36
    y += 6
    y = cv.para(tx, y, LEAD["deck"], text_w, 2, INK)
    y += 10
    cv.hline(tx, y, text_w, GREY, 1)
    cv.text(tx, y + 10, LEAD["source"], 2, INK)
    # lead scene, right side
    sx, sy, sw, sh = lx + lw - 330, ly + 16, 310, lh - 32
    cv.box(sx, sy, sw, sh, INK, 2)
    scene_whitehouse(cv, sx + 2, sy + 2, sw - 4, sh - 4)
    cv.text(sx + sw // 2, sy + sh - 22, "THE WHITE HOUSE", 2, INK, align="center")

    # ---- small cards: row 1 = 3 cards, row 2 = 2 cards
    rows = [(456, 250, [0, 1, 2]), (720, 250, [3, 4])]
    for ry, rh, idxs in rows:
        n = len(idxs)
        gap = 16
        cw = (W - 2 * M - gap * (n - 1)) // n
        for i, ci in enumerate(idxs):
            card = CARDS[ci]
            cx = M + i * (cw + gap)
            cv.rect(cx, ry, cw, rh, (255, 251, 242))
            cv.box(cx, ry, cw, rh, INK, 2)
            # scene band
            cv.box(cx + 2, ry + 2, cw - 4, 56, INK, 1)
            card["scene"](cv, cx + 3, ry + 3, cw - 6, 54)
            ix = cx + 12
            iy = ry + 68
            cv.text(ix, iy, card["kicker"], 2, RED)
            iy += 22
            iy = cv.para(ix, iy, card["headline"], cw - 24, 3, INK, pitch=26)
            iy += 4
            iy = cv.para(ix, iy, card["body"], cw - 24, 2, (60, 58, 52), pitch=16)
            cv.text(ix, ry + rh - 30, "Source: " + card["source"], 2, INK)
            cv.text(ix, ry + rh - 14, "6 December 2026", 2, INK)

    # ---- footer
    cv.text(W // 2, 986,
            "Stories reported 5-6 December 2026  •  Sources: AP, Reuters, Xinhua",
            2, GREY, align="center")
    return cv


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.png")
    size = write_png(path, build())
    print(f"wrote {path} ({size} bytes)")


if __name__ == "__main__":
    main()
