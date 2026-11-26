#!/usr/bin/env python3
"""Draw the 26 November 2026 world-news front page (1024x1024 PNG).

Written from scratch for the make.fun news-image-20261126 bounty.
Only the verified facts listed in the story data below are used.
Run: python3 draw_frontpage.py  ->  writes entry.png next to this file.
"""

import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "entry.png")

W, H = 1024, 1024
PAPER = (248, 243, 230)
INK = (26, 26, 26)
NAVY = (31, 58, 95)
RED = (176, 42, 30)
OCHRE = (196, 138, 44)
GREY = (90, 90, 86)
LIGHT_LINE = (180, 172, 150)
SKY = (214, 228, 238)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"
SERIF_B = os.path.join(FONT_DIR, "DejaVuSerif-Bold.ttf")
SANS_B = os.path.join(FONT_DIR, "DejaVuSans-Bold.ttf")
SANS = os.path.join(FONT_DIR, "DejaVuSans.ttf")
SERIF = os.path.join(FONT_DIR, "DejaVuSerif.ttf")


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap returning a list of lines that fit max_w."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def text_block(draw, x, y, lines, fnt, fill, leading):
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def rule(draw, x0, x1, y, fill=INK, width=2):
    draw.line([(x0, y), (x1, y)], fill=fill, width=width)


def draw_plane_icon(d, x, y, s):
    d.rectangle([x, y, x + s, y + s], fill=(226, 232, 240), outline=NAVY, width=2)
    # simple jet silhouette
    d.polygon([(x + 12, y + 48), (x + 62, y + 30), (x + 66, y + 34),
               (x + 40, y + 52), (x + 52, y + 58), (x + 46, y + 62),
               (x + 30, y + 58), (x + 16, y + 56)], fill=NAVY)
    # explosion starburst
    cx, cy = x + 58, y + 18
    for dx, dy in [(0, -9), (6, -6), (9, 0), (6, 6), (0, 9),
                   (-6, 6), (-9, 0), (-6, -6)]:
        d.line([(cx, cy), (cx + dx, cy + dy)], fill=RED, width=3)
    d.ellipse([cx - 4, cy - 4, cx + 4, cy + 4], fill=RED)


def draw_rocket_icon(d, x, y, s):
    d.rectangle([x, y, x + s, y + s], fill=(238, 226, 214), outline=NAVY, width=2)
    d.polygon([(x + 39, y + 12), (x + 50, y + 38), (x + 28, y + 38)], fill=RED)
    d.rectangle([x + 31, y + 38, x + 47, y + 54], fill=NAVY)
    d.polygon([(x + 31, y + 54), (x + 22, y + 62), (x + 31, y + 58)], fill=NAVY)
    d.polygon([(x + 47, y + 54), (x + 56, y + 62), (x + 47, y + 58)], fill=NAVY)
    d.polygon([(x + 39, y + 54), (x + 45, y + 66), (x + 39, y + 72),
               (x + 33, y + 66)], fill=(232, 120, 30))


def draw_flame_icon(d, x, y, s):
    d.rectangle([x, y, x + s, y + s], fill=(240, 226, 210), outline=NAVY, width=2)
    # tanker truck
    d.rectangle([x + 10, y + 46, x + 52, y + 62], fill=(120, 120, 118))
    d.rectangle([x + 54, y + 50, x + 66, y + 62], fill=NAVY)
    d.ellipse([x + 16, y + 60, x + 24, y + 68], fill=INK)
    d.ellipse([x + 56, y + 60, x + 64, y + 68], fill=INK)
    # flame
    d.polygon([(x + 39, y + 10), (x + 52, y + 30), (x + 46, y + 44),
               (x + 32, y + 44), (x + 26, y + 30)], fill=(232, 110, 20))
    d.polygon([(x + 39, y + 26), (x + 46, y + 36), (x + 39, y + 44),
               (x + 32, y + 36)], fill=(245, 190, 40))


def draw_gavel_icon(d, x, y, s):
    d.rectangle([x, y, x + s, y + s], fill=(232, 230, 222), outline=NAVY, width=2)
    # gavel head and handle
    d.rounded_rectangle([x + 14, y + 16, x + 52, y + 32], radius=4, fill=(120, 80, 40))
    d.line([(x + 30, y + 32), (x + 58, y + 60)], fill=(120, 80, 40), width=6)
    d.rectangle([x + 12, y + 60, x + 66, y + 66], fill=NAVY)


def draw_chart_icon(d, x, y, s):
    d.rectangle([x, y, x + s, y + s], fill=(226, 236, 228), outline=NAVY, width=2)
    d.line([(x + 14, y + 62), (x + 66, y + 62)], fill=INK, width=2)
    d.line([(x + 14, y + 62), (x + 14, y + 14)], fill=INK, width=2)
    pts = [(x + 16, y + 22), (x + 28, y + 30), (x + 40, y + 28),
           (x + 52, y + 44), (x + 64, y + 56)]
    d.line(pts, fill=RED, width=4, joint="curve")
    d.polygon([(x + 64, y + 56), (x + 56, y + 52), (x + 60, y + 64)], fill=RED)


def draw_lead_art(d, x, y, w, h):
    """Shipping containers with a big % sign: the tariff story."""
    d.rectangle([x, y, x + w, y + h], fill=SKY, outline=NAVY, width=3)
    d.rectangle([x, y + h - 26, x + w, y + h], fill=(150, 160, 165))
    # container stack
    cx, cy = x + 30, y + h - 96
    for row, col in enumerate([(176, 42, 30), (31, 58, 95), (196, 138, 44)]):
        d.rectangle([cx, cy - row * 34, cx + 150, cy - row * 34 + 30],
                    fill=col, outline=(255, 255, 255), width=2)
        for i in range(1, 6):
            d.line([(cx + i * 25, cy - row * 34 + 3),
                    (cx + i * 25, cy - row * 34 + 27)], fill=(255, 255, 255), width=1)
    # big percent sign
    pct = font(SANS_B, 110)
    d.text((x + w - 150, y + 18), "%", font=pct, fill=RED)
    d.text((x + 22, y + 14), "TARIFFS", font=font(SANS_B, 26), fill=NAVY)


STORIES = [
    ("UKRAINE", "Ukraine hits Russian air base; five planes damaged",
     "Two Samara refineries also hit; Abu Dhabi talks stall as Russia holds its claims.",
     draw_plane_icon),
    ("NORTH KOREA", "Kim calls for wider rollout of tactical nuclear arms",
     "Kim Jong Un urges broader deployment of tactical nuclear weapons, KCNA reports.",
     draw_rocket_icon),
    ("EGYPT", "Cairo tanker crash and fire kills 30\u201331",
     "A fuel tanker crashes and catches fire on a Cairo highway, killing at least 30.",
     draw_flame_icon),
    ("ISRAEL", "Judges urge dropping gravest charges against Netanyahu",
     "Judges recommend dropping the most serious charges; Netanyahu wants trial ended.",
     draw_gavel_icon),
    ("MARKETS", "US stocks slide deeper as AI fears grow",
     "The S&P 500 and the Dow fall into correction territory as AI worries intensify.",
     draw_chart_icon),
]


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    d.rectangle([6, 6, W - 7, H - 7], outline=INK, width=3)

    # ---- Masthead ----
    title = font(SERIF_B, 56)
    tw = d.textlength("THE WORLD IN ONE DAY", font=title)
    d.text(((W - tw) / 2, 26), "THE WORLD IN ONE DAY", font=title, fill=NAVY)
    rule(d, 36, W - 36, 104, fill=NAVY, width=3)
    date_f = font(SANS_B, 38)
    date = "THURSDAY  26 NOVEMBER 2026"
    dw = d.textlength(date, font=date_f)
    d.text(((W - dw) / 2, 116), date, font=date_f, fill=RED)
    sub_f = font(SANS, 19)
    sub = "World news in one page  \u00b7  Eight stories that defined the day"
    sw = d.textlength(sub, font=sub_f)
    d.text(((W - sw) / 2, 162), sub, font=sub_f, fill=GREY)
    rule(d, 36, W - 36, 192, fill=LIGHT_LINE, width=2)

    # ---- Lead story ----
    kick_f = font(SANS_B, 20)
    d.text((36, 206), "LEAD  \u00b7  TRADE", font=kick_f, fill=RED)
    head_f = font(SERIF_B, 40)
    head_lines = wrap(d, "US proposes new tariffs on 14 trading partners, "
                      "highest rates on China", head_f, 600)
    y = text_block(d, 36, 234, head_lines, head_f, INK, 46)
    body_f = font(SANS, 20)
    body_lines = wrap(d, "Washington says the plan combats excess "
                      "industrial capacity. Announced Wednesday, "
                      "reported Thursday.",
                      body_f, 600)
    text_block(d, 36, y + 6, body_lines[:2], body_f, (60, 60, 58), 26)
    draw_lead_art(d, 668, 206, 320, 216)

    rule(d, 36, W - 36, 442, fill=INK, width=2)

    # ---- More stories ----
    d.text((36, 454), "MORE FROM THE DAY", font=font(SANS_B, 20), fill=NAVY)
    rule(d, 36, W - 36, 480, fill=LIGHT_LINE, width=2)

    y = 492
    for kicker, headline, summary, icon in STORIES:
        icon(d, 36, y, 72)
        tx = 126
        d.text((tx, y - 2), kicker, font=font(SANS_B, 17), fill=RED)
        hl_f = font(SANS_B, 23)
        hl = wrap(d, headline, hl_f, W - 36 - tx)
        text_block(d, tx, y + 17, hl[:1], hl_f, INK, 28)
        sm_f = font(SANS, 18)
        sm = wrap(d, summary, sm_f, W - 36 - tx)
        text_block(d, tx, y + 47, sm[:1], sm_f, (60, 60, 58), 23)
        y += 84
        if (kicker, headline) != STORIES[-1][:2]:
            rule(d, 126, W - 36, y - 6, fill=LIGHT_LINE, width=1)

    # ---- Also today strip ----
    rule(d, 36, W - 36, 920, fill=INK, width=2)
    d.text((36, 932), "ALSO TODAY", font=font(SANS_B, 19), fill=NAVY)
    strip_f = font(SANS, 20)
    strip_lines = [
        "Macy\u2019s Thanksgiving Day parade postponed over weather",
        "Duran Duran guitarist Andy Taylor dies at 65",
    ]
    for i, line in enumerate(strip_lines):
        d.text((36, 956 + i * 26), line, font=strip_f, fill=INK)

    img.save(OUT, "PNG", optimize=True)
    print("wrote", OUT, img.size, os.path.getsize(OUT), "bytes")


if __name__ == "__main__":
    main()
