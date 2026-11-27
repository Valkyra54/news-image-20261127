#!/usr/bin/env python3
"""THE FRIDAY GAZETTE — front page for 27 November 2026.

Renders a 1024x1024 broadsheet: masthead, three labelled lead banners,
a markets strip, eight illustrated story tiles, a numbered world-map band,
a two-column ALSO list and a sources footer. All facts come from
RESEARCH.md (cutoff ~06:45 UTC Fri 27 Nov 2026); fragile items are labelled,
never stated as plain fact.
"""
import os

from PIL import Image, ImageDraw, ImageFont

W = H = 1024
BASE = os.path.dirname(os.path.abspath(__file__))

PAPER = (247, 243, 232)
INK = (18, 18, 18)
INK_SOFT = (58, 58, 52)
RED = (163, 22, 33)
RED_DARK = (128, 16, 26)
BLUE = (28, 68, 120)
TEAL = (18, 96, 92)
GOLD = (176, 128, 28)
SEA = (214, 226, 232)
LAND = (226, 220, 196)
LAND2 = (214, 206, 178)
RULE = (120, 110, 92)
GREY_BG = (238, 234, 222)
WHITE = (255, 255, 255)

F_SANS = os.path.join(BASE, "fonts", "DejaVuSans.ttf")
F_BOLD = os.path.join(BASE, "fonts", "DejaVuSans-Bold.ttf")
F_SERIF = os.path.join(BASE, "fonts", "DejaVuSerif-Bold.ttf")


def font(path, size):
    return ImageFont.truetype(path, size)


def tw(draw, text, f):
    """Text width in px."""
    return draw.textlength(text, font=f)


def wrap(draw, text, f, max_w):
    """Greedy word wrap; returns list of lines."""
    lines, cur = [], ""
    for word in text.split(" "):
        trial = (cur + " " + word).strip()
        if tw(draw, trial, f) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def para(draw, x, y, text, f, color, max_w, leading=None, spacing=0):
    """Draw wrapped paragraph; returns y after the last line."""
    if leading is None:
        leading = f.size + 3
    for line in wrap(draw, text, f, max_w):
        draw.text((x, y), line, font=f, fill=color)
        y += leading + spacing
    return y


def hline(draw, x0, x1, y, color=RULE, width=1):
    draw.line([(x0, y), (x1, y)], fill=color, width=width)


def chip(draw, x, y, text, f, fg, bg):
    """Small filled label; returns width used."""
    pad_x, pad_y = 6, 3
    w = int(tw(draw, text, f)) + pad_x * 2
    h = f.size + pad_y * 2
    draw.rounded_rectangle([x, y, x + w, y + h], radius=3, fill=bg)
    draw.text((x + pad_x, y + pad_y - 1), text, font=f, fill=fg)
    return w


def stamp(draw, x, y, text, f, fg=RED):
    """Red outline stamp for unverified claims."""
    pad_x, pad_y = 6, 3
    w = int(tw(draw, text, f)) + pad_x * 2
    h = f.size + pad_y * 2
    draw.rounded_rectangle([x, y, x + w, y + h], radius=3,
                           outline=RED, width=2)
    draw.text((x + pad_x, y + pad_y - 1), text, font=f, fill=fg)
    return w


def bar(draw, x, y, w, h, frac, color, bg=(214, 208, 188), outline=None):
    draw.rectangle([x, y, x + w, y + h], fill=bg)
    draw.rectangle([x, y, x + max(2, int(w * frac)), y + h], fill=color)
    if outline:
        draw.rectangle([x, y, x + w, y + h], outline=outline, width=1)


def sky_gradient(img, box, top, bottom):
    """Vertical gradient inside box."""
    x0, y0, x1, y1 = box
    for yy in range(y0, y1):
        t = (yy - y0) / max(1, (y1 - y0))
        c = tuple(int(top[i] + (bottom[i] - top[i]) * t) for i in range(3))
        img.paste(c, (x0, yy, x1, yy + 1))

def masthead(draw):
    f_name = font(F_SERIF, 46)
    f_date = font(F_BOLD, 15)
    name = "THE FRIDAY GAZETTE"
    nw = tw(draw, name, f_name)
    draw.text(((W - nw) / 2, 6), name, font=f_name, fill=INK)
    hline(draw, 12, W - 12, 62, color=INK, width=2)
    date = "FRIDAY 27 NOVEMBER 2026  —  40 STORIES  •  5 CONTINENTS"
    dw = tw(draw, date, f_date)
    draw.text(((W - dw) / 2, 66), date, font=f_date, fill=RED_DARK)
    hline(draw, 12, W - 12, 88, color=INK, width=2)


def lead1(draw, img):
    """Gulf War, Day 273 — full-width banner, y 96..212."""
    x0, y0, x1, y1 = 12, 96, W - 12, 212
    draw.rectangle([x0, y0, x1, y1], fill=(30, 34, 44))
    # --- left: day counter + headline ---
    f_k = font(F_BOLD, 12)
    f_big = font(F_BOLD, 44)
    f_h = font(F_BOLD, 21)
    f_b = font(F_SANS, 12)
    chip(draw, x0 + 10, y0 + 8, "LEAD  •  GULF WAR", f_k, WHITE, RED)
    draw.text((x0 + 10, y0 + 30), "DAY 273", font=f_big, fill=(240, 196, 90))
    w273 = tw(draw, "DAY 273", f_big)
    draw.text((x0 + 10 + w273 + 16, y0 + 50), "war began 28 Feb 2026",
              font=font(F_SANS, 10), fill=(200, 205, 215))
    draw.text((x0 + 10, y0 + 78), "TRUMP: “VICTORY AT HAND”",
              font=f_h, fill=WHITE)
    draw.text((x0 + 10, y0 + 100), "Pickaxe Mountain named as target — "
              "if strikes go on.", font=font(F_SANS, 11),
              fill=(205, 210, 220))
    # --- middle: strait scene, tanker + mine + IRGC claim ---
    mx0, my0, mx1, my1 = 372, y0 + 8, 660, y1 - 8
    sky_gradient(img, (mx0, my0, mx1, my1), (52, 84, 112), (24, 40, 58))
    draw.rectangle([mx0, my0, mx1, my1], outline=(120, 140, 160), width=1)
    # sea lane
    draw.polygon([(mx0, my1 - 34), (mx1, my1 - 22), (mx1, my1),
                  (mx0, my1)], fill=(16, 52, 78))
    # tanker silhouette
    draw.rectangle([mx0 + 52, my1 - 52, mx0 + 196, my1 - 36], fill=(30, 30, 34))
    draw.rectangle([mx0 + 150, my1 - 66, mx0 + 178, my1 - 52],
                   fill=(30, 30, 34))
    draw.rectangle([mx0 + 60, my1 - 60, mx0 + 64, my1 - 52], fill=(200, 60, 50))
    # mine (spiked circle) + dashed claim line
    cx, cy = mx0 + 240, my1 - 44
    draw.ellipse([cx - 7, cy - 7, cx + 7, cy + 7], fill=(240, 196, 90))
    for dx, dy in [(0, -11), (0, 11), (-11, 0), (11, 0),
                   (-8, -8), (8, -8), (-8, 8), (8, 8)]:
        draw.line([(cx, cy), (cx + dx, cy + dy)], fill=(240, 196, 90), width=2)
    draw.line([(mx0 + 196, my1 - 44), (cx - 10, cy)], fill=(240, 196, 90),
              width=1)
    draw.text((mx0 + 8, my0 + 6), "STRAIT OF HORMUZ", font=f_k,
              fill=(200, 210, 220))
    stamp(draw, mx0 + 8, my0 + 26, "IRGC CLAIMS: 2 TANKERS MINED",
          font(F_BOLD, 10), fg=WHITE)
    draw.text((mx0 + 8, my1 - 20), "claim unconfirmed — UKMTO: “unknown "
              "projectile”", font=font(F_SANS, 9), fill=(180, 190, 200))
    # --- right: blockade numbers ---
    rx = 676
    draw.text((rx, y0 + 10), "BLOCKADE, 7-DAY AVG", font=f_k, fill=(240, 196, 90))
    draw.text((rx, y0 + 28), "3%", font=font(F_BOLD, 30), fill=WHITE)
    draw.text((rx + 62, y0 + 40), "of pre-war transits", font=f_b,
              fill=(205, 210, 220))
    draw.text((rx, y0 + 62), "tankers: 1%  •  2.7 of 97 ships/day",
              font=f_b, fill=(205, 210, 220))
    hline(draw, rx, x1 - 10, y0 + 84, color=(90, 100, 115), width=1)
    para(draw, rx, y0 + 90, "USS Portland: 150+ days at sea. BIMCO: "
         "Mideast tanker exports at 75% of pre-war via Gulf of Oman transfers.",
         font(F_SANS, 11), (205, 210, 220), x1 - 10 - rx, leading=14)


def lead2(draw):
    """New Zealand — left half, y 220..336."""
    x0, y0, x1, y1 = 12, 220, 500, 336
    draw.rectangle([x0, y0, x1, y1], fill=GREY_BG)
    draw.rectangle([x0, y0, x1, y1], outline=RULE, width=1)
    f_k = font(F_BOLD, 12)
    f_h = font(F_BOLD, 19)
    f_b = font(F_SANS, 12)
    chip(draw, x0 + 10, y0 + 8, "LEAD  •  NEW ZEALAND", f_k, WHITE, TEAL)
    draw.text((x0 + 10, y0 + 32), "ONE SEAT SHORT", font=f_h, fill=INK)
    draw.text((x0 + 10, y0 + 56), "Final count: coalition 65 of 130 — "
              "majority needs 66.", font=f_b, fill=INK_SOFT)
    # seat bar: 130 seats, coalition 65, threshold line at 66
    bx, by, bw, bh = x0 + 10, y0 + 78, 300, 14
    bar(draw, bx, by, bw, bh, 65 / 130, TEAL)
    tx = bx + int(bw * 66 / 130)
    draw.line([(tx, by - 3), (tx, by + bh + 3)], fill=RED, width=2)
    draw.text((tx + 4, by - 1), "66", font=font(F_BOLD, 11), fill=RED)
    draw.text((bx, by + 18), "65 seats", font=font(F_BOLD, 11), fill=TEAL)
    # kingmaker box
    kx = 330
    draw.rectangle([kx, y0 + 66, x1 - 10, y1 - 8], fill=(255, 250, 225),
                   outline=GOLD, width=1)
    draw.text((kx + 8, y0 + 70), "KINGMAKER", font=font(F_BOLD, 10),
              fill=(140, 100, 10))
    draw.text((kx + 8, y0 + 83), "Opportunity: 7 seats",
              font=font(F_BOLD, 11), fill=INK)
    draw.text((kx + 8, y0 + 96), "Wong, 38 — talks to National",
              font=font(F_SANS, 10), fill=INK_SOFT)


def lead3(draw):
    """Ukraine — right half, y 220..336."""
    x0, y0, x1, y1 = 524, 220, W - 12, 336
    draw.rectangle([x0, y0, x1, y1], fill=GREY_BG)
    draw.rectangle([x0, y0, x1, y1], outline=RULE, width=1)
    f_k = font(F_BOLD, 12)
    f_h = font(F_BOLD, 19)
    f_b = font(F_SANS, 12)
    chip(draw, x0 + 10, y0 + 8, "LEAD  •  UKRAINE", f_k, WHITE, BLUE)
    draw.text((x0 + 10, y0 + 32), "SECOND NIGHT BLITZ", font=f_h, fill=INK)
    draw.text((x0 + 10, y0 + 56), "Verified, night of 25–26 Nov:",
              font=f_b, fill=INK_SOFT)
    draw.text((x0 + 10, y0 + 74), "113 drones launched (76 jet-powered) "
              "— 87 shot down", font=f_b, fill=INK)
    bar(draw, x0 + 10, y0 + 92, 260, 10, 87 / 113, BLUE)
    stamp(draw, x0 + 300, y0 + 88, "155 DRONES CLAIMED — UNCONFIRMED",
          font(F_BOLD, 8))
    draw.text((x0 + 10, y1 - 18), "Zelenskyy warns of a new mass strike.",
              font=font(F_SANS, 11), fill=INK_SOFT)


def markets(draw):
    """Markets strip, y 344..392 — two compact lines."""
    x0, y0, x1, y1 = 12, 344, W - 12, 392
    draw.rectangle([x0, y0, x1, y1], fill=(18, 24, 34))
    f_k = font(F_BOLD, 11)
    f_b = font(F_SANS, 12)
    draw.text((x0 + 10, y0 + 6), "MARKETS", font=f_k, fill=(240, 196, 90))
    line1 = ("EUROPE THU CLOSE:  DAX +2.08% 25,215.52   •   FTSE +1.75% "
             "10,609.30   •   CAC +1.61% 8,108.74      ASIA FRI:  NIKKEI "
             "+1.9%   •   KOSPI +3.9%")
    draw.text((x0 + 96, y0 + 5), line1, font=f_b, fill=WHITE)
    line2 = ("US FUTURES: S&P +1.6% • NASDAQ +2.4% (short session, 18:00 "
             "UTC; Thu closed — Thanksgiving) | GOLD $3,567 • FRI "
             "$3,565–3,625 | BRENT $96.57 | BITCOIN ~$60.7–61.2K")
    draw.text((x0 + 10, y0 + 25), line2, font=font(F_SANS, 11),
              fill=(210, 214, 222))

def tile_frame(draw, x, y, w, h, num, source):
    draw.rectangle([x, y, x + w, y + h], fill=WHITE)
    draw.rectangle([x, y, x + w, y + h], outline=RULE, width=1)
    f_n = font(F_BOLD, 11)
    draw.text((x + 8, y + h - 18), str(num), font=f_n, fill=RED_DARK)
    sw = tw(draw, source, font(F_SANS, 9))
    draw.text((x + w - sw - 8, y + h - 17), source, font=font(F_SANS, 9),
              fill=(120, 112, 96))


def tile_text(draw, x, y, w, headline, body):
    f_h = font(F_BOLD, 14)
    f_b = font(F_SANS, 11)
    yy = para(draw, x + 8, y, headline, f_h, INK, w - 16, leading=16)
    para(draw, x + 8, yy + 2, body, f_b, INK_SOFT, w - 16, leading=13)


def tiles(draw, img):
    """Eight illustrated tiles, 2 rows x 4 cols, y 400..724."""
    tw_, th = 244, 158
    xs = [12, 264, 516, 768]
    ys = [400, 566]

    # --- T1 Gaza: ruined skyline, broken towers + rubble + dust ---
    x, y = xs[0], ys[0]
    tile_frame(draw, x, y, tw_, th, "4", "AL JAZEERA")
    sky_gradient(img, (x + 1, y + 1, x + tw_ - 1, y + 66),
                 (122, 108, 92), (196, 180, 152))
    # far collapsed stub
    draw.polygon([(x + 150, y + 66), (x + 150, y + 46), (x + 162, y + 40),
                  (x + 172, y + 46), (x + 186, y + 42), (x + 200, y + 48),
                  (x + 200, y + 66)], fill=(88, 80, 70))
    # left block, broken top
    draw.polygon([(x + 12, y + 66), (x + 12, y + 32), (x + 24, y + 26),
                  (x + 34, y + 32), (x + 46, y + 28), (x + 52, y + 34),
                  (x + 52, y + 66)], fill=(46, 42, 38))
    # leaning tower, cracked mid, jagged top
    draw.polygon([(x + 60, y + 66), (x + 64, y + 20), (x + 74, y + 14),
                  (x + 80, y + 20), (x + 88, y + 16), (x + 96, y + 24),
                  (x + 94, y + 66)], fill=(36, 32, 30))
    # dark blast hole in the tower + hanging slab
    draw.rectangle([x + 70, y + 34, x + 82, y + 48], fill=(16, 14, 12))
    draw.polygon([(x + 82, y + 48), (x + 94, y + 52), (x + 90, y + 58),
                  (x + 80, y + 54)], fill=(58, 52, 46))
    # mid-right block with sheared top
    draw.polygon([(x + 102, y + 66), (x + 102, y + 30), (x + 116, y + 24),
                  (x + 128, y + 30), (x + 140, y + 26), (x + 142, y + 66)],
                 fill=(58, 52, 46))
    # thin leaning minaret, top snapped
    draw.polygon([(x + 208, y + 66), (x + 212, y + 22), (x + 218, y + 18),
                  (x + 220, y + 26), (x + 218, y + 66)], fill=(40, 36, 32))
    # dust haze hugging the bases (flat, low — buildings stay visible)
    draw.ellipse([x + 30, y + 56, x + 150, y + 66], fill=(200, 186, 158))
    draw.ellipse([x + 120, y + 58, x + 232, y + 66], fill=(192, 178, 150))
    # rubble at the base
    for rx, rw, rh in [(14, 18, 9), (40, 14, 7), (94, 20, 10), (144, 16, 8),
                       (186, 18, 9), (212, 14, 7)]:
        draw.polygon([(x + rx, y + 66), (x + rx + rw // 2, y + 66 - rh),
                      (x + rx + rw, y + 66)], fill=(110, 100, 86))
    draw.line([(x + 8, y + 66), (x + tw_ - 8, y + 66)], fill=(120, 110, 96),
              width=1)
    tile_text(draw, x, y + 72, tw_, "19 KILLED IN 48 HOURS",
              "1,705 dead since the ceasefire; 74,772 since Oct 2023.")

    # --- T2 Sudan: desert road + sun ---
    x, y = xs[1], ys[0]
    tile_frame(draw, x, y, tw_, th, "5", "AL JAZEERA")
    sky_gradient(img, (x + 1, y + 1, x + tw_ - 1, y + 66),
                 (238, 196, 130), (214, 150, 84))
    draw.ellipse([x + 190, y + 10, x + 222, y + 42], fill=(250, 220, 150))
    draw.polygon([(x + 1, y + 66), (x + 90, y + 40), (x + 170, y + 66)],
                 fill=(180, 130, 70))
    draw.polygon([(x + 120, y + 66), (x + 190, y + 46), (x + tw_ - 1, y + 66)],
                 fill=(160, 112, 58))
    draw.line([(x + 30, y + 66), (x + 120, y + 44)], fill=(90, 60, 30),
              width=3)
    tile_text(draw, x, y + 72, tw_, "ARMY TAKES AL-MAZROUB",
              "RSF's biggest North Kordofan stronghold falls; RSF drone "
              "strike kills 20+ civilians.")

    # --- T3 Macy's: balloon over rooftops ---
    x, y = xs[2], ys[0]
    tile_frame(draw, x, y, tw_, th, "10", "WSJ")
    sky_gradient(img, (x + 1, y + 1, x + tw_ - 1, y + 66),
                 (168, 200, 224), (220, 228, 232))
    draw.polygon([(x + 1, y + 66), (x + 1, y + 52), (x + 60, y + 52),
                  (x + 60, y + 58), (x + 120, y + 58), (x + 120, y + 50),
                  (x + 180, y + 50), (x + 180, y + 58), (x + tw_ - 1, y + 58),
                  (x + tw_ - 1, y + 66)], fill=(96, 88, 84))
    draw.ellipse([x + 88, y + 8, x + 156, y + 52], fill=(196, 40, 48))
    draw.ellipse([x + 104, y + 16, x + 140, y + 44], fill=(216, 70, 76))
    draw.line([(x + 104, y + 52), (x + 96, y + 62)], fill=(60, 60, 60),
              width=1)
    draw.line([(x + 140, y + 52), (x + 148, y + 62)], fill=(60, 60, 60),
              width=1)
    tile_text(draw, x, y + 72, tw_, "PARADE RETURNS TOMORROW",
              "Sat 28 Nov, 08:30 ET — first delay in 100 years. "
              "Nor'easter aftermath.")

    # --- T4 NFL: field stripes + ball ---
    x, y = xs[3], ys[0]
    tile_frame(draw, x, y, tw_, th, "15", "REUTERS")
    for i in range(6):
        c = (34, 110, 60) if i % 2 == 0 else (44, 128, 72)
        draw.rectangle([x + 1 + i * 40, y + 1, x + 41 + i * 40, y + 66],
                       fill=c)
    draw.ellipse([x + 96, y + 18, x + 148, y + 48], fill=(122, 72, 32))
    draw.ellipse([x + 98, y + 20, x + 146, y + 46], fill=(146, 90, 42))
    draw.line([(x + 108, y + 33), (x + 136, y + 33)], fill=WHITE, width=2)
    for lx in (110, 118, 126, 134):
        draw.line([(lx, y + 28), (lx, y + 38)], fill=WHITE, width=1)
    tile_text(draw, x, y + 72, tw_, "THREE WALK-OFFS, ONE DAY",
              "Bears 39–35 • Eagles 39–38 • Bills 13–10. First in NFL "
              "history.")

    # --- T5 Spain: ballot box + split polls ---
    x, y = xs[0], ys[1]
    tile_frame(draw, x, y, tw_, th, "13", "40dB / CIS")
    draw.rectangle([x + 1, y + 1, x + tw_ - 1, y + 66], fill=(250, 244, 224))
    draw.rectangle([x + 88, y + 30, x + 156, y + 62], fill=(150, 40, 40))
    draw.rectangle([x + 108, y + 16, x + 136, y + 30], fill=(250, 244, 224),
                   outline=(150, 40, 40), width=2)
    draw.rectangle([x + 16, y + 12, x + 70, y + 26], fill=(232, 226, 206))
    draw.text((x + 20, y + 14), "VOTA", font=font(F_BOLD, 10), fill=INK)
    draw.text((x + 170, y + 14), "SUN 29 NOV", font=font(F_BOLD, 11),
              fill=RED_DARK)
    draw.text((x + 170, y + 30), "09:00–20:00", font=font(F_SANS, 10),
              fill=INK_SOFT)
    tile_text(draw, x, y + 72, tw_, "SPAIN VOTES SUNDAY",
              "Polls split: 40dB PP 31.8% vs PSOE 30.9%; state CIS PSOE "
              "34.4% vs PP 24.7%.")

    # --- T6 F1: side-profile formula car — wings, halo, open wheels ---
    x, y = xs[1], ys[1]
    tile_frame(draw, x, y, tw_, th, "18", "FORMULA1.COM")
    sky_gradient(img, (x + 1, y + 1, x + tw_ - 1, y + 66),
                 (30, 34, 44), (70, 78, 92))
    draw.rectangle([x + 1, y + 46, x + tw_ - 1, y + 66], fill=(52, 52, 56))
    draw.line([(x + 1, y + 56), (x + tw_ - 1, y + 56)], fill=(240, 200, 60),
              width=2)
    # rear wing: endplate + plane
    draw.rectangle([x + 48, y + 22, x + 55, y + 42], fill=(140, 20, 28))
    draw.rectangle([x + 42, y + 22, x + 62, y + 26], fill=(196, 30, 40))
    # low long body: nose right, engine cover left
    draw.polygon([(x + 55, y + 48), (x + 55, y + 38), (x + 96, y + 34),
                  (x + 118, y + 30), (x + 148, y + 32), (x + 172, y + 36),
                  (x + 196, y + 40), (x + 206, y + 44), (x + 202, y + 48)],
                 fill=(196, 30, 40))
    # white stripe along the body
    draw.line([(x + 58, y + 42), (x + 198, y + 44)], fill=WHITE, width=2)
    # cockpit opening + driver helmet
    draw.ellipse([x + 122, y + 30, x + 142, y + 38], fill=(20, 20, 22))
    draw.ellipse([x + 128, y + 28, x + 138, y + 38], fill=(250, 210, 90))
    # halo arch over the cockpit
    draw.arc([x + 118, y + 22, x + 148, y + 40], start=180, end=360,
             fill=(20, 20, 22), width=3)
    # front wing plane at the nose
    draw.rectangle([x + 198, y + 44, x + 224, y + 48], fill=(140, 20, 28))
    draw.rectangle([x + 202, y + 48, x + 222, y + 50], fill=(196, 30, 40))
    # open wheels with hubs, sitting on the track line
    for wx in (82, 172):
        draw.ellipse([x + wx - 11, y + 34, x + wx + 11, y + 56],
                     fill=(16, 16, 18))
        draw.ellipse([x + wx - 4, y + 41, x + wx + 4, y + 49],
                     fill=(150, 150, 155))
    draw.text((x + 96, y + 8), "LUSAIL", font=font(F_BOLD, 12), fill=WHITE)
    tile_text(draw, x, y + 72, tw_, "F1 QATAR — RACE SUNDAY",
              "Champion decided: Antonelli 402. Verstappen chases P2 (304). "
              "57 laps.")

    # --- T7 Nvidia: rising chart ---
    x, y = xs[2], ys[1]
    tile_frame(draw, x, y, tw_, th, "9", "CNN / FOOL")
    draw.rectangle([x + 1, y + 1, x + tw_ - 1, y + 66], fill=(238, 242, 236))
    for gy in (16, 30, 44, 58):
        draw.line([(x + 8, y + gy), (x + tw_ - 8, y + gy)],
                  fill=(210, 214, 206), width=1)
    pts = [(x + 12, y + 56), (x + 60, y + 52), (x + 108, y + 54),
           (x + 150, y + 40), (x + 196, y + 14), (x + 232, y + 12)]
    draw.line(pts, fill=(24, 140, 70), width=3)
    draw.ellipse([x + 226, y + 6, x + 238, y + 18], fill=(24, 140, 70))
    draw.text((x + 12, y + 8), "+31%", font=font(F_BOLD, 16), fill=(24, 140, 70))
    tile_text(draw, x, y + 72, tw_, "HUANG BACK — STOCK +31% MONDAY",
              "Reinstated Mon 23 Nov; $165.05. Wed close −3.9% to $149.30.")

    # --- T8 Bogor: mine pit ---
    x, y = xs[3], ys[1]
    tile_frame(draw, x, y, tw_, th, "11", "DETIKJABAR")
    sky_gradient(img, (x + 1, y + 1, x + tw_ - 1, y + 66),
                 (140, 168, 150), (190, 200, 180))
    draw.polygon([(x + 30, y + 66), (x + 70, y + 22), (x + 174, y + 22),
                  (x + 214, y + 66)], fill=(96, 78, 58))
    draw.polygon([(x + 86, y + 66), (x + 104, y + 38), (x + 140, y + 38),
                  (x + 158, y + 66)], fill=(52, 66, 74))
    draw.rectangle([x + 108, y + 44, x + 136, y + 66], fill=(30, 44, 52))
    draw.text((x + 12, y + 8), "PONKOR • NANGGUNG", font=font(F_BOLD, 10),
              fill=(40, 40, 36))
    tile_text(draw, x, y + 72, tw_, "13 IDENTIFIED, 13 STILL MISSING",
              "Bogor mine flood, Mon 23 Nov. Search goes on Friday.")

# --- world map -------------------------------------------------------------
CONTINENTS = {
    "NAM": [(-168, 66), (-140, 70), (-125, 72), (-110, 73), (-95, 80),
            (-85, 76), (-80, 73), (-75, 72), (-65, 60), (-55, 52),
            (-60, 47), (-70, 42), (-75, 35), (-80, 26), (-85, 20),
            (-90, 15), (-95, 16), (-100, 20), (-105, 23), (-110, 25),
            (-115, 30), (-120, 34), (-125, 40), (-125, 49), (-135, 58),
            (-150, 60), (-165, 60)],
    "SAM": [(-80, 10), (-75, 5), (-70, 0), (-75, -10), (-80, -20),
            (-75, -35), (-70, -50), (-65, -55), (-60, -40), (-55, -30),
            (-50, -20), (-40, -10), (-35, -5), (-45, 0), (-55, 5),
            (-65, 10), (-75, 10)],
    "EUR": [(-10, 36), (-5, 44), (-2, 48), (0, 51), (5, 55), (8, 58),
            (10, 60), (18, 62), (25, 65), (30, 70), (35, 68), (40, 60),
            (35, 55), (30, 50), (28, 45), (23, 40), (20, 38), (15, 38),
            (10, 37), (5, 38), (0, 40), (-5, 36), (-9, 38)],
    "AFR": [(-17, 15), (-10, 30), (0, 35), (10, 37), (20, 32), (30, 31),
            (35, 28), (40, 15), (45, 11), (50, 10), (45, 0), (40, -10),
            (35, -20), (30, -30), (25, -35), (18, -35), (12, -25),
            (10, -15), (8, -5), (5, 5), (-5, 5), (-10, 7), (-15, 12)],
    "ASI": [(40, 70), (60, 72), (80, 73), (100, 76), (120, 73), (140, 72),
            (160, 70), (170, 66), (175, 62), (160, 58), (155, 52),
            (150, 45), (140, 40), (135, 35), (130, 33), (127, 30),
            (122, 28), (120, 22), (115, 20), (110, 15), (105, 10),
            (100, 8), (95, 10), (90, 15), (85, 20), (80, 15), (75, 10),
            (72, 20), (65, 25), (60, 25), (55, 28), (50, 30), (45, 30),
            (42, 35), (40, 40), (38, 45), (40, 55), (45, 65)],
    "AUS": [(113, -22), (114, -30), (115, -35), (120, -34), (125, -33),
            (130, -32), (135, -35), (140, -38), (145, -38), (150, -37),
            (153, -30), (150, -22), (146, -19), (142, -15), (140, -12),
            (135, -12), (132, -11), (130, -13), (126, -14), (122, -17),
            (118, -20)],
    "NZ": [(167, -41), (172, -41), (175, -38), (178, -37), (174, -40)],
}

REGION_COLORS = {
    "Asia / Mideast": RED,
    "Europe": BLUE,
    "Africa": TEAL,
    "Americas": (150, 110, 20),
    "Oceania": (110, 60, 130),
}

# (story number, region, lon, lat, dx, dy) — dx/dy nudge the pin so close
# neighbours do not overlap; a leader line joins pin to true spot.
PINS = [
    (1, "Asia / Mideast", 56.0, 26.5, 0, 0),
    (2, "Oceania", 174.8, -41.3, 0, 0),
    (3, "Europe", 30.5, 50.4, 0, 0),
    (4, "Asia / Mideast", 34.5, 31.5, 0, 0),
    (5, "Africa", 30.3, 13.8, 0, 0),
    (10, "Americas", -74.0, 40.7, 0, 0),
    (11, "Asia / Mideast", 106.8, -6.6, 0, 0),
    (12, "Oceania", 172.6, -43.5, 26, 12),
    (13, "Europe", -3.7, 40.4, 0, 0),
    (14, "Europe", -0.1, 51.5, 14, -8),
    (15, "Americas", -83.0, 42.3, -20, -12),
    (18, "Asia / Mideast", 51.5, 25.4, 18, 10),
    (19, "Asia / Mideast", 42.6, 16.9, 0, 0),
    (20, "Europe", 24.1, 56.9, 16, -10),
    (23, "Africa", 13.0, 32.5, 0, 0),
    (25, "Asia / Mideast", 116.0, 39.9, 0, 0),
    (27, "Americas", -117.3, 32.8, 0, 0),
    (28, "Americas", -80.2, 25.8, 0, 0),
    (29, "Americas", -72.8, 19.4, 0, 0),
    (30, "Africa", -13.7, 9.5, 0, 0),
    (31, "Africa", 15.3, -4.3, 0, 0),
    (40, "Asia / Mideast", 51.9, 33.5, -4, -18),
]


def project(lon, lat, x0, y0, w, h):
    px = x0 + (lon + 170.0) / 360.0 * w
    py = y0 + (85.0 - lat) / 145.0 * h
    return px, py


def map_band(draw):
    """World map left, ALSO list right, y 732..976."""
    f_h = font(F_BOLD, 13)
    draw.text((12, 734), "WHERE IT HAPPENED", font=f_h, fill=INK)
    # legend, right of the map title
    lx = 210
    f_l = font(F_SANS, 9)
    for name, color in REGION_COLORS.items():
        draw.ellipse([lx, 738, lx + 8, 746], fill=color)
        draw.text((lx + 11, 736), name, font=f_l, fill=INK_SOFT)
        lx += 11 + int(tw(draw, name, f_l)) + 12
    # map plot
    mx0, my0, mw, mh = 20, 758, 512, 210
    draw.rectangle([12, 754, 540, 972], fill=SEA)
    draw.rectangle([12, 754, 540, 972], outline=RULE, width=1)
    for pts in CONTINENTS.values():
        xy = [project(lon, lat, mx0, my0, mw, mh) for lon, lat in pts]
        draw.polygon(xy, fill=LAND, outline=(170, 160, 130))
    f_p = font(F_BOLD, 9)
    for num, region, lon, lat, dx, dy in PINS:
        px, py = project(lon, lat, mx0, my0, mw, mh)
        cx, cy = px + dx, py + dy
        if dx or dy:
            draw.line([(px, py), (cx, cy)], fill=(90, 85, 75), width=1)
        color = REGION_COLORS[region]
        draw.ellipse([cx - 9, cy - 9, cx + 9, cy + 9], fill=color,
                     outline=WHITE, width=1)
        s = str(num)
        draw.text((cx - tw(draw, s, f_p) / 2, cy - 6), s, font=f_p,
                  fill=WHITE)


ALSO = [
    ("12", "Cricket: NZ 246/5, Day 1, Christchurch"),
    ("14", "Mandelson papers: 32 new documents"),
    ("19", "Jazan refinery: Houthi attack halts ops"),
    ("20", "Latvia/Leningrad: drone incursions Fri"),
    ("21", "F-16 package: US approves $621.9M"),
    ("22", "Trump urges Putin to \u201cpull back\u201d"),
    ("23", "Naval drones hit Russian ships [Mon]"),
    ("24", "Laser \u201cBlysk\u201d: first jet-drone kill [Wed]"),
    ("25", "Shenzhou-24: first Pakistani in orbit [Wed]"),
    ("26", "Hera photos: new DART impact images [Tue]"),
    ("27", "King Tides: La Jolla record 8.11 ft [Wed]"),
    ("28", "FedEx Miami: runway overrun [Wed]"),
    ("29", "Haiti: market attack in Bonga, 10 dead [Wed]"),
    ("30", "Guinea: clean-up under way in Conakry [Wed]"),
    ("31", "DR Congo summons Uganda envoy"),
    ("32", "Poundland in administration; shops open [Wed]"),
    ("33", "Huawei guilty on 10 of 12 counts [Tue]"),
    ("34", "COP31 collapsed; blame game continues"),
    ("35", "OPEC+ meets Sun; Iraq quota question"),
    ("36", "Black Friday: stores open; data not out"),
    ("37", "USS Portland: 150+ days at sea"),
    ("39", "Gaza: 6,405 ceasefire violations [Tue]"),
    ("40", "Pickaxe Mountain: the target Trump named"),
]


def also_list(draw):
    f_h = font(F_BOLD, 13)
    f_n = font(F_BOLD, 9)
    f_t = font(F_SANS, 9)
    draw.text((552, 734), "ALSO — IN BRIEF", font=f_h, fill=INK)
    draw.text((W - 12, 734), "23 MORE STORIES", font=f_h, fill=RED_DARK,
              anchor="ra")
    col_w = 224
    for i, (num, text) in enumerate(ALSO):
        col = 0 if i < 12 else 1
        row = i % 12
        x = 552 + col * (col_w + 12)
        y = 758 + row * 17
        draw.text((x, y), num + ".", font=f_n, fill=RED_DARK)
        draw.text((x + 20, y), text, font=f_t, fill=INK)


FOOTER_SOURCES = ("Sources: Reuters — BBC — AP — Al Jazeera — CNA — "
                  "Bloomberg — The Times — The Guardian — PA — Cricinfo — "
                  "Formula1.com — Field Level Media — detikJabar — TBS — "
                  "NY Post — Breitbart — Iran International — ClashReport — "
                  "Warsignal — iransitrep — BIMCO — 40dB / El Pais — CIS — "
                  "Hindu BusinessLine — ATFX — IC Markets — FinCo — Daily "
                  "Talk — Speedcafe — Sudan Doctors Network — IOM — UNHCR — "
                  "UNRWA — Gaza Health Ministry — Carmine Sky — Fool — CNN "
                  "— NWS — AccuWeather — WSJ. All stories verified 27 Nov "
                  "2026; claims marked as claims.")


def footer(draw):
    hline(draw, 12, W - 12, 982, color=RULE, width=1)
    f_f = font(F_SANS, 8)
    yy = para(draw, 12, 988, FOOTER_SOURCES, f_f, (90, 85, 75), W - 24,
              leading=10)
    return yy


def main():
    img = Image.new("RGB", (W, H), PAPER)
    draw = ImageDraw.Draw(img)
    masthead(draw)
    lead1(draw, img)
    lead2(draw)
    lead3(draw)
    markets(draw)
    tiles(draw, img)
    map_band(draw)
    also_list(draw)
    footer(draw)
    out = os.path.join(BASE, "entry.png")
    img.save(out, optimize=True)
    size = os.path.getsize(out)
    import hashlib
    sha = hashlib.sha256(open(out, "rb").read()).hexdigest()
    print("entry.png", size, "bytes, sha256", sha)
    assert img.size == (1024, 1024)
    assert size <= 1024 * 1024, "over 1 MiB"


if __name__ == "__main__":
    main()
