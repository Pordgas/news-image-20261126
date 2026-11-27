#!/usr/bin/env python3
"""Draw the 26 November 2026 world-news front page (1024x1024 PNG).

Fresh code written for this entry. Draws everything with Pillow primitives:
no photos, no external images, no network. Run: python3 draw_frontpage.py
"""

import math
import os

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
MARGIN = 26
PAPER = (246, 241, 227)      # cream newsprint
INK = (26, 26, 26)
NAVY = (31, 56, 100)
RED = (179, 32, 44)
GREY = (110, 108, 100)
RULE = (90, 88, 80)
PANEL_BG = (255, 253, 246)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


F_NAME = lambda s: font("DejaVuSerif-Bold.ttf", s)
F_SUB = lambda s: font("DejaVuSans.ttf", s)
F_BODY = lambda s: font("DejaVuSans.ttf", s)
F_BOLD = lambda s: font("DejaVuSans-Bold.ttf", s)
F_SERIF = lambda s: font("DejaVuSerif.ttf", s)


def text_w(draw, text, f):
    return draw.textlength(text, font=f)


def wrap(draw, text, f, max_w):
    """Wrap text into lines that fit max_w pixels."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if text_w(draw, trial, f) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_wrapped(draw, x, y, text, f, max_w, leading, fill=INK):
    """Draw wrapped text; return y just below the last line."""
    for line in wrap(draw, text, f, max_w):
        draw.text((x, y), line, font=f, fill=fill)
        y += leading
    return y


def hline(draw, y, x0, x1, width, fill=RULE):
    draw.line([(x0, y), (x1, y)], fill=fill, width=width)


# ---------------------------------------------------------------- illustrations

def ill_storm(d, x, y, w, h):
    """Thanksgiving nor'easter: dark sky, clouds, lightning, rain, houses."""
    # sky bands, dark slate to lighter
    bands = [(38, 48, 66), (48, 60, 80), (60, 74, 96), (74, 88, 110)]
    for i, col in enumerate(bands):
        d.rectangle([x, y + i * h // 4, x + w, y + (i + 1) * h // 4], fill=col)
    # clouds
    for cx, cy, cw, ch in [(x + 30, y + 6, 180, 42), (x + 200, y - 6, 220, 48),
                           (x + 480, y + 10, 200, 40), (x + 700, y + 2, 220, 44),
                           (x + 120, y + 26, 160, 34), (x + 560, y + 30, 180, 34)]:
        d.ellipse([cx, cy, cx + cw, cy + ch], fill=(28, 36, 52))
    # lightning bolt
    bolt = [(x + 640, y + 18), (x + 612, y + 74), (x + 632, y + 74),
            (x + 606, y + 128), (x + 668, y + 52), (x + 646, y + 52),
            (x + 672, y + 18)]
    d.polygon(bolt, fill=(255, 214, 64), outline=(230, 170, 20))
    # rain, diagonal streaks
    for rx in range(x + 12, x + w - 8, 26):
        d.line([(rx, y + 62), (rx - 9, y + 96)], fill=(170, 190, 210), width=2)
    # ground + houses
    gy = y + h - 34
    d.rectangle([x, gy, x + w, y + h], fill=(22, 26, 36))
    for hx, hw, hh, lit in [(x + 40, 90, 26, True), (x + 180, 110, 30, False),
                            (x + 780, 100, 28, True), (x + 880, 70, 22, False)]:
        d.rectangle([hx, gy - hh, hx + hw, gy], fill=(16, 19, 28))
        d.polygon([(hx - 6, gy - hh), (hx + hw // 2, gy - hh - 16),
                   (hx + hw + 6, gy - hh)], fill=(16, 19, 28))
        if lit:
            d.rectangle([hx + hw // 2 - 6, gy - hh + 8, hx + hw // 2 + 6, gy - hh + 20],
                        fill=(255, 214, 64))
    # leaning power pole
    d.line([(x + 340, gy), (x + 322, gy - 52)], fill=(12, 14, 20), width=5)
    d.line([(x + 312, gy - 44), (x + 336, gy - 48)], fill=(12, 14, 20), width=4)


def ill_flags(d, x, y, w, h):
    """US and Russian flags with a speech bubble: 'PULL BACK'."""
    fw, fh = w // 2 - 8, h - 6
    # US flag, left
    ux, uy = x, y + 3
    for i in range(7):
        col = (179, 32, 44) if i % 2 == 0 else (255, 255, 255)
        d.rectangle([ux, uy + i * fh // 7, ux + fw, uy + (i + 1) * fh // 7], fill=col)
    d.rectangle([ux, uy, ux + fw * 2 // 5, uy + fh * 4 // 7], fill=(31, 56, 100))
    for r in range(3):
        for c in range(4):
            d.ellipse([ux + 6 + c * 13, uy + 5 + r * 11,
                       ux + 11 + c * 13, uy + 10 + r * 11], fill=(255, 255, 255))
    # Russian tricolour, right
    rx = x + w // 2 + 8
    for i, col in enumerate([(255, 255, 255), (0, 57, 166), (213, 0, 50)]):
        d.rectangle([rx, y + 3 + i * fh // 3, rx + fw, y + 3 + (i + 1) * fh // 3], fill=col)
    # speech bubble between the flags, slightly overlapping
    bx, by, bw, bh = x + w // 2 - 62, y + h - 34, 124, 30
    d.rounded_rectangle([bx, by, bx + bw, by + bh], radius=8,
                        fill=(255, 255, 255), outline=NAVY, width=2)
    d.polygon([(bx + 18, by + bh), (bx + 30, by + bh), (bx + 22, by + bh + 9)],
              fill=(255, 255, 255), outline=NAVY)
    d.text((bx + bw // 2, by + bh // 2), "PULL BACK", font=F_BOLD(15),
           fill=NAVY, anchor="mm")


def ill_redsea(d, x, y, w, h):
    """Red Sea port: ship, waves, explosion and missile trail."""
    # sky and sea
    d.rectangle([x, y, x + w, y + h * 2 // 3], fill=(214, 226, 232))
    d.rectangle([x, y + h * 2 // 3, x + w, y + h], fill=(28, 90, 130))
    for wy in (y + h * 2 // 3 + 8, y + h * 2 // 3 + 20):
        for wx in range(x + 6, x + w - 20, 44):
            d.arc([wx, wy, wx + 34, wy + 12], 180, 360, fill=(200, 225, 240), width=2)
    # ship: hull + containers + bridge tower
    d.polygon([(x + 30, y + h - 22), (x + 190, y + h - 22), (x + 176, y + h - 44),
               (x + 44, y + h - 44)], fill=(40, 44, 54))
    for cx, col in [(x + 58, (179, 32, 44)), (x + 92, (31, 56, 100)),
                    (x + 126, (200, 160, 40))]:
        d.rectangle([cx, y + h - 62, cx + 30, y + h - 44], fill=col)
    d.rectangle([x + 160, y + h - 74, x + 182, y + h - 44], fill=(230, 230, 230))
    d.rectangle([x + 164, y + h - 70, x + 178, y + h - 62], fill=(31, 56, 100))
    # missile trail arcing down from upper right
    d.arc([x + w - 210, y - 6, x + w + 10, y + 66], 215, 330,
          fill=(90, 90, 90), width=3)
    d.ellipse([x + w - 62, y + 34, x + w - 54, y + 42], fill=(60, 60, 60))
    # explosion starburst
    ex, ey = x + w - 52, y + 26
    pts = []
    for i in range(12):
        ang = i * 3.14159 / 6
        r = 26 if i % 2 == 0 else 12
        pts.append((ex + r * math.cos(ang),
                    ey + r * math.sin(ang)))
    d.polygon(pts, fill=(255, 150, 30), outline=(200, 60, 20))
    d.ellipse([ex - 9, ey - 9, ex + 9, ey + 9], fill=(255, 220, 90))


def ill_plane(d, x, y, w, h):
    """Grounded airliner on the tarmac."""
    d.rectangle([x, y, x + w, y + h], fill=(198, 214, 228))
    # clouds
    for cx, cy, cw in [(x + 10, y + 8, 90), (x + 150, y + 2, 110), (x + 320, y + 10, 90)]:
        d.ellipse([cx, cy, cx + cw, cy + 20], fill=(255, 255, 255))
    # tarmac
    ty = y + h - 22
    d.rectangle([x, ty, x + w, y + h], fill=(70, 72, 78))
    d.line([(x + 8, ty + 11), (x + w - 8, ty + 11)], fill=(255, 220, 60), width=2)
    # plane body (side view)
    px, py = x + 60, ty - 40
    d.ellipse([px, py, px + 330, py + 32], fill=(245, 245, 245))
    d.polygon([(px + 296, py + 6), (px + 358, py - 30), (px + 354, py + 12)],
              fill=(245, 245, 245))  # tail fin
    d.polygon([(px + 150, py + 16), (px + 196, py + 46), (px + 244, py + 16)],
              fill=(200, 206, 214))  # wing
    d.polygon([(px + 30, py + 16), (px + 62, py + 34), (px + 96, py + 16)],
              fill=(200, 206, 214))
    for wx in range(px + 34, px + 290, 28):
        d.ellipse([wx, py + 10, wx + 8, py + 18], fill=(31, 56, 100))
    d.ellipse([px + 316, py + 10, px + 328, py + 20], fill=(31, 56, 100))  # nose
    # wheels
    for wx in (px + 90, px + 250):
        d.ellipse([wx, ty - 8, wx + 10, ty + 2], fill=(20, 20, 20))
    # GROUNDED tag
    tag = "GROUNDED"
    tw = d.textlength(tag, font=F_BOLD(15))
    d.rounded_rectangle([x + w - tw - 22, y + 6, x + w - 8, y + 30], radius=6, fill=RED)
    d.text((x + w - tw // 2 - 15, y + 18), tag, font=F_BOLD(15),
           fill=(255, 255, 255), anchor="mm")


def ill_cyber(d, x, y, w, h):
    """Monitor with code and a Swiss-cross shield."""
    d.rectangle([x, y, x + w, y + h], fill=(24, 30, 48))
    # monitor
    mx, my, mw, mh = x + 12, y + 8, w - 120, h - 26
    d.rounded_rectangle([mx, my, mx + mw, my + mh], radius=6,
                        fill=(16, 20, 34), outline=(90, 100, 120), width=2)
    d.line([(mx + 10, my + mh - 8), (mx + mw - 10, my + mh - 8)],
           fill=(60, 70, 95), width=3)
    # green code lines
    for i, ln in enumerate([0.62, 0.85, 0.45, 0.75, 0.55, 0.9, 0.4]):
        ly = my + 10 + i * 9
        d.line([(mx + 10, ly), (mx + 10 + (mw - 24) * ln, ly)],
               fill=(70, 220, 120), width=3)
    # shield with Swiss cross
    sx, sy = x + w - 92, y + 10
    d.polygon([(sx, sy), (sx + 64, sy), (sx + 64, sy + 34), (sx + 32, sy + 66),
               (sx, sy + 34)], fill=(213, 0, 50), outline=(255, 255, 255), width=2)
    d.rectangle([sx + 26, sy + 12, sx + 38, sy + 44], fill=(255, 255, 255))
    d.rectangle([sx + 14, sy + 22, sx + 50, sy + 34], fill=(255, 255, 255))
    # warning triangle
    tx, ty = x + w - 58, y + h - 30
    d.polygon([(tx, ty), (tx + 34, ty), (tx + 17, ty - 26)], fill=(255, 200, 40),
              outline=(180, 130, 10))
    d.text((tx + 17, ty - 9), "!", font=F_BOLD(14), fill=(30, 30, 30), anchor="mm")


# ---------------------------------------------------------------- page layout

def panel(d, x, y, w, h, kicker, kcolor, headline, summary, ill):
    d.rectangle([x, y, x + w, y + h], fill=PANEL_BG, outline=RULE, width=1)
    d.rectangle([x, y, x + w, y + 5], fill=kcolor)
    d.text((x + 10, y + 12), kicker, font=F_BOLD(15), fill=kcolor)
    ix, iy, iw, ih = x + 10, y + 34, w - 20, 72
    ill(d, ix, iy, iw, ih)
    hy = iy + ih + 10
    hy = draw_wrapped(d, x + 10, hy, headline, F_NAME(22), w - 20, 27)
    draw_wrapped(d, x + 10, hy + 4, summary, F_BODY(14), w - 20, 18)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    cx = W // 2

    # masthead
    name = "THE WORLD IN ONE DAY"
    f_name = F_NAME(60)
    d.text((cx, 16), name, font=f_name, fill=NAVY, anchor="ma")
    d.text((cx, 86), "One day's world news — in one picture",
           font=F_SERIF(19), fill=GREY, anchor="ma")
    d.text((cx, 116), "THURSDAY, 26 NOVEMBER 2026", font=F_NAME(40),
           fill=RED, anchor="ma")
    hline(d, 168, MARGIN, W - MARGIN, 3, fill=INK)
    hline(d, 174, MARGIN, W - MARGIN, 1)

    # lead story: Thanksgiving storm
    ly = 186
    d.text((MARGIN, ly), "WEATHER  ·  UNITED STATES", font=F_BOLD(17), fill=NAVY)
    ill_storm(d, MARGIN, ly + 26, W - 2 * MARGIN, 138)
    hy = ly + 26 + 138 + 10
    hy = draw_wrapped(d, MARGIN, hy,
                      "Thanksgiving storm cuts power to 836,000",
                      F_NAME(33), W - 2 * MARGIN, 40)
    draw_wrapped(d, MARGIN, hy + 4,
                 "A nor'easter lashed the US East Coast with 70 mph gusts, "
                 "flooding towns and grounding flights. Macy's 100th parade "
                 "was postponed for the first time ever.",
                 F_BODY(17), W - 2 * MARGIN, 22)

    # 2x2 grid
    gx, gy = MARGIN, 516
    pw, ph = (W - 2 * MARGIN - 16) // 2, 188
    gap = 16
    stories = [
        ("DIPLOMACY  ·  WASHINGTON", NAVY,
         "Trump tells Putin to “pull back”",
         "In a post on Thursday, Trump said he asked Putin to end "
         "military aggression across Europe to speed a Ukraine deal.",
         ill_flags),
        ("CONFLICT  ·  RED SEA", (128, 20, 90),
         "Houthi strikes hit Saudi ports",
         "A projectile struck Jizan port; a drone was shot down near Jeddah "
         "and missiles were intercepted over Riyadh.",
         ill_redsea),
        ("AVIATION  ·  EUROPE", (120, 72, 10),
         "Norse Atlantic grounds all flights",
         "The low-cost long-haul airline suspended every flight and warned "
         "it will file for bankruptcy without urgent funding.",
         ill_plane),
        ("TECH  ·  SWITZERLAND", (0, 90, 90),
         "Five AI-agent attacks hit Switzerland",
         "Three hit critical infrastructure and four succeeded — the first "
         "such cases the country has confirmed.",
         ill_cyber),
    ]
    for i, (kicker, kc, head, summ, ill) in enumerate(stories):
        px = gx + (i % 2) * (pw + gap)
        py = gy + (i // 2) * (ph + 12)
        panel(d, px, py, pw, ph, kicker, kc, head, summ, ill)

    # ALSO TODAY strip
    sy = 916
    hline(d, sy, MARGIN, W - MARGIN, 2, fill=INK)
    draw_wrapped(d, MARGIN, sy + 10,
                 "ALSO TODAY:  Bank of Korea raises its rate to 3.25%, the highest "
                 "since 2024, and lifts next year's growth forecast to 4.1%.",
                 F_BOLD(17), W - 2 * MARGIN, 22)
    # sources
    d.text((MARGIN, 972),
           "Sources: Reuters, AP, CNN, FlightGlobal, Skift, Rigzone, ANI, Swiss BACS.",
           font=F_BODY(13), fill=GREY)

    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img.save(out, "PNG", optimize=True)
    print("wrote", out, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    main()
