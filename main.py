#!/usr/bin/env python3
"""news-image-20261129: THE WORLD IN ONE DAY, Sunday 29 November 2026.

Draws a one-page newspaper front page summing up 29 November 2026 world
news: 45 verified stories across 7 regions, 3 lead scenes, 10 mini cards,
a dotted numbered world map, a two-column brief list, a DATE CHECK box,
a weather strip and a sources footer.

Standard library only (os, struct, zlib, math). No network, no time, no
randomness: two runs write byte-identical PNGs. Writes exactly one file,
entry.png, only to $MAKEFUN_OUTPUT_DIR (default /output).
"""

import math
import os
import struct
import zlib

W, H = 1024, 1024

# ---- palette -----------------------------------------------------------
CREAM = (247, 241, 222)
PAPER = (250, 246, 232)
INK = (26, 26, 26)
RED = (176, 30, 36)
DARKRED = (140, 20, 26)
NAVY = (27, 42, 74)
BLUE = (46, 90, 136)
STEEL = (90, 110, 140)
GOLD = (176, 141, 87)
TAN = (201, 162, 39)
GREEN = (46, 110, 62)
GREY = (107, 107, 107)
LIGHTGREY = (210, 203, 186)
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
SKY = (168, 205, 230)
NIGHT = (24, 32, 58)
SAND = (232, 214, 170)

# ---- 5x7 bitmap font (own design; '#' = ink) ---------------------------
_F = {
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
 'j': ("00010", "00000", "00110", "00010", "00010", "00010", "01100"),
 'k': ("10000", "10000", "10010", "10100", "11000", "10100", "10010"),
 'l': ("01100", "00100", "00100", "00100", "00100", "00100", "01110"),
 'm': ("00000", "00000", "11010", "10101", "10101", "10101", "10101"),
 'n': ("00000", "00000", "10110", "11001", "10001", "10001", "10001"),
 'o': ("00000", "00000", "01110", "10001", "10001", "10001", "01110"),
 'p': ("00000", "00000", "10110", "11001", "10001", "11110", "10000"),
 'q': ("00000", "00000", "01101", "10011", "10001", "01111", "00001"),
 'r': ("00000", "00000", "10110", "11001", "10000", "10000", "10000"),
 's': ("00000", "00000", "01111", "10000", "01110", "00001", "11110"),
 't': ("01000", "01000", "11110", "01000", "01000", "01001", "00110"),
 'u': ("00000", "00000", "10001", "10001", "10001", "10011", "01101"),
 'v': ("00000", "00000", "10001", "10001", "10001", "01010", "00100"),
 'w': ("00000", "00000", "10001", "10101", "10101", "10101", "01010"),
 'x': ("00000", "00000", "10001", "01010", "00100", "01010", "10001"),
 'y': ("00000", "00000", "10001", "10001", "01111", "00001", "01110"),
 'z': ("00000", "00000", "11111", "00010", "00100", "01000", "11111"),
 '0': ("01110", "10001", "10011", "10101", "11001", "10001", "01110"),
 '1': ("00100", "01100", "00100", "00100", "00100", "00100", "01110"),
 '2': ("01110", "10001", "00001", "00110", "01000", "10000", "11111"),
 '3': ("11110", "00001", "00001", "01110", "00001", "00001", "11110"),
 '4': ("00010", "00110", "01010", "10010", "11111", "00010", "00010"),
 '5': ("11111", "10000", "11110", "00001", "00001", "10001", "01110"),
 '6': ("00110", "01000", "10000", "11110", "10001", "10001", "01110"),
 '7': ("11111", "00001", "00010", "00100", "01000", "01000", "01000"),
 '8': ("01110", "10001", "10001", "01110", "10001", "10001", "01110"),
 '9': ("01110", "10001", "10001", "01111", "00001", "00010", "01100"),
 ' ': ("00000", "00000", "00000", "00000", "00000", "00000", "00000"),
 '.': ("00000", "00000", "00000", "00000", "00000", "01100", "01100"),
 ',': ("00000", "00000", "00000", "00000", "01100", "00100", "01000"),
 ':': ("00000", "01100", "01100", "00000", "01100", "01100", "00000"),
 ';': ("00000", "01100", "01100", "00000", "01100", "00100", "01000"),
 '!': ("00100", "00100", "00100", "00100", "00100", "00000", "00100"),
 '?': ("01110", "10001", "00001", "00110", "00100", "00000", "00100"),
 '-': ("00000", "00000", "00000", "01110", "00000", "00000", "00000"),
 '\u2013': ("00000", "00000", "00000", "01110", "00000", "00000", "00000"),
 '\u2014': ("00000", "00000", "00000", "11111", "00000", "00000", "00000"),
 "'": ("00100", "00100", "01000", "00000", "00000", "00000", "00000"),
 '"': ("01010", "01010", "00000", "00000", "00000", "00000", "00000"),
 '(': ("00010", "00100", "01000", "01000", "01000", "00100", "00010"),
 ')': ("01000", "00100", "00010", "00010", "00010", "00100", "01000"),
 '/': ("00001", "00010", "00010", "00100", "01000", "01000", "10000"),
 '%': ("11001", "11010", "00010", "00100", "01000", "01011", "10011"),
 '$': ("00100", "01111", "10100", "01110", "00101", "11110", "00100"),
 '&': ("01100", "10010", "10100", "01000", "10101", "10010", "01101"),
 '+': ("00000", "00100", "00100", "11111", "00100", "00100", "00000"),
 '=': ("00000", "00000", "11111", "00000", "11111", "00000", "00000"),
 '*': ("00000", "10101", "01110", "10101", "00000", "00000", "00000"),
 '#': ("01010", "01010", "11111", "01010", "11111", "01010", "01010"),
 '@': ("01110", "10001", "10111", "10101", "10110", "10000", "01110"),
 '_': ("00000", "00000", "00000", "00000", "00000", "00000", "11111"),
 '\u00b0': ("01100", "10010", "01100", "00000", "00000", "00000", "00000"),
 '\u2022': ("00000", "00000", "01100", "01100", "00000", "00000", "00000"),
 '\u00b7': ("00000", "00000", "00000", "01100", "01100", "00000", "00000"),
 '[': ("01110", "01000", "01000", "01000", "01000", "01000", "01110"),
 ']': ("01110", "00010", "00010", "00010", "00010", "00010", "01110"),
 '<': ("00010", "00100", "01000", "10000", "01000", "00100", "00010"),
 '>': ("01000", "00100", "00010", "00001", "00010", "00100", "01000"),
}
BLANK = ("00000",) * 7


def text_w(s, scale):
    """Pixel width of string s at font scale."""
    return len(s) * 6 * scale - scale


def wrap_text(s, max_w, scale):
    """Greedy word wrap to lines fitting max_w pixels at scale."""
    words = s.split(" ")
    lines, cur = [], ""
    for wd in words:
        trial = wd if not cur else cur + " " + wd
        if text_w(trial, scale) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = wd
    if cur:
        lines.append(cur)
    return lines


class Canvas:
    """RGB canvas with a clip rectangle; all drawing stays inside it."""

    def __init__(self, w=W, h=H, bg=CREAM):
        self.w, self.h = w, h
        self.buf = bytearray(bg[0] for _ in range(w * h * 3))
        # fill properly (bytearray trick above only sets R; do full fill)
        r, g, b = bg
        for i in range(0, w * h * 3, 3):
            self.buf[i] = r
            self.buf[i + 1] = g
            self.buf[i + 2] = b
        self.cx0, self.cy0, self.cx1, self.cy1 = 0, 0, w, h

    def clip(self, x0, y0, x1, y1):
        self.cx0, self.cy0, self.cx1, self.cy1 = x0, y0, x1, y1

    def unclip(self):
        self.cx0, self.cy0, self.cx1, self.cy1 = 0, 0, self.w, self.h

    def px(self, x, y, c):
        if self.cx0 <= x < self.cx1 and self.cy0 <= y < self.cy1:
            i = (y * self.w + x) * 3
            self.buf[i] = c[0]
            self.buf[i + 1] = c[1]
            self.buf[i + 2] = c[2]

    def fill(self, x, y, w, h, c):
        x0, y0 = max(x, self.cx0), max(y, self.cy0)
        x1, y1 = min(x + w, self.cx1), min(y + h, self.cy1)
        for yy in range(y0, y1):
            base = (yy * self.w + x0) * 3
            for xx in range(x1 - x0):
                j = base + xx * 3
                self.buf[j] = c[0]
                self.buf[j + 1] = c[1]
                self.buf[j + 2] = c[2]

    def border(self, x, y, w, h, c, t=1):
        self.fill(x, y, w, t, c)
        self.fill(x, y + h - t, w, t, c)
        self.fill(x, y, t, h, c)
        self.fill(x + w - t, y, t, h, c)

    def hline(self, x, y, w, c, t=1):
        self.fill(x, y, w, t, c)

    def vline(self, x, y, h, c, t=1):
        self.fill(x, y, t, h, c)

    def line(self, x0, y0, x1, y1, c, t=1):
        dx, dy = abs(x1 - x0), abs(y1 - y0)
        sx = 1 if x0 < x1 else -1
        sy = 1 if y0 < y1 else -1
        err = dx - dy
        x, y = x0, y0
        while True:
            for a in range(t):
                for b in range(t):
                    self.px(x + a, y + b, c)
            if x == x1 and y == y1:
                return
            e2 = 2 * err
            if e2 > -dy:
                err -= dy
                x += sx
            if e2 < dx:
                err += dx
                y += sy

    def circle(self, cx, cy, r, c, fill=True):
        if fill:
            for dy in range(-r, r + 1):
                half = int(math.sqrt(max(0, r * r - dy * dy)))
                self.fill(cx - half, cy + dy, half * 2 + 1, 1, c)
        else:
            for a in range(360):
                t = math.radians(a)
                self.px(cx + int(r * math.cos(t)), cy + int(r * math.sin(t)), c)

    def ellipse(self, cx, cy, rx, ry, c):
        for dy in range(-ry, ry + 1):
            half = int(rx * math.sqrt(max(0.0, 1.0 - (dy * dy) / float(ry * ry))))
            self.fill(cx - half, cy + dy, half * 2 + 1, 1, c)

    def tri(self, pts, c):
        """Filled triangle, scanline."""
        (x0, y0), (x1, y1), (x2, y2) = pts
        ymin, ymax = min(y0, y1, y2), max(y0, y1, y2)
        for y in range(ymin, ymax + 1):
            xs = []
            for (ax, ay), (bx, by) in (((x0, y0), (x1, y1)), ((x1, y1), (x2, y2)),
                                       ((x2, y2), (x0, y0))):
                if ay == by:
                    continue
                if min(ay, by) <= y < max(ay, by):
                    xs.append(ax + (y - ay) * (bx - ax) / (by - ay))
            if len(xs) >= 2:
                self.fill(int(min(xs)), y, int(max(xs)) - int(min(xs)) + 1, 1, c)

    def text(self, s, x, y, scale, c):
        """Draw text; returns x just past the last glyph."""
        cx = x
        for ch in s:
            g = _F.get(ch, BLANK)
            for row in range(7):
                bits = g[row]
                for col in range(5):
                    if bits[col] == "1":
                        self.fill(cx + col * scale, y + row * scale, scale, scale, c)
            cx += 6 * scale
        return cx

    def text_center(self, s, cx, y, scale, c):
        self.text(s, cx - text_w(s, scale) // 2, y, scale, c)

    def para(self, s, x, y, max_w, scale, c, step=None):
        """Wrapped paragraph; returns y after the last line."""
        if step is None:
            step = 7 * scale + 2
        for ln in wrap_text(s, max_w, scale):
            self.text(ln, x, y, scale, c)
            y += step
        return y


# ---- PNG encoding --------------------------------------------------------
def _chunk(kind, data):
    out = struct.pack(">I", len(data)) + kind + data
    out += struct.pack(">I", zlib.crc32(kind + data) & 0xFFFFFFFF)
    return out


def encode_png(cv):
    raw = bytearray()
    stride = cv.w * 3
    for y in range(cv.h):
        raw.append(0)
        raw += cv.buf[y * stride:(y + 1) * stride]
    comp = zlib.compress(bytes(raw), 6)
    ihdr = struct.pack(">IIBBBBB", cv.w, cv.h, 8, 2, 0, 0, 0)
    return (b"\x89PNG\r\n\x1a\n" + _chunk(b"IHDR", ihdr)
            + _chunk(b"IDAT", comp) + _chunk(b"IEND", b""))


# ---- world map: land as lat/lon bands (64 cols x 32 rows) ---------------
# Each row: latitude band centre, list of (lon0, lon1) land intervals.
LAND_ROWS = [
    (82, [(-120, -70), (-55, -25)]),
    (77, [(-125, -65), (-55, -20)]),
    (73, [(-170, -60), (-55, -20), (30, 180)]),
    (68, [(-170, -55), (5, 180)]),
    (64, [(-170, -55), (5, 180)]),
    (59, [(-165, -55), (-10, 180)]),
    (55, [(-130, -60), (-10, 140)]),
    (50, [(-125, -65), (-5, 135), (138, 142)]),
    (46, [(-125, -65), (-2, 140)]),
    (41, [(-125, -70), (0, 142)]),
    (37, [(-125, -70), (-10, 35), (35, 145)]),
    (32, [(-120, -85), (-10, 120)]),
    (28, [(-115, -80), (-15, 120)]),
    (23, [(-110, -85), (-17, 125)]),
    (19, [(-105, -85), (-17, 110)]),
    (14, [(-100, -83), (-17, 50), (72, 108)]),
    (10, [(-85, -60), (-17, 45), (95, 105)]),
    (5, [(-80, -35), (-10, 45), (95, 105), (110, 140)]),
    (1, [(-80, -35), (10, 45), (95, 140)]),
    (-4, [(-80, -35), (12, 42), (100, 140)]),
    (-8, [(-75, -35), (15, 40), (105, 140), (130, 142)]),
    (-13, [(-70, -35), (15, 40), (125, 150)]),
    (-17, [(-70, -38), (15, 35), (43, 50), (120, 150)]),
    (-22, [(-70, -40), (15, 35), (43, 50), (113, 153)]),
    (-26, [(-70, -45), (18, 33), (113, 153)]),
    (-31, [(-70, -50), (18, 30), (115, 153), (167, 178)]),
    (-35, [(-70, -55), (18, 28), (115, 150), (167, 178)]),
    (-40, [(-72, -60), (166, 178)]),
    (-44, [(-73, -62)]),
    (-49, [(-73, -65)]),
    (-53, [(-70, -66)]),
    (-58, [(-68, -66)]),
]

# ---- story data (verified 29 Nov 2026; see RESEARCH.md) ------------------
REGIONS = [
    ("ASIA-PACIFIC", 18, (46, 90, 136)),
    ("EUROPE", 11, (176, 30, 36)),
    ("MIDDLE EAST", 4, (46, 110, 62)),
    ("AFRICA", 3, (176, 141, 87)),
    ("N AM", 2, (90, 110, 140)),
    ("S AM", 2, (120, 90, 140)),
    ("GLOBAL", 5, (90, 90, 90)),
]

STATS = [
    ("45", "stories on this page"),
    ("7", "regions covered"),
    ("38.6m", "voters in Spain today"),
    ("62%", "yes in Taiwan vote"),
    ("5.0", "quake off Los Angeles"),
    ("2-2", "chess, after 4 draws"),
]

WEATHER = [
    ("MADRID", "7/12", "FINE"),
    ("LONDON", "7/10", "FINE"),
    ("LA", "14/23", "CLDY"),
    ("MELBOURNE", "14/20", "SHWR"),
    ("MANILA", "23/31", "STRM"),
    ("BANGKOK", "24/35", "CLDY"),
    ("JERUSALEM", "15/17", "CLDY"),
    ("BERLIN", "-5/0", "CLDY"),
]

LEADS = [
    {"num": 1, "place": "MADRID, SPAIN", "tag": "SPAIN VOTES",
     "headline": "Spain votes in snap election today",
     "detail": "38.6m choose 350 MPs; PP leads the polls and Vox may enter government for the first time since Franco.",
     "scene": "spain", "lat": 40.4, "lon": -3.7},
    {"num": 2, "place": "TAIPEI, TAIWAN", "tag": "TAIWAN DECIDES",
     "headline": "Taiwan: KMT 11, DPP 10; nuclear vote passes",
     "detail": "Final count after midnight: referendum 7.43m yes to 4.56m no; Yunlin decided by 173 votes.",
     "scene": "taiwan", "lat": 25.0, "lon": 121.6},
    {"num": 3, "place": "LOS ANGELES, USA", "tag": "QUAKE",
     "headline": "LA shaken by 5.0 quake",
     "detail": "Strongest shaking in 12 years off Manhattan Beach; LAX windows break, no major damage.",
     "scene": "quake", "lat": 34.0, "lon": -118.2},
]

MINIS = [
    {"num": 4, "place": "MELBOURNE, AUSTRALIA", "tag": "VICTORIA",
     "title": "Wilson wins Victoria landslide",
     "detail": "Coalition ends 12 years of Labor rule",
     "scene": "victoria", "lat": -37.8, "lon": 145.0},
    {"num": 5, "place": "RIYADH, SAUDI ARABIA", "tag": "RIYADH",
     "title": "Saudi stops Houthi missile",
     "detail": "Cruise missile aimed at Riyadh is intercepted",
     "scene": "riyadh", "lat": 24.7, "lon": 46.7},
    {"num": 6, "place": "ASADABAD, AFGHANISTAN", "tag": "KUNAR",
     "title": "School blast kills 10 pupils",
     "detail": "110 hurt in Kunar, most of them children",
     "scene": "kunar", "lat": 34.9, "lon": 71.1},
    {"num": 7, "place": "BOLOGNA, ITALY", "tag": "DAVIS CUP",
     "title": "Spain into Davis Cup final",
     "detail": "Alcaraz and Jodar beat Britain 2-0",
     "scene": "davis", "lat": 44.5, "lon": 11.3},
    {"num": 8, "place": "GENEVA, SWITZERLAND", "tag": "CHESS 2-2",
     "title": "Chess drawn again, 2-2",
     "detail": "Gukesh's 9.Qb1 surprise held by Sindarov",
     "scene": "chess", "lat": 46.2, "lon": 6.1},
    {"num": 9, "place": "LUSAIL, QATAR", "tag": "QATAR GP",
     "title": "Russell on pole in Qatar",
     "detail": "Mercedes lock out the front row at Lusail",
     "scene": "f1", "lat": 25.4, "lon": 51.5},
    {"num": 10, "place": "JERUSALEM, ISRAEL", "tag": "UNITY TALKS",
     "title": "Netanyahu offers rotation",
     "detail": "Eisenkot to serve first as PM",
     "scene": "israel", "lat": 31.8, "lon": 35.2},
    {"num": 11, "place": "NEW DELHI, INDIA", "tag": "DELIMITATION",
     "title": "DMK backs delimitation",
     "detail": "Tamil Nadu seats rise from 39 to 59",
     "scene": "india", "lat": 28.6, "lon": 77.2},
    {"num": 12, "place": "MANILA, PHILIPPINES", "tag": "DRUG HAUL",
     "title": "P661m drugs seized at NAIA",
     "detail": "Manila airport haul in Sunday papers",
     "scene": "manila", "lat": 14.6, "lon": 121.0},
    {"num": 13, "place": "LONDON, UK", "tag": "AI CODES",
     "title": "AI 'bombshell' may break codes",
     "detail": "Guardian reports maths rumours",
     "scene": "ai", "lat": 51.5, "lon": -0.1},
]

BRIEFS = [
    (14, "Brazilians lured to fight for Russia (NYT)"),
    (15, "Far-right vigilantes inflame France unrest (NYT)"),
    (16, "Ukraine deep strikes grow across Russia (NYT)"),
    (17, "Pant's 89th six: WTC record past Stokes (The Hindu)"),
    (18, "Man Utd 0-4 Brentford; Pochettino debut sour (Reuters)"),
    (19, "Leeds 3-0 Coventry; Longstaff scores twice (BBC)"),
    (20, "Ipswich fight back for 2-2 v Villa (BBC)"),
    (21, "Forest beat Chelsea 3-2 at home (BBC)"),
    (22, "Kerala sets hygiene code for public toilets (Metro Malayalam)"),
    (23, "Victoria bars family on most student visas (Metro Malayalam)"),
    (24, "Wordle No. 1989: Sunday's puzzle is live (CNET)"),
    (25, "Durov warns old iPhones face web attacks (Disclosure News)"),
    (26, "Noah's Ark wood dated to 4,300 years ago (Disclosure News)"),
    (27, "Sarajevo probes Zupanic for incitement (Disclosure News)"),
    (28, "Ukraine commander torture scandal probed (Disclosure News)"),
    (29, "Red giant seen devouring companion star (Disclosure News)"),
    (30, "Kosdaq jumps 6.7%; gold near $3,630 (investingLive)"),
    (31, "China industrial profits up 20.1% in Oct (investingLive)"),
    (32, "NZ consumer confidence breaks 100 (investingLive)"),
    (33, "Philippines unions demand P1,200 wage (United News)"),
    (34, "UP church named cultural property (United News)"),
    (35, "BSP sees inflation at 7.2-8.2% (United News)"),
    (36, "Meralco refunds due; P500m for ube (United News)"),
    (37, "Ruto's Western tour reaches Kakamega (Kenya Digest)"),
    (38, "14 migrants found dead off Canary Isles (United News)"),
    (39, "Peru seizes 677 live tarantulas (United News)"),
    (40, "OPEC+ meets today; targets set to hold (Reuters)"),
    (41, "Hong Kong moves to align laws (United News)"),
    (42, "Kenya rhino habitat under pressure (United News)"),
    (43, "Coastal flooding hits New Jersey (United News)"),
    (44, "China construction and mining grow (United News)"),
    (45, "Tetra Pak fined for monopoly abuse (United News)"),
]

DATECHECK = ("Left out as other days' news: Macy's 100th parade (Sat 28 Nov); "
             "Hormuz tanker-mine claims (26-28 Nov, unverified); NZ hung parliament "
             "(final results 27 Nov); COP31 ending with no deal (22 Nov).")
SOURCES = ("Sources: Reuters, BBC, NYT, The Hindu, NDTV, Chess.com, F1, AAP, ABC, "
           "The Guardian, AP, United News, investingLive, HKO weather bulletin 29 Nov "
           "06:00 HKT. Every story was reported or happened on Sunday 29 November 2026 "
           "in at least one time zone.")
FOOTER2 = "THE WORLD IN ONE DAY \u00b7 SUNDAY 29 NOVEMBER 2026 \u00b7 ONE PAGE \u00b7 Pictures and map: original drawings."


# ---- illustrated scenes (flat shapes, clipped to their panel) ------------
def scene(cv, key, x, y, w, h):
    cv.clip(x, y, x + w, y + h)
    if key == "spain":
        cv.fill(x, y, w, int(h * 0.62), SKY)
        cv.fill(x, y + int(h * 0.62), w, h - int(h * 0.62), SAND)
        cv.circle(x + w - 34, y + 22, 12, TAN)
        cv.fill(x + 18, y + 14, 6, 62, (120, 90, 40))
        cv.fill(x + 24, y + 14, 34, 12, RED)
        cv.fill(x + 24, y + 26, 34, 12, (255, 196, 0))
        cv.fill(x + 24, y + 38, 34, 12, RED)
        cv.fill(x + w // 2 - 42, y + 44, 84, 52, RED)
        cv.fill(x + w // 2 - 42, y + 44, 84, 8, DARKRED)
        cv.fill(x + w // 2 - 30, y + 30, 60, 16, WHITE)
        cv.line(x + w // 2 - 30, y + 30, x + w // 2 + 30, y + 46, INK, 2)
        cv.fill(x + w // 2 - 8, y + 52, 16, 10, WHITE)
    elif key == "taiwan":
        cv.fill(x, y, w, h, SKY)
        cv.fill(x, y + int(h * 0.66), w, h - int(h * 0.66), (46, 110, 62))
        cv.ellipse(x + w // 2, y + int(h * 0.55), 92, 26, GREEN)
        cv.fill(x + 30, y + 66, 44, 30, WHITE)
        cv.fill(x + 30, y + 66, 44, 6, RED)
        cv.line(x + 96, y + 30, x + 118, y + 52, RED, 5)
        cv.line(x + 118, y + 52, x + 148, y + 14, RED, 5)
        cv.circle(x + w - 48, y + 26, 15, NAVY)
        cv.circle(x + w - 48, y + 26, 15, WHITE, fill=False)
        cv.circle(x + w - 48, y + 26, 5, WHITE)
        cv.fill(x + w - 110, y + 70, 30, 22, (255, 196, 0))
        cv.text("YES", x + w - 108, y + 76, 1, INK)
    elif key == "quake":
        cv.fill(x, y, w, int(h * 0.55), (232, 140, 60))
        cv.fill(x, y + int(h * 0.55), w, h - int(h * 0.55), (90, 70, 50))
        cv.fill(x + 20, y + 30, 34, 62, (30, 30, 40))
        cv.fill(x + 66, y + 14, 30, 78, (30, 30, 40))
        cv.fill(x + 108, y + 40, 40, 52, (30, 30, 40))
        cv.fill(x + 160, y + 22, 28, 70, (30, 30, 40))
        cv.fill(x + 200, y + 46, 44, 46, (30, 30, 40))
        cv.fill(x + 256, y + 34, 34, 58, (30, 30, 40))
        for wx, wy in ((28, 44), (74, 30), (116, 54), (168, 36), (208, 60), (264, 48)):
            cv.fill(x + wx, y + wy, 8, 6, (255, 220, 90))
        cv.line(x, y + int(h * 0.62), x + 70, y + int(h * 0.72), BLACK, 3)
        cv.line(x + 70, y + int(h * 0.72), x + 150, y + int(h * 0.60), BLACK, 3)
        cv.line(x + 150, y + int(h * 0.60), x + 230, y + int(h * 0.74), BLACK, 3)
        cv.line(x + 230, y + int(h * 0.74), x + w, y + int(h * 0.63), BLACK, 3)
        cv.fill(x, y + h - 12, w, 12, (46, 90, 136))
        cv.hline(x + 12, y + h - 8, 60, WHITE, 2)
        cv.hline(x + w - 84, y + h - 5, 60, WHITE, 2)
    elif key == "victoria":
        cv.fill(x, y, w, h, SKY)
        cv.circle(x + w - 26, y + 12, 8, TAN)
        cv.fill(x, y + 24, w, 16, GREEN)
        cv.fill(x + 60, y + 14, 72, 26, WHITE)
        cv.tri(((x + 78, y + 4), (x + 114, y + 4), (x + 96, y + 14)), NAVY)
    elif key == "riyadh":
        cv.fill(x, y, w, h, NIGHT)
        cv.line(x + 30, y + 30, x + 90, y + 8, WHITE, 3)
        cv.tri(((x + 90, y + 3), (x + 90, y + 13), (x + 104, y + 8)), WHITE)
        cv.circle(x + 150, y + 16, 9, RED)
        for dx, dy in ((-14, 0), (14, 0), (0, -12), (0, 12), (-10, -9), (10, 9), (-10, 9), (10, -9)):
            cv.line(x + 150, y + 16, x + 150 + dx, y + 16 + dy, (255, 220, 90), 2)
        cv.fill(x, y + 30, w, 10, (60, 60, 70))
    elif key == "kunar":
        cv.fill(x, y, w, h, SKY)
        cv.fill(x, y + 28, w, 12, SAND)
        cv.fill(x + 20, y + 16, 50, 24, WHITE)
        cv.tri(((x + 16, y + 16), (x + 74, y + 16), (x + 45, y + 6)), RED)
        cv.circle(x + 130, y + 14, 9, GREY)
        cv.circle(x + 146, y + 10, 11, GREY)
        cv.circle(x + 162, y + 15, 8, GREY)
        cv.circle(x + 138, y + 22, 7, (150, 150, 150))
    elif key == "davis":
        cv.fill(x, y, w, h, GREEN)
        cv.fill(x, y + 14, w, 12, WHITE)
        cv.line(x + w // 2, y, x + w // 2, y + h, WHITE, 2)
        cv.circle(x + 40, y + 28, 8, (220, 230, 60))
        cv.circle(x + w - 44, y + 12, 6, (220, 230, 60))
    elif key == "chess":
        cv.fill(x, y, w, h, SAND)
        for r in range(4):
            for c in range(8):
                if (r + c) % 2 == 0:
                    cv.fill(x + 30 + c * 16, y + 2 + r * 9, 16, 9, (60, 40, 20))
        cv.fill(x + 158, y + 4, 22, 26, WHITE)
        cv.circle(x + 169, y + 12, 8, WHITE)
    elif key == "f1":
        cv.fill(x, y, w, h, SKY)
        cv.fill(x, y + 26, w, 14, (50, 50, 55))
        for i in range(8):
            cv.fill(x + i * 24, y + 26, 12, 5, WHITE if i % 2 == 0 else BLACK)
        cv.fill(x + 60, y + 12, 70, 12, RED)
        cv.tri(((x + 130, y + 12), (x + 148, y + 12), (x + 130, y + 24)), RED)
        cv.circle(x + 76, y + 26, 6, BLACK)
        cv.circle(x + 116, y + 26, 6, BLACK)
    elif key == "israel":
        cv.fill(x, y, w, h, SKY)
        cv.fill(x + 30, y + 22, 46, 18, WHITE)
        cv.fill(x + 30, y + 22, 46, 4, BLUE)
        cv.fill(x + 30, y + 36, 46, 4, BLUE)
        cv.fill(x + 116, y + 22, 46, 18, WHITE)
        cv.fill(x + 116, y + 22, 46, 4, RED)
        cv.fill(x + 116, y + 36, 46, 4, RED)
        cv.line(x + 76, y + 22, x + 116, y + 22, INK, 2)
        cv.fill(x, y + 34, w, 6, SAND)
    elif key == "india":
        cv.fill(x, y, w, h, SKY)
        cv.fill(x + 70, y + 18, 52, 22, WHITE)
        cv.circle(x + 96, y + 18, 13, WHITE)
        cv.fill(x + 20, y + 30, 14, 10, (255, 150, 60))
        cv.fill(x + 42, y + 30, 14, 10, (255, 150, 60))
        cv.fill(x + 136, y + 30, 14, 10, (255, 150, 60))
        cv.fill(x + 158, y + 30, 14, 10, (255, 150, 60))
    elif key == "manila":
        cv.fill(x, y, w, h, SKY)
        cv.fill(x + 20, y + 8, 90, 10, WHITE)
        cv.tri(((x + 110, y + 8), (x + 132, y + 13), (x + 110, y + 18)), WHITE)
        cv.fill(x + 120, y + 26, 52, 14, (120, 90, 40))
        cv.fill(x + 120, y + 26, 52, 3, TAN)
    elif key == "ai":
        cv.fill(x, y, w, h, NIGHT)
        cv.line(x + 20, y + 30, x + 80, y + 30, GREEN, 2)
        cv.line(x + 80, y + 30, x + 80, y + 10, GREEN, 2)
        cv.line(x + 110, y + 10, x + 170, y + 10, GREEN, 2)
        cv.line(x + 110, y + 10, x + 110, y + 30, GREEN, 2)
        cv.circle(x + 80, y + 30, 3, (255, 220, 90))
        cv.circle(x + 110, y + 10, 3, (255, 220, 90))
        cv.fill(x + 140, y + 18, 30, 20, TAN)
        cv.circle(x + 155, y + 18, 8, TAN)
        cv.circle(x + 155, y + 18, 5, NIGHT)
        cv.circle(x + 155, y + 26, 3, BLACK)
    cv.unclip()


def tag_box(cv, x, y, label, bg=RED):
    w = text_w(label, 1) + 10
    cv.fill(x, y, w, 13, bg)
    cv.text(label, x + 5, y + 3, 1, WHITE)
    return w


def num_badge(cv, x, y, num):
    s = str(num)
    cv.fill(x, y, 16, 13, NAVY)
    cv.text(s, x + (16 - text_w(s, 1)) // 2, y + 3, 1, WHITE)


# ---- map -----------------------------------------------------------------
# Pin offsets: true lat/lon positions of the Europe and Middle East clusters
# sit within a few pixels of each other, so nudge those pins apart (standard
# cartographic practice) instead of letting the numbered discs overlap.
PIN_OFF = {5: (-12, 8), 7: (13, 4), 8: (-14, -4), 9: (12, -4), 13: (0, -12)}


def draw_map(cv, x0, y0, w, h, pins):
    cw, ch = w / 64.0, h / 32.0
    for r, (_lat, intervals) in enumerate(LAND_ROWS):
        yy = y0 + r * ch
        for lo0, lo1 in intervals:
            c0 = int((lo0 + 180) / 360.0 * 64)
            c1 = int((lo1 + 180) / 360.0 * 64)
            for c in range(max(0, c0), min(64, c1)):
                cv.fill(int(x0 + c * cw) + 1, int(yy) + 1,
                        max(1, int(cw) - 2), max(1, int(ch) - 2), GOLD)
    for num, lat, lon in pins:
        dx, dy = PIN_OFF.get(num, (0, 0))
        px = x0 + (lon + 180) / 360.0 * w + dx
        py = y0 + (84 - lat) / 144.0 * h + dy
        cv.circle(int(px), int(py), 7, RED)
        cv.circle(int(px), int(py), 7, WHITE, fill=False)
        s = str(num)
        cv.text(s, int(px) - text_w(s, 1) // 2, int(py) - 3, 1, WHITE)


# ---- page ----------------------------------------------------------------
def build():
    cv = Canvas()
    # top navy bar
    cv.fill(0, 0, W, 24, NAVY)
    cv.text("THE WORLD IN ONE DAY", 16, 8, 1, WHITE)
    right = "45 STORIES \u00b7 7 REGIONS \u00b7 EVERY ONE DATED SUNDAY 29 NOVEMBER 2026"
    cv.text(right, W - 16 - text_w(right, 1), 8, 1, WHITE)
    # giant date
    date = "SUNDAY 29 NOVEMBER 2026"
    cv.text(date, (W - text_w(date, 6)) // 2, 30, 6, INK)
    cv.fill(16, 78, W - 32, 2, RED)
    # red lead line
    lead = "Spain votes today \u00b7 Taiwan counts finish: KMT 11, DPP 10 \u00b7 LA shaken by 5.0 quake"
    cv.text(lead, (W - text_w(lead, 2)) // 2, 84, 2, RED)
    # stat row
    for i, (big, lab) in enumerate(STATS):
        cx = 16 + i * 165
        cv.text_center(big, cx + 82, 102, 4, RED)
        for j, ln in enumerate(wrap_text(lab, 160, 1)):
            cv.text(ln, cx + (165 - text_w(ln, 1)) // 2, 134 + j * 9, 1, GREY)
    cv.hline(16, 152, W - 32, LIGHTGREY, 1)
    # region bar (segments sum exactly to bar width; last absorbs rounding)
    total = sum(c for _, c, _ in REGIONS)
    bx, bw, by = 16, W - 32, 156
    cum, prev = 0, bx
    for i, (name, count, col) in enumerate(REGIONS):
        cum += count
        end = bx + round(cum * bw / total) if i < len(REGIONS) - 1 else bx + bw
        cv.fill(prev, by, end - prev, 22, col)
        lab = "%s %d" % (name, count)
        if text_w(lab, 1) <= end - prev - 4:
            cv.text(lab, prev + (end - prev - text_w(lab, 1)) // 2, by + 8, 1, WHITE)
        prev = end
    # weather strip
    cv.text("WEATHER", 16, 184, 1, RED)
    wx = 92
    for city, temps, cond in WEATHER:
        s = "%s %s %s" % (city, temps, cond)
        cv.text(s, wx, 184, 1, INK)
        wx += text_w(s, 1) + 14
    cv.hline(16, 200, W - 32, LIGHTGREY, 1)
    # lead panels
    for i, ld in enumerate(LEADS):
        px = 16 + i * 336
        pw = 320
        cv.border(px, 210, pw, 206, INK, 1)
        scene(cv, ld["scene"], px + 1, 211, pw - 2, 112)
        tag_box(cv, px + 5, 215, ld["tag"])
        num_badge(cv, px + pw - 21, 215, ld["num"])
        cv.text(ld["num"] and ("%d  %s" % (ld["num"], ld["place"])), px + 8, 328, 1, RED)
        y = 342
        for ln in wrap_text(ld["headline"], pw - 16, 2):
            cv.text(ln, px + 8, y, 2, INK)
            y += 16
        y = 378
        for ln in wrap_text(ld["detail"], pw - 16, 1):
            cv.text(ln, px + 8, y, 1, INK)
            y += 10
    # mini cards, 2 rows x 5
    for i, mn in enumerate(MINIS):
        row, col = divmod(i, 5)
        cx = 16 + col * 200
        cy = 420 + row * 101
        cw = 192
        cv.border(cx, cy, cw, 101, INK, 1)
        scene(cv, mn["scene"], cx + 1, cy + 1, cw - 2, 40)
        tag_box(cv, cx + 5, cy + 5, mn["tag"])
        num_badge(cv, cx + cw - 21, cy + 5, mn["num"])
        cv.text(mn["place"], cx + 6, cy + 45, 1, RED)
        y = cy + 57
        for ln in wrap_text(mn["title"], cw - 12, 1):
            cv.text(ln, cx + 6, y, 1, INK)
            y += 10
        for ln in wrap_text(mn["detail"], cw - 12, 1):
            cv.text(ln, cx + 6, y, 1, GREY)
            y += 9
    # map + briefs
    cv.text("WHERE IT HAPPENED", 16, 628, 1, RED)
    cv.text("pins match story numbers", 150, 628, 1, GREY)
    cv.text("ALSO ON SUNDAY 29 NOVEMBER \u2014 32 MORE STORIES", 412, 628, 1, RED)
    pins = [(ld["num"], ld["lat"], ld["lon"]) for ld in LEADS]
    pins += [(mn["num"], mn["lat"], mn["lon"]) for mn in MINIS]
    draw_map(cv, 16, 644, 384, 284, pins)
    cv.border(16, 644, 384, 284, LIGHTGREY, 1)
    colw = 288
    for ci in range(2):
        bx = 412 + ci * 300
        y = 644
        for num, txt in BRIEFS[ci * 16:(ci + 1) * 16]:
            full = "%d %s" % (num, txt)
            lines = wrap_text(full, colw, 1)
            for ln in lines:
                cv.text(ln, bx, y, 1, INK)
                y += 8
            y += 2
            if y > 928:
                raise SystemExit("briefs overflow in column %d" % ci)
    # date check box
    cv.border(16, 934, W - 32, 38, RED, 2)
    cv.text("DATE CHECK", 24, 939, 1, RED)
    y = 949
    for ln in wrap_text(DATECHECK, W - 48, 1):
        cv.text(ln, 24, y, 1, INK)
        y += 9
    # footer
    y = 978
    for ln in wrap_text(SOURCES, W - 32, 1):
        cv.text(ln, 16, y, 1, GREY)
        y += 9
    cv.text(FOOTER2, 16, y, 1, GREY)
    return cv


def main():
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(outdir, exist_ok=True)
    data = encode_png(build())
    path = os.path.join(outdir, "entry.png")
    with open(path, "wb") as f:
        f.write(data)
    assert len(data) <= 1048576, "entry.png too big: %d" % len(data)
    print("wrote %s (%d bytes)" % (path, len(data)))


if __name__ == "__main__":
    main()
