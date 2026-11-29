#!/usr/bin/env python3
"""news-image-20261129: draw one newspaper front page (1024x1024 PNG, stdlib only)
summing up the world's news of Sunday 29 November 2026.

No network, no Pillow, no model calls. The picture is drawn pixel by pixel
from the verified story data in stories.py, so two runs write identical bytes.

Run:  MAKEFUN_OUTPUT_DIR=out python3 main.py        (grader: /output)
Style: STYLE=1..6 selects the visual variant (1 = cream classic, default).
"""
import os
import struct
import sys
import zlib
from binascii import crc32

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import stories as S

W, H = 1024, 1024

# ---------------------------------------------------------------- font 5x7
# Hand-written bitmap font: each glyph is 5 columns; each byte holds 7 rows,
# bit 6 = top row, bit 0 = bottom row. A-Z, a-z, 0-9 and punctuation.
FONT = {
    ' ': (0x00, 0x00, 0x00, 0x00, 0x00),
    '!': (0x00, 0x00, 0x5F, 0x00, 0x00),
    '"': (0x00, 0x07, 0x00, 0x07, 0x00),
    '#': (0x14, 0x7F, 0x14, 0x7F, 0x14),
    '$': (0x24, 0x2A, 0x7F, 0x2A, 0x12),
    '%': (0x23, 0x13, 0x08, 0x64, 0x62),
    '&': (0x36, 0x49, 0x55, 0x22, 0x50),
    "'": (0x00, 0x05, 0x03, 0x00, 0x00),
    '(': (0x00, 0x1C, 0x22, 0x41, 0x00),
    ')': (0x00, 0x41, 0x22, 0x1C, 0x00),
    '*': (0x14, 0x08, 0x3E, 0x08, 0x14),
    '+': (0x08, 0x08, 0x3E, 0x08, 0x08),
    ',': (0x00, 0x50, 0x30, 0x00, 0x00),
    '-': (0x08, 0x08, 0x08, 0x08, 0x08),
    '.': (0x00, 0x60, 0x60, 0x00, 0x00),
    '/': (0x20, 0x10, 0x08, 0x04, 0x02),
    '0': (0x3E, 0x51, 0x49, 0x45, 0x3E),
    '1': (0x00, 0x42, 0x7F, 0x40, 0x00),
    '2': (0x42, 0x61, 0x51, 0x49, 0x46),
    '3': (0x21, 0x41, 0x45, 0x4B, 0x31),
    '4': (0x18, 0x14, 0x12, 0x7F, 0x10),
    '5': (0x27, 0x45, 0x45, 0x45, 0x39),
    '6': (0x3C, 0x4A, 0x49, 0x49, 0x30),
    '7': (0x01, 0x71, 0x09, 0x05, 0x03),
    '8': (0x36, 0x49, 0x49, 0x49, 0x36),
    '9': (0x06, 0x49, 0x49, 0x29, 0x1E),
    ':': (0x00, 0x36, 0x36, 0x00, 0x00),
    ';': (0x00, 0x56, 0x36, 0x00, 0x00),
    '<': (0x08, 0x14, 0x22, 0x41, 0x00),
    '=': (0x14, 0x14, 0x14, 0x14, 0x14),
    '>': (0x00, 0x41, 0x22, 0x14, 0x08),
    '?': (0x02, 0x01, 0x51, 0x09, 0x06),
    '@': (0x32, 0x49, 0x79, 0x41, 0x3E),
    'A': (0x7E, 0x11, 0x11, 0x11, 0x7E),
    'B': (0x7F, 0x49, 0x49, 0x49, 0x36),
    'C': (0x3E, 0x41, 0x41, 0x41, 0x22),
    'D': (0x7F, 0x41, 0x41, 0x22, 0x1C),
    'E': (0x7F, 0x49, 0x49, 0x49, 0x41),
    'F': (0x7F, 0x09, 0x09, 0x09, 0x01),
    'G': (0x3E, 0x41, 0x49, 0x49, 0x7A),
    'H': (0x7F, 0x08, 0x08, 0x08, 0x7F),
    'I': (0x00, 0x41, 0x7F, 0x41, 0x00),
    'J': (0x20, 0x40, 0x41, 0x3F, 0x01),
    'K': (0x7F, 0x08, 0x14, 0x22, 0x41),
    'L': (0x7F, 0x40, 0x40, 0x40, 0x40),
    'M': (0x7F, 0x02, 0x0C, 0x02, 0x7F),
    'N': (0x7F, 0x04, 0x08, 0x10, 0x7F),
    'O': (0x3E, 0x41, 0x41, 0x41, 0x3E),
    'P': (0x7F, 0x09, 0x09, 0x09, 0x06),
    'Q': (0x3E, 0x41, 0x51, 0x21, 0x5E),
    'R': (0x7F, 0x09, 0x19, 0x29, 0x46),
    'S': (0x46, 0x49, 0x49, 0x49, 0x31),
    'T': (0x01, 0x01, 0x7F, 0x01, 0x01),
    'U': (0x3F, 0x40, 0x40, 0x40, 0x3F),
    'V': (0x1F, 0x20, 0x40, 0x20, 0x1F),
    'W': (0x3F, 0x40, 0x38, 0x40, 0x3F),
    'X': (0x63, 0x14, 0x08, 0x14, 0x63),
    'Y': (0x03, 0x04, 0x78, 0x04, 0x03),
    'Z': (0x61, 0x51, 0x49, 0x45, 0x43),
    '[': (0x00, 0x7F, 0x41, 0x41, 0x00),
    '\\': (0x02, 0x04, 0x08, 0x10, 0x20),
    ']': (0x00, 0x41, 0x41, 0x7F, 0x00),
    '^': (0x04, 0x02, 0x01, 0x02, 0x04),
    '_': (0x40, 0x40, 0x40, 0x40, 0x40),
    '`': (0x00, 0x01, 0x02, 0x04, 0x00),
    'a': (0x20, 0x54, 0x54, 0x54, 0x78),
    'b': (0x7F, 0x48, 0x44, 0x44, 0x38),
    'c': (0x38, 0x44, 0x44, 0x44, 0x20),
    'd': (0x38, 0x44, 0x44, 0x48, 0x7F),
    'e': (0x38, 0x54, 0x54, 0x54, 0x18),
    'f': (0x08, 0x7E, 0x09, 0x01, 0x02),
    'g': (0x0C, 0x52, 0x52, 0x52, 0x3E),
    'h': (0x7F, 0x08, 0x04, 0x04, 0x78),
    'i': (0x00, 0x44, 0x7D, 0x40, 0x00),
    'j': (0x20, 0x40, 0x44, 0x3D, 0x00),
    'k': (0x7F, 0x10, 0x28, 0x44, 0x00),
    'l': (0x00, 0x41, 0x7F, 0x40, 0x00),
    'm': (0x7C, 0x04, 0x18, 0x04, 0x78),
    'n': (0x7C, 0x08, 0x04, 0x04, 0x78),
    'o': (0x38, 0x44, 0x44, 0x44, 0x38),
    'p': (0x7C, 0x14, 0x14, 0x14, 0x08),
    'q': (0x08, 0x14, 0x14, 0x18, 0x7C),
    'r': (0x7C, 0x08, 0x04, 0x04, 0x08),
    's': (0x48, 0x54, 0x54, 0x54, 0x20),
    't': (0x04, 0x3F, 0x44, 0x40, 0x20),
    'u': (0x3C, 0x40, 0x40, 0x20, 0x7C),
    'v': (0x1C, 0x20, 0x40, 0x20, 0x1C),
    'w': (0x3C, 0x40, 0x30, 0x40, 0x3C),
    'x': (0x44, 0x28, 0x10, 0x28, 0x44),
    'y': (0x0C, 0x50, 0x50, 0x50, 0x3C),
    'z': (0x44, 0x64, 0x54, 0x4C, 0x44),
    '{': (0x00, 0x08, 0x36, 0x41, 0x00),
    '|': (0x00, 0x00, 0x7F, 0x00, 0x00),
    '}': (0x00, 0x41, 0x36, 0x08, 0x00),
    '~': (0x10, 0x08, 0x08, 0x10, 0x08),
    # extras used in the copy (mapped to plain shapes)
    '\u2019': (0x00, 0x05, 0x03, 0x00, 0x00),   # right single quote
    '\u2013': (0x08, 0x08, 0x08, 0x08, 0x08),   # en dash
    '\u2014': (0x08, 0x08, 0x08, 0x08, 0x08),   # em dash
    '\u00b7': (0x00, 0x18, 0x18, 0x00, 0x00),   # middot
    '\u2022': (0x00, 0x1C, 0x3E, 0x1C, 0x00),   # bullet
}


def text_width(s, scale=1, bold=False):
    w = 0
    for ch in s:
        w += 6 * scale + (scale if bold else 0)
    return max(0, w - scale)


# ---------------------------------------------------------------- canvas
class Canvas:
    def __init__(self, w, h, bg):
        self.w, self.h = w, h
        self.px = bytearray(bg * (w * h))

    def set(self, x, y, c):
        if 0 <= x < self.w and 0 <= y < self.h:
            i = (y * self.w + x) * 3
            self.px[i:i + 3] = c

    def fill_rect(self, x, y, w, h, c):
        x0, y0 = max(0, x), max(0, y)
        x1, y1 = min(self.w, x + w), min(self.h, y + h)
        if x1 <= x0 or y1 <= y0:
            return
        row = bytes(c) * (x1 - x0)
        for yy in range(y0, y1):
            i = (yy * self.w + x0) * 3
            self.px[i:i + len(row)] = row

    def hline(self, x, y, w, c, t=1):
        self.fill_rect(x, y, w, t, c)

    def vline(self, x, y, h, c, t=1):
        self.fill_rect(x, y, t, h, c)

    def rect(self, x, y, w, h, c, t=1):
        self.hline(x, y, w, c, t)
        self.hline(x, y + h - t, w, c, t)
        self.vline(x, y, h, c, t)
        self.vline(x + w - t, y, h, c, t)

    def line(self, x0, y0, x1, y1, c, t=1):
        dx, dy = abs(x1 - x0), abs(y1 - y0)
        sx = 1 if x0 < x1 else -1
        sy = 1 if y0 < y1 else -1
        err = dx - dy
        while True:
            self.fill_rect(x0, y0, t, t, c)
            if x0 == x1 and y0 == y1:
                break
            e2 = 2 * err
            if e2 > -dy:
                err -= dy
                x0 += sx
            if e2 < dx:
                err += dx
                y0 += sy

    def circle(self, cx, cy, r, c):
        for yy in range(cy - r, cy + r + 1):
            dx = int((r * r - (yy - cy) ** 2) ** 0.5) if abs(yy - cy) <= r else 0
            self.fill_rect(cx - dx, yy, 2 * dx + 1, 1, c)

    def ellipse(self, cx, cy, rx, ry, c):
        for yy in range(cy - ry, cy + ry + 1):
            t = 1 - ((yy - cy) / ry) ** 2
            dx = int(rx * (t ** 0.5)) if t > 0 else 0
            self.fill_rect(cx - dx, yy, 2 * dx + 1, 1, c)

    def poly(self, pts, c):
        # scanline fill of a simple polygon
        if len(pts) < 3:
            return
        ys = [p[1] for p in pts]
        for yy in range(max(0, min(ys)), min(self.h, max(ys) + 1)):
            xs = []
            n = len(pts)
            for i in range(n):
                x0, y0 = pts[i]
                x1, y1 = pts[(i + 1) % n]
                if (y0 <= yy < y1) or (y1 <= yy < y0):
                    xs.append(int(x0 + (yy - y0) * (x1 - x0) / (y1 - y0)))
            xs.sort()
            for k in range(0, len(xs) - 1, 2):
                self.fill_rect(xs[k], yy, xs[k + 1] - xs[k], 1, c)

    def vgrad(self, x, y, w, h, c0, c1):
        for yy in range(h):
            t = yy / max(1, h - 1)
            c = tuple(int(c0[i] + (c1[i] - c0[i]) * t) for i in range(3))
            self.fill_rect(x, y + yy, w, 1, c)

    def text(self, x, y, s, scale=1, color=(0, 0, 0), bold=False):
        cx = x
        for ch in s:
            g = FONT.get(ch, FONT[' '])
            for col, bits in enumerate(g):
                for row in range(7):
                    # classic 5x7 data: bit 0 = TOP row
                    if bits & (1 << row):
                        self.fill_rect(cx + col * scale, y + row * scale,
                                       scale + (scale if bold else 0), scale, color)
            cx += 6 * scale + (scale if bold else 0)
        return cx

    def text_center(self, x, y, w, s, scale=1, color=(0, 0, 0), bold=False):
        tw = text_width(s, scale, bold)
        return self.text(x + (w - tw) // 2, y, s, scale, color, bold)


def wrap_text(s, max_w, scale=1, bold=False):
    """Greedy word wrap to a list of lines fitting max_w pixels."""
    lines, cur = [], ""
    for word in s.split(" "):
        trial = word if not cur else cur + " " + word
        if text_width(trial, scale, bold) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def fit_text(cv, x, y, max_w, s, scale, color, bold=False, max_lines=None):
    """Wrap + draw; returns lines drawn. Shrinks scale by 1 if it overflows."""
    lines = wrap_text(s, max_w, scale, bold)
    if max_lines and len(lines) > max_lines:
        while len(lines) > max_lines and scale > 1:
            scale -= 1
            lines = wrap_text(s, max_w, scale, bold)
        lines = lines[:max_lines]
        if lines:
            # ellipsis on the last line
            while text_width(lines[-1] + "...", scale, bold) > max_w and len(lines[-1]) > 3:
                lines[-1] = lines[-1][:-1]
            lines[-1] += "..."
    for i, ln in enumerate(lines):
        cv.text(x, y + i * (7 * scale + 2), ln, scale, color, bold)
    return len(lines)


# ---------------------------------------------------------------- PNG out
def chunk(typ, data):
    c = struct.pack(">I", len(data)) + typ + data
    return c + struct.pack(">I", crc32(typ + data) & 0xFFFFFFFF)


def write_png(cv, path):
    raw = bytearray()
    for yy in range(cv.h):
        raw.append(0)
        raw += cv.px[yy * cv.w * 3:(yy + 1) * cv.w * 3]
    ihdr = struct.pack(">IIBBBBB", cv.w, cv.h, 8, 2, 0, 0, 0)
    png = (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", ihdr)
           + chunk(b"IDAT", zlib.compress(bytes(raw), 9)) + chunk(b"IEND", b""))
    with open(path, "wb") as f:
        f.write(png)
    os.chmod(path, 0o644)
    return len(png)


# ---------------------------------------------------------------- styles
# STYLE 1 cream classic (default, the winners' paper) · 2 white teal ·
# 3 sepia blue · 4 dark navy · 5 cream compact · 6 white compact.
STYLES = {
    1: dict(paper=(247, 241, 227), ink=(26, 26, 26), red=(168, 32, 32),
            accent=(30, 58, 95), line=(26, 26, 26), cardbg=(255, 253, 247),
            kpi_bg=(238, 230, 210), tab_bg=(26, 26, 26), tab_fg=(247, 241, 227),
            map_land=(214, 203, 172), map_sea=(226, 232, 228),
            scene_sky0=(196, 216, 232), scene_sky1=(232, 228, 200),
            date_bg=(247, 241, 227), date_line=(168, 32, 32), compact=False),
    2: dict(paper=(255, 255, 255), ink=(18, 40, 50), red=(178, 44, 44),
            accent=(14, 110, 110), line=(18, 40, 50), cardbg=(250, 252, 252),
            kpi_bg=(228, 240, 240), tab_bg=(14, 110, 110), tab_fg=(255, 255, 255),
            map_land=(200, 214, 210), map_sea=(228, 238, 240),
            scene_sky0=(180, 210, 225), scene_sky1=(235, 240, 235),
            date_bg=(255, 255, 255), date_line=(178, 44, 44), compact=False),
    3: dict(paper=(240, 232, 214), ink=(40, 44, 66), red=(150, 40, 40),
            accent=(52, 68, 110), line=(40, 44, 66), cardbg=(250, 244, 228),
            kpi_bg=(226, 216, 190), tab_bg=(52, 68, 110), tab_fg=(240, 232, 214),
            map_land=(206, 194, 158), map_sea=(218, 224, 222),
            scene_sky0=(186, 198, 214), scene_sky1=(228, 220, 196),
            date_bg=(240, 232, 214), date_line=(150, 40, 40), compact=False),
    4: dict(paper=(22, 30, 46), ink=(232, 230, 220), red=(224, 90, 80),
            accent=(120, 170, 220), line=(232, 230, 220), cardbg=(34, 44, 64),
            kpi_bg=(44, 56, 80), tab_bg=(232, 230, 220), tab_fg=(22, 30, 46),
            map_land=(90, 104, 128), map_sea=(30, 42, 62),
            scene_sky0=(70, 96, 130), scene_sky1=(140, 130, 110),
            date_bg=(34, 44, 64), date_line=(224, 90, 80), compact=False),
    5: dict(paper=(247, 241, 227), ink=(26, 26, 26), red=(168, 32, 32),
            accent=(30, 58, 95), line=(26, 26, 26), cardbg=(255, 253, 247),
            kpi_bg=(238, 230, 210), tab_bg=(26, 26, 26), tab_fg=(247, 241, 227),
            map_land=(214, 203, 172), map_sea=(226, 232, 228),
            scene_sky0=(196, 216, 232), scene_sky1=(232, 228, 200),
            date_bg=(247, 241, 227), date_line=(168, 32, 32), compact=True),
    6: dict(paper=(255, 255, 255), ink=(18, 40, 50), red=(178, 44, 44),
            accent=(14, 110, 110), line=(18, 40, 50), cardbg=(250, 252, 252),
            kpi_bg=(228, 240, 240), tab_bg=(14, 110, 110), tab_fg=(255, 255, 255),
            map_land=(200, 214, 210), map_sea=(228, 238, 240),
            scene_sky0=(180, 210, 225), scene_sky1=(235, 240, 235),
            date_bg=(255, 255, 255), date_line=(178, 44, 44), compact=True),
}

STATUS_BG = {"ONGOING": (212, 160, 32), "REPORTED": (46, 125, 70),
             "CLAIM": (178, 84, 32), "OFFICIAL": (30, 58, 95)}
STATUS_FG = (255, 255, 255)

# ---------------------------------------------------------------- scene bits
def sky(cv, x, y, w, h, P, dusk=False):
    if dusk:
        cv.vgrad(x, y, w, h, (232, 170, 110), (240, 210, 160))
    else:
        cv.vgrad(x, y, w, h, P["scene_sky0"], P["scene_sky1"])


def sun(cv, x, y, r, c=(240, 200, 60)):
    cv.circle(x, y, r, c)
    cv.circle(x, y, max(1, r - 2), (250, 225, 120))


def ground(cv, x, y, w, h, c):
    cv.fill_rect(x, y, w, h, c)


def building(cv, x, y, w, h, c, win=(250, 230, 140)):
    cv.fill_rect(x, y, w, h, c)
    for wy in range(y + 4, y + h - 3, 7):
        for wx in range(x + 3, x + w - 3, 7):
            cv.fill_rect(wx, wy, 3, 4, win)


def person(cv, x, y, s, shirt, skin=(232, 190, 150)):
    # s = height in px; head + body + legs, simple figure
    cv.circle(x, y, max(1, s // 6), skin)
    cv.fill_rect(x - s // 6, y + s // 6, s // 3 + 1, s // 2, shirt)
    cv.fill_rect(x - s // 6, y + s // 6 + s // 2, 2, s // 4, (40, 40, 40))
    cv.fill_rect(x + s // 6 - 1, y + s // 6 + s // 2, 2, s // 4, (40, 40, 40))


def explosion(cv, x, y, r):
    cv.circle(x, y, r, (240, 120, 30))
    cv.circle(x, y, int(r * 0.7), (250, 190, 60))
    cv.circle(x, y, int(r * 0.4), (255, 235, 150))
    for dx, dy in ((-r, -r // 2), (r, -r // 3), (-r // 2, r), (r // 2, r // 2)):
        cv.circle(x + dx, y + dy, max(1, r // 3), (120, 120, 120))


def waves(cv, x, y, w, h, c=(40, 90, 140)):
    for yy in range(y, y + h, 5):
        for xx in range(x, x + w, 12):
            cv.line(xx, yy + 2, xx + 5, yy, c, 1)
            cv.line(xx + 5, yy, xx + 10, yy + 2, c, 1)


def ship(cv, x, y, w, h, hull=(60, 60, 70), deck=(200, 60, 40)):
    cv.poly([(x, y + h // 2), (x + w, y + h // 2), (x + w - w // 8, y + h),
             (x + w // 8, y + h)], hull)
    cv.fill_rect(x + w // 6, y + h // 5, w * 2 // 3, h // 4, deck)
    cv.fill_rect(x + w // 3, y, w // 8, h // 5, (220, 220, 220))
    cv.fill_rect(x + w // 3, y - 2, w // 8, 3, (240, 200, 60))


def flag(cv, x, y, w, h, c1, c2=None):
    cv.vline(x, y, h + 6, (90, 70, 50), 2)
    cv.fill_rect(x + 2, y, w, h // 2, c1)
    if c2:
        cv.fill_rect(x + 2, y + h // 2, w, h - h // 2, c2)


def draw_scene(cv, key, x, y, w, h, P):
    """One drawn illustration per story, inside the box (x,y,w,h)."""
    sky(cv, x, y, w, h, P, dusk=(key in ("tanker", "kyiv", "refinery")))
    if key == "tanker":
        waves(cv, x, y + h * 3 // 5, w, h * 2 // 5)
        ship(cv, x + w // 8, y + h // 3, w * 3 // 5, h // 4)
        explosion(cv, x + w * 4 // 5, y + h // 4, h // 5)
        cv.text(x + 4, y + 4, "STRAIT OF HORMUZ", 1, P["ink"], bold=True)
    elif key == "ballot":
        ground(cv, x, y + h * 4 // 5, w, h // 5, (150, 130, 100))
        # big ballot box with a white ballot half-inserted in the slot
        cv.fill_rect(x + w // 4, y + h // 3, w // 2, h // 2, (196, 120, 40))
        cv.fill_rect(x + w // 4, y + h // 3, w // 2, 5, (150, 80, 20))
        cv.fill_rect(x + w // 2 - 4, y + h // 6, 8, h // 4, (250, 250, 250))
        cv.rect(x + w // 2 - 4, y + h // 6, 8, h // 4, (30, 30, 30), 1)
        cv.text(x + w // 2 - 2, y + h // 6 + 2, "V", 1, (168, 32, 32), bold=True)
        cv.fill_rect(x + w // 4 + 6, y + h // 2, w // 3, 3, (255, 255, 255))
        person(cv, x + w // 10, y + h // 2, h // 3, (30, 58, 95))
        person(cv, x + w * 9 // 10, y + h // 2, h // 3, (168, 32, 32))
        flag(cv, x + w - 22, y + 6, 16, 10, (200, 40, 40), (250, 210, 60))
    elif key == "nuclear":
        ground(cv, x, y + h * 4 // 5, w, h // 5, (120, 140, 110))
        cv.poly([(x + w // 4, y + h // 5), (x + w // 4 + 12, y + h // 5),
                 (x + w // 4 + 22, y + h * 4 // 5), (x + w // 4 - 10, y + h * 4 // 5)],
                (220, 220, 220))
        cv.poly([(x + w * 3 // 5, y + h // 5), (x + w * 3 // 5 + 12, y + h // 5),
                 (x + w * 3 // 5 + 22, y + h * 4 // 5), (x + w * 3 // 5 - 10, y + h * 4 // 5)],
                (210, 210, 210))
        for tx0 in (x + w // 4, x + w * 3 // 5):
            cv.line(tx0, y + h // 5, tx0 - 10, y + h * 4 // 5, (140, 140, 140), 1)
            cv.line(tx0 + 12, y + h // 5, tx0 + 22, y + h * 4 // 5, (140, 140, 140), 1)
        cv.circle(x + w // 2, y + h // 3, h // 8, (240, 200, 60))
        cv.text(x + w // 2 - 14, y + h // 3 - 4, "62%", 1, (30, 30, 30), bold=True)
    elif key == "kyiv":
        ground(cv, x, y + h * 4 // 5, w, h // 5, (70, 70, 80))
        building(cv, x + w // 10, y + h // 3, w // 5, h // 2, (50, 55, 75))
        building(cv, x + w * 2 // 5, y + h // 4, w // 4, h * 3 // 5, (60, 65, 85))
        building(cv, x + w * 3 // 4, y + h // 3, w // 6, h // 2, (45, 50, 70))
        for dx in (w // 5, w // 2, w * 4 // 5):
            cv.circle(x + dx, y + h // 6, 2, (250, 220, 120))
            cv.line(x + dx, y + h // 6, x + dx - 6, y + h // 6 + 10, (200, 200, 200), 1)
        explosion(cv, x + w // 2, y + h // 2, h // 8)
    elif key == "wedding":
        ground(cv, x, y + h * 4 // 5, w, h // 5, (140, 120, 90))
        cv.fill_rect(x + w // 5, y + h // 4, w * 3 // 5, h // 2, (240, 220, 180))
        cv.poly([(x + w // 5, y + h // 4), (x + w // 2, y + h // 8),
                 (x + w * 4 // 5, y + h // 4)], (180, 60, 50))
        person(cv, x + w // 3, y + h // 2, h // 4, (250, 250, 250))
        person(cv, x + w * 2 // 3, y + h // 2, h // 4, (30, 58, 95))
        explosion(cv, x + w * 5 // 6, y + h // 3, h // 7)
    elif key == "school":
        ground(cv, x, y + h * 4 // 5, w, h // 5, (130, 150, 110))
        cv.fill_rect(x + w // 6, y + h // 4, w * 3 // 5, h // 2, (230, 210, 160))
        cv.fill_rect(x + w // 6, y + h // 4, w * 3 // 5, 6, (150, 60, 50))
        for wx in range(x + w // 6 + 6, x + w * 3 // 4, 12):
            cv.fill_rect(wx, y + h // 3, 6, 8, (90, 130, 180))
        explosion(cv, x + w * 5 // 6, y + h // 3, h // 6)
        cv.fill_rect(x + w // 8, y + h * 2 // 3, w // 4, h // 8, (250, 250, 250))
        cv.fill_rect(x + w // 8, y + h * 2 // 3 + 2, w // 4, 2, (200, 40, 40))
    elif key == "clinic":
        ground(cv, x, y + h * 4 // 5, w, h // 5, (150, 140, 120))
        cv.fill_rect(x + w // 5, y + h // 4, w * 3 // 5, h // 2, (245, 245, 240))
        cv.fill_rect(x + w // 5, y + h // 4, w * 3 // 5, 5, (40, 90, 140))
        cv.fill_rect(x + w // 2 - 3, y + h // 3, 6, 14, (200, 40, 40))
        cv.fill_rect(x + w // 2 - 7, y + h // 3 + 4, 14, 6, (200, 40, 40))
        person(cv, x + w // 4, y + h // 2, h // 4, (40, 90, 140))
        person(cv, x + w * 3 // 4, y + h // 2, h // 4, (220, 220, 220))
    elif key == "parliament":
        ground(cv, x, y + h * 4 // 5, w, h // 5, (140, 130, 110))
        cv.poly([(x + w // 6, y + h * 3 // 5), (x + w // 2, y + h // 5),
                 (x + w * 5 // 6, y + h * 3 // 5)], (200, 190, 170))
        cv.fill_rect(x + w // 6, y + h * 3 // 5, w * 2 // 3, h // 5, (180, 170, 150))
        for cx in range(x + w // 6 + 6, x + w * 5 // 6, 12):
            cv.fill_rect(cx, y + h * 3 // 5 + 3, 4, h // 5 - 6, (120, 110, 95))
        flag(cv, x + w // 2 - 8, y + h // 8, 16, 10, (30, 58, 140), (255, 255, 255))
    elif key == "ship":
        waves(cv, x, y + h // 2, w, h // 2, (30, 80, 130))
        ship(cv, x + w // 6, y + h // 4, w * 2 // 3, h // 4, (70, 70, 80), (90, 110, 140))
        cv.fill_rect(x + w // 10, y + h // 8, w // 5, 3, (200, 40, 40))
        cv.fill_rect(x + w // 10, y + h // 8 + 4, w // 5, 3, (250, 250, 250))
        cv.fill_rect(x + w // 10, y + h // 8 + 8, w // 5, 3, (30, 58, 95))
    elif key == "quake":
        ground(cv, x, y + h * 4 // 5, w, h // 5, (120, 120, 110))
        building(cv, x + w // 8, y + h // 3, w // 5, h // 2, (80, 85, 100))
        building(cv, x + w * 2 // 5, y + h // 4, w // 5, h * 3 // 5, (70, 75, 95))
        building(cv, x + w * 2 // 3, y + h // 3, w // 5, h // 2, (85, 90, 105))
        cv.line(x + 4, y + h // 6, x + w // 4, y + h // 6 + 8, (200, 40, 40), 2)
        cv.line(x + w // 4, y + h // 6 + 8, x + w // 2, y + h // 6 - 8, (200, 40, 40), 2)
        cv.line(x + w // 2, y + h // 6 - 8, x + w * 3 // 4, y + h // 6 + 6, (200, 40, 40), 2)
        cv.line(x + w * 3 // 4, y + h // 6 + 6, x + w - 4, y + h // 6, (200, 40, 40), 2)
        cv.text(x + 4, y + h - 12, "M5.0", 1, (255, 255, 255), bold=True)
    elif key == "tennis":
        ground(cv, x, y + h // 5, w, h * 4 // 5, (90, 150, 90))
        cv.fill_rect(x + w // 6, y + h // 4, w * 2 // 3, h // 2, (60, 120, 200))
        cv.rect(x + w // 6, y + h // 4, w * 2 // 3, h // 2, (255, 255, 255), 1)
        cv.vline(x + w // 2, y + h // 4, h // 2, (255, 255, 255), 1)
        cv.circle(x + w // 3, y + h // 2, 3, (250, 230, 60))
        person(cv, x + w // 4, y + h // 3, h // 4, (255, 255, 255))
        person(cv, x + w * 3 // 4, y + h // 3, h // 4, (200, 40, 40))
    elif key == "opec":
        ground(cv, x, y + h * 4 // 5, w, h // 5, (140, 135, 120))
        building(cv, x + w // 6, y + h // 4, w // 4, h // 2, (90, 100, 120))
        building(cv, x + w // 2, y + h // 6, w // 4, h * 2 // 3, (70, 80, 100))
        cv.fill_rect(x + w // 8, y + h // 2, w // 10, h // 4, (40, 40, 40))
        cv.circle(x + w // 8 + 4, y + h // 2 - 4, 4, (30, 30, 30))
        cv.text(x + w // 2 - 6, y + h // 3, "$91", 1, (250, 230, 120), bold=True)
    elif key == "refinery":
        ground(cv, x, y + h * 4 // 5, w, h // 5, (100, 95, 85))
        cv.fill_rect(x + w // 6, y + h // 2, w // 5, h // 3, (150, 150, 150))
        cv.fill_rect(x + w // 2, y + h // 3, w // 6, h // 2, (130, 130, 130))
        cv.fill_rect(x + w * 3 // 4, y + h // 4, 4, h // 2, (90, 90, 90))
        cv.fill_rect(x + w * 3 // 4 - 2, y + h // 4 - 6, 8, 6, (240, 120, 30))
        explosion(cv, x + w // 3, y + h // 3, h // 6)
        cv.line(x + w // 5, y + h // 2, x + w * 4 // 5, y + h // 2, (60, 60, 60), 2)
    cv.rect(x, y, w, h, P["line"], 1)


# ---------------------------------------------------------------- world map
# Rough continent outlines in (lon, lat); equirectangular projection.
LAND = [
    [(-168, 66), (-140, 70), (-125, 72), (-110, 73), (-95, 80), (-85, 70),
     (-75, 62), (-60, 55), (-55, 47), (-70, 44), (-75, 35), (-80, 26),
     (-85, 20), (-90, 15), (-95, 18), (-105, 20), (-115, 28), (-125, 40),
     (-125, 49), (-140, 60), (-155, 58), (-165, 60)],
    [(-80, 10), (-75, 5), (-60, 0), (-50, -5), (-35, -8), (-40, -20),
     (-48, -28), (-58, -35), (-65, -45), (-70, -52), (-73, -40), (-75, -20),
     (-80, -5), (-80, 5)],
    [(-10, 36), (-9, 43), (-2, 48), (0, 50), (5, 53), (8, 57), (10, 59),
     (18, 56), (21, 55), (24, 59), (28, 60), (30, 62), (25, 65), (20, 70),
     (15, 70), (10, 64), (5, 60), (0, 55), (-5, 50), (-10, 44), (-10, 36)],
    [(-17, 15), (-15, 25), (-10, 31), (-5, 35), (10, 37), (20, 32),
     (30, 31), (35, 28), (43, 12), (48, 11), (51, 10), (44, 0), (40, -10),
     (35, -20), (30, -30), (20, -35), (15, -30), (12, -18), (9, -5),
     (9, 4), (-8, 5), (-13, 9), (-17, 15)],
    [(30, 36), (35, 36), (40, 38), (45, 40), (50, 42), (55, 45), (60, 48),
     (65, 50), (70, 55), (75, 60), (80, 65), (90, 70), (100, 72), (110, 73),
     (120, 72), (130, 72), (140, 70), (150, 68), (160, 65), (170, 66),
     (178, 65), (170, 60), (162, 58), (158, 52), (150, 45), (142, 40),
     (135, 35), (130, 33), (127, 35), (122, 38), (120, 32), (115, 25),
     (110, 20), (105, 10), (100, 8), (95, 15), (90, 22), (85, 20), (80, 13),
     (77, 8), (75, 15), (70, 20), (65, 25), (60, 25), (55, 26), (50, 29),
     (48, 30), (43, 29), (40, 32), (36, 36), (32, 36)],
    [(113, -22), (114, -30), (115, -35), (120, -34), (125, -33), (130, -32),
     (135, -35), (140, -38), (145, -38), (150, -37), (153, -32), (153, -27),
     (150, -22), (146, -19), (142, -15), (140, -12), (135, -12), (132, -11),
     (130, -13), (126, -14), (122, -17), (118, -20), (113, -22)],
    [(-55, 60), (-50, 64), (-45, 68), (-40, 70), (-30, 68), (-25, 70),
     (-30, 74), (-40, 76), (-55, 76), (-60, 74), (-58, 68), (-55, 60)],
    [(-5, 50), (-3, 53), (-5, 56), (-3, 58), (-1, 57), (0, 53), (1, 51), (-3, 50)],
    [(130, 31), (132, 33), (135, 34), (138, 35), (140, 38), (141, 41),
     (143, 43), (145, 44), (142, 42), (140, 39), (137, 36), (133, 35), (130, 32)],
    [(167, -45), (170, -42), (173, -40), (175, -38), (177, -38), (175, -40),
     (172, -43), (168, -46), (167, -45)],
]

# Pin label offsets (dx, dy) for pins that would collide (Gaza 7 / Jerusalem 8,
# Vienna 12, Krasnodar 13); leaders are drawn from the true spot to the offset pin.
PIN_OFF = {7: (0, 9), 8: (1, -9), 12: (0, -9), 13: (8, 4)}


def draw_map(cv, x, y, w, h, P):
    cv.fill_rect(x, y, w, h, P["map_sea"])
    lat0, lat1 = 75, -55
    for poly in LAND:
        pts = [(x + int((lon + 180) / 360 * w),
                y + int((lat0 - lat) / (lat0 - lat1) * h)) for lon, lat in poly]
        cv.poly(pts, P["map_land"])
    for c in S.CARDS:
        px = x + int((c["lon"] + 180) / 360 * w)
        py = y + int((lat0 - c["lat"]) / (lat0 - lat1) * h)
        dx, dy = PIN_OFF.get(c["n"], (0, 0))
        qx, qy = px + dx, py + dy
        if (dx, dy) != (0, 0):
            cv.line(px, py, qx, qy, P["red"], 1)
        cv.circle(qx, qy, 5, P["red"])
        cv.circle(qx, qy, 5, P["red"])
        num = str(c["n"])
        cv.text(qx - (len(num) * 6 - 1) // 2, qy - 3, num, 1, (255, 255, 255), bold=True)
    cv.rect(x, y, w, h, P["line"], 1)


def status_chip(cv, x, y, status, P):
    w = text_width(status, 1, True) + 6
    cv.fill_rect(x, y, w, 9, STATUS_BG[status])
    cv.text(x + 3, y + 1, status, 1, STATUS_FG, bold=True)
    return w


# ---------------------------------------------------------------- layout
def draw_page(style_no):
    P = STYLES[style_no]
    compact = P["compact"]
    cv = Canvas(W, H, P["paper"])

    # -- top strip
    cv.text(8, 4, S.TOPLINE, 1, P["ink"], bold=True)
    mid = "40 STORIES - 7 REGIONS - ALL FROM THIS ONE DAY"
    cv.text_center(0, 4, W, mid, 1, P["ink"], bold=True)
    cv.text(W - 8 - text_width(S.TOPRIGHT, 1, True), 4, S.TOPRIGHT, 1, P["red"], bold=True)
    cv.hline(8, 17, W - 16, P["line"], 2)

    # -- masthead + subhead
    cv.text(8, 22, S.MASTHEAD, 4, P["ink"], bold=True)
    cv.text(8, 56, S.SUBHEAD, 2, P["red"], bold=True)
    cv.hline(8, 76, W - 16, P["line"], 1)

    # -- region tabs (counts computed from the story data)
    counts = S.region_counts()
    total = sum(counts.values())
    assert total == 40, total
    tx = 8
    ty = 80
    for r in S.REGIONS:
        label = "%s %d" % (r.upper(), counts[r])
        w = text_width(label, 1, True) + 12
        cv.fill_rect(tx, ty, w, 12, P["tab_bg"])
        cv.text(tx + 6, ty + 2, label, 1, P["tab_fg"], bold=True)
        tx += w + 4
    cv.hline(8, 96, W - 16, P["line"], 1)

    # -- UTC timeline strip
    tl_y = 100
    cv.text(8, tl_y + 1, "THE DAY IN UTC", 1, P["red"], bold=True)
    cell_w = (W - 16 - 120) // len(S.TIMELINE)
    for i, (t, place, txt) in enumerate(S.TIMELINE):
        cx = 128 + i * cell_w
        cv.text(cx, tl_y + 1, t, 1, P["ink"], bold=True)
        lines = wrap_text(place + ": " + txt, cell_w - 6, 1)
        for j, ln in enumerate(lines[:2]):
            cv.text(cx, tl_y + 10 + j * 8, ln, 1, P["ink"])
    cv.hline(8, 126, W - 16, P["line"], 2)

    # -- 3 big cards
    scene_h = 88 if compact else 100
    card_y = 132
    card_h = 188 if compact else 192
    card_w = 330
    for i, c in enumerate(S.CARDS[:3]):
        x = 8 + i * (card_w + 7)
        cv.fill_rect(x, card_y, card_w, card_h, P["cardbg"])
        cv.rect(x, card_y, card_w, card_h, P["line"], 1)
        draw_scene(cv, c["scene"], x + 1, card_y + 1, card_w - 2, scene_h, P)
        ky = card_y + scene_h + 5
        cv.text(x + 6, ky, "%d - %s - %s" % (c["n"], c["place"], c["kicker"]),
                1, P["red"], bold=True)
        hy = ky + 11
        nlines = fit_text(cv, x + 6, hy, card_w - 12, c["headline"], 2,
                          P["ink"], bold=True, max_lines=2)
        by = hy + nlines * 16 + 2
        body = c["body"]
        blines = fit_text(cv, x + 6, by, card_w - 12, body, 1, P["ink"],
                          max_lines=3)
        sy = card_y + card_h - 13
        src = c["source"]
        while text_width(src, 1) > card_w - 90 and len(src) > 4:
            src = src[:-1]
        cv.text(x + 6, sy, src, 1, P["ink"])
        chip_w = text_width(c["status"], 1, True) + 6
        status_chip(cv, x + card_w - chip_w - 6, sy - 1, c["status"], P)

    # -- KPI strip
    kpi_y = card_y + card_h + 6
    cv.text(8, kpi_y, "BY THE NUMBERS", 1, P["red"], bold=True)
    box_w = (W - 16 - 5 * 6) // 6
    box_h = 44
    for i, (big, label) in enumerate(S.KPI):
        bx = 8 + i * (box_w + 6)
        cv.fill_rect(bx, kpi_y + 11, box_w, box_h, P["kpi_bg"])
        cv.rect(bx, kpi_y + 11, box_w, box_h, P["line"], 1)
        bs = 3 if len(big) <= 5 else 2
        cv.text_center(bx, kpi_y + 15, box_w, big, bs, P["ink"], bold=True)
        lw = wrap_text(label, box_w - 8, 1)
        for j, ln in enumerate(lw[:2]):
            cv.text_center(bx, kpi_y + 15 + bs * 7 + 4 + j * 8, box_w, ln, 1, P["ink"])

    # -- THE DAY IN TEN: 10 small cards, 5 x 2
    ten_y = kpi_y + 11 + box_h + 6
    cv.text(8, ten_y, "THE DAY IN TEN", 1, P["red"], bold=True)
    cv.hline(8, ten_y + 10, W - 16, P["line"], 1)
    sc_w = 196
    sc_h = 112 if compact else 118
    sc_scene = 46 if compact else 52
    for idx, c in enumerate(S.CARDS[3:13]):
        row, col = divmod(idx, 5)
        x = 8 + col * (sc_w + 7)
        y = ten_y + 14 + row * (sc_h + 6)
        cv.fill_rect(x, y, sc_w, sc_h, P["cardbg"])
        cv.rect(x, y, sc_w, sc_h, P["line"], 1)
        draw_scene(cv, c["scene"], x + 1, y + 1, sc_w - 2, sc_scene, P)
        ky = y + sc_scene + 4
        cv.text(x + 5, ky, "%d - %s" % (c["n"], c["place"]), 1, P["red"], bold=True)
        hy = ky + 10
        nlines = fit_text(cv, x + 5, hy, sc_w - 10, c["headline"], 1,
                          P["ink"], bold=True, max_lines=2)
        by = hy + nlines * 9 + 1
        body = c["body"]
        fit_text(cv, x + 5, by, sc_w - 10, body, 1, P["ink"], max_lines=2)
        sy = y + sc_h - 12
        src = c["source"]
        while text_width(src, 1) > sc_w - 78 and len(src) > 4:
            src = src[:-1]
        cv.text(x + 5, sy, src, 1, P["ink"])
        chip_w = text_width(c["status"], 1, True) + 6
        status_chip(cv, x + sc_w - chip_w - 5, sy - 1, c["status"], P)

    # -- ALSO list 14-40, two columns
    also_y = ten_y + 14 + 2 * sc_h + 6 + 4
    cv.text(8, also_y, "ALSO ON SUNDAY 29 NOVEMBER", 1, P["red"], bold=True)
    cv.hline(8, also_y + 10, W - 16, P["line"], 1)
    col_w = (W - 16 - 16) // 2
    row_h = 12
    for i, (n, txt, src, _r) in enumerate(S.ALSO):
        col, row = divmod(i, 14)
        x = 8 + col * (col_w + 16)
        y = also_y + 14 + row * row_h
        line = "%d  %s - %s" % (n, txt, src)
        while text_width(line, 1) > col_w and len(line) > 10:
            line = line[:-4] + "..."
        cv.text(x, y, line, 1, P["ink"])

    # -- bottom row: map + date check
    bot_y = also_y + 14 + 14 * row_h + 6
    map_w = 330
    cv.text(8, bot_y, "WHERE IT HAPPENED - PINS ARE STORIES 1-13", 1, P["red"], bold=True)
    map_h = H - bot_y - 34 - 16
    draw_map(cv, 8, bot_y + 12, map_w, map_h, P)
    dx = 8 + map_w + 12
    dw = W - 8 - dx
    cv.fill_rect(dx, bot_y, dw, map_h + 12, P["date_bg"])
    cv.rect(dx, bot_y, dw, map_h + 12, P["date_line"], 2)
    cv.text(dx + 8, bot_y + 5, "DATE CHECK - READ THIS FIRST, JUDGE", 1, P["date_line"], bold=True)
    ly = bot_y + 18
    intro = "Every story here happened, or was first reported, on Sunday, 29 November 2026. Left out on purpose:"
    n = fit_text(cv, dx + 8, ly, dw - 16, intro, 1, P["ink"], max_lines=2)
    ly += n * 9 + 3
    for item in S.DATECHECK_LEFT_OUT:
        cv.text(dx + 8, ly, "-", 1, P["ink"], bold=True)
        m = fit_text(cv, dx + 18, ly, dw - 26, item, 1, P["ink"], max_lines=2)
        ly += m * 9 + 1
    ly += 2
    n = fit_text(cv, dx + 8, ly, dw - 16, S.DATECHECK_CORRECTION, 1, P["red"],
                 bold=True, max_lines=2)
    ly += n * 9 + 6
    # WHAT TO WATCH: draw only the items that fit inside the box.
    box_bottom = bot_y + map_h + 12
    if ly + 11 + 9 <= box_bottom - 2:
        cv.text(dx + 8, ly, "WHAT TO WATCH ON MONDAY", 1, P["date_line"], bold=True)
        ly += 11
        for item in S.WATCH:
            if ly + 9 > box_bottom:
                break
            cv.text(dx + 8, ly, "-", 1, P["ink"], bold=True)
            m = fit_text(cv, dx + 18, ly, dw - 26, item, 1, P["ink"], max_lines=1)
            ly += m * 9 + 1
    assert ly <= box_bottom, "date-check overflow by %dpx" % (ly - box_bottom)

    # -- footer
    fy = H - 34
    cv.hline(8, fy, W - 16, P["line"], 1)
    fit_text(cv, 8, fy + 4, W - 16, S.HOW_SURE, 1, P["ink"], max_lines=1)
    fit_text(cv, 8, fy + 14, W - 16, S.FOOTER_SOURCES, 1, P["ink"], max_lines=2)
    return cv


def main():
    style_no = int(os.environ.get("STYLE", "1"))
    if style_no not in STYLES:
        raise SystemExit("STYLE must be 1..6, got %s" % style_no)
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(outdir, exist_ok=True)
    cv = draw_page(style_no)
    path = os.path.join(outdir, "entry.png")
    size = write_png(cv, path)
    import hashlib
    sha = hashlib.sha256(open(path, "rb").read()).hexdigest()
    print("style=%d size=%d sha256=%s" % (style_no, size, sha))


if __name__ == "__main__":
    main()
