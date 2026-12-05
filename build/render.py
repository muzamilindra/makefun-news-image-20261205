#!/usr/bin/env python3
"""Draw 'Saturday 5 December 2026: the world in one image' — a 1024x1024 front page.

Six lead stories of the day, each on a card with a region tag, a headline,
one line of context and a pictogram, under a header that dates the day, plus
a footer strip of four more stories the day carried.
"""
import math
import sys
from PIL import Image, ImageDraw, ImageFont

S = 1024
INK = (10, 14, 24)
PANEL = (22, 29, 44)
EDGE = (44, 56, 80)
PAPER = (245, 248, 253)
DIM = (158, 172, 198)
BRIGHT = (214, 223, 238)
RED = (255, 110, 88)
BLUE = (94, 186, 255)
GOLD = (255, 202, 100)
MINT = (138, 232, 172)
VIOLET = (186, 156, 255)

BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    """Split text into lines that fit width."""
    words, lines, cur = text.split(), [], ""
    for w in words:
        trial = f"{cur} {w}".strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


# region, colour, headline, context, pictogram
CARDS = [
    ("MIDDLE EAST", GOLD,
     "US F-16 goes down near Hormuz",
     "pilot rescued by a drone boat; Iran gives conflicting accounts",
     "jet"),
    ("UNITED STATES", VIOLET,
     "Bolton sentenced to six months",
     "for keeping classified files, and fined over $2 million",
     "gavel"),
    ("UNITED STATES", RED,
     "First military execution in 65 years cleared",
     "the Supreme Court lets Nidal Hasan's firing squad go ahead",
     "bars"),
    ("EUROPE", BLUE,
     "MI6 chief warns on AI and Russia",
     "Metreweli's first speech: conflict 'not inexorable'",
     "eye"),
    ("SOUTH ASIA", MINT,
     "Five killed at a Pakistan gold mine",
     "militants attack Barrick's site; foreign workers among the dead",
     "pick"),
    ("OCEANIA", RED,
     "Bushfire danger grips Australia",
     "a heatwave puts the south-east on extreme fire alert",
     "flame"),
]

ALSO = [
    "US payrolls fall 6,000 in November; unemployment slips to 4.0%",
    "Nasdaq drops 2.37% on a report of an Nvidia filing delay",
    "Russian ballistic missiles hit Kyiv, killing two and wounding 12",
    "India seeks word on 122 of its citizens serving in the Russian army",
]


def glyph(draw, kind, x, y, col):
    """Draw a 40px pictogram with its top-left at (x, y)."""
    if kind == "jet":
        draw.polygon([(x + 20, y + 4), (x + 26, y + 22), (x + 38, y + 28),
                      (x + 26, y + 30), (x + 24, y + 38), (x + 20, y + 32),
                      (x + 16, y + 38), (x + 14, y + 30), (x + 2, y + 28),
                      (x + 14, y + 22)], fill=col)
    elif kind == "gavel":
        draw.rectangle([x + 14, y + 4, x + 36, y + 14], fill=col)
        draw.line([(x + 25, y + 14), (x + 18, y + 34)], fill=col, width=5)
        draw.rectangle([x + 6, y + 34, x + 34, y + 38], fill=col)
    elif kind == "bars":
        for k, h in enumerate((12, 22, 32)):
            draw.rectangle([x + 4 + k * 12, y + 38 - h, x + 12 + k * 12, y + 38], fill=col)
    elif kind == "eye":
        draw.arc([x + 2, y + 8, x + 38, y + 38], 200, 340, fill=col, width=3)
        draw.arc([x + 2, y + 2, x + 38, y + 32], 20, 160, fill=col, width=3)
        draw.ellipse([x + 15, y + 15, x + 25, y + 25], fill=col)
    elif kind == "pick":
        draw.line([(x + 8, y + 36), (x + 30, y + 8)], fill=col, width=4)
        draw.arc([x + 12, y + 2, x + 40, y + 20], 190, 320, fill=col, width=4)
    elif kind == "flame":
        draw.polygon([(x + 20, y + 2), (x + 30, y + 14), (x + 34, y + 26),
                      (x + 30, y + 36), (x + 10, y + 36), (x + 6, y + 26),
                      (x + 12, y + 18), (x + 16, y + 24), (x + 18, y + 12)], fill=col)


def main(out):
    img = Image.new("RGB", (S, S), INK)
    d = ImageDraw.Draw(img)

    for y in range(S):
        t = y / S
        d.line([(0, y), (S, y)], fill=(
            int(INK[0] + t * 12), int(INK[1] + t * 14), int(INK[2] + t * 22)))

    # header
    d.rectangle([0, 0, S, 136], fill=(7, 10, 18))
    d.rectangle([0, 136, S, 141], fill=RED)
    d.text((42, 20), "THE WORLD IN ONE IMAGE", font=font(BOLD, 20), fill=RED)
    d.text((42, 48), "SATURDAY 5 DECEMBER 2026", font=font(BOLD, 44), fill=PAPER)
    d.text((42, 100), "six stories from six regions, and four more below", font=font(REG, 15),
           fill=(140, 156, 180))
    d.text((S - 40, 34), "SIX STORIES", font=font(BOLD, 18), fill=DIM, anchor="ra")
    d.text((S - 40, 60), "ONE DAY, ONE PAGE", font=font(BOLD, 18), fill=DIM, anchor="ra")
    d.text((S - 40, 96), "all times local", font=font(REG, 14), fill=(112, 126, 150), anchor="ra")

    # cards, 2 columns x 3 rows
    x0, gap, pad = 40, 18, 20
    cw = (S - 2 * x0 - gap) // 2
    ch = 202
    top = 166
    for i, (region, col, head, sub, gl) in enumerate(CARDS):
        row, col_i = divmod(i, 2)
        x = x0 + col_i * (cw + gap)
        y = top + row * (ch + gap)
        d.rounded_rectangle([x, y, x + cw, y + ch], radius=14, fill=PANEL, outline=EDGE, width=2)
        d.rounded_rectangle([x, y + 14, x + 5, y + ch - 14], radius=2, fill=col)
        d.text((x + pad + 4, y + 16), region, font=font(BOLD, 15), fill=col)
        # the story's place on the page, opposite its region tag
        d.text((x + cw - pad - 42, y + 14), f"0{i + 1}", font=font(BOLD, 15), fill=(100, 114, 140))
        glyph(d, gl, x + cw - 58, y + 40, col)

        hf = font(BOLD, 21)
        lines = wrap(d, head, hf, cw - 2 * pad - 8)
        ty = y + 52
        for ln in lines:
            d.text((x + pad + 4, ty), ln, font=hf, fill=PAPER)
            ty += 26

        sf = font(REG, 15)
        for ln in wrap(d, sub, sf, cw - 2 * pad - 8):
            d.text((x + pad + 4, ty + 6), ln, font=sf, fill=DIM)
            ty += 19

    # footer
    fy = top + 3 * (ch + gap) + 2
    d.rounded_rectangle([x0, fy, S - x0, fy + 152], radius=12, fill=(15, 21, 34),
                        outline=EDGE, width=2)
    d.text((x0 + pad, fy + 14), "ALSO TODAY", font=font(BOLD, 15), fill=GOLD)
    af = font(REG, 16)
    ly = fy + 38
    for line in ALSO:
        chunk = wrap(d, line, af, S - 2 * x0 - 2 * pad - 24)[0]
        d.text((x0 + pad, ly), chunk, font=af, fill=BRIGHT)
        ly += 25
    d.line([(x0 + pad, fy + 138), (S - x0 - pad, fy + 138)], fill=(38, 48, 70), width=1)
    d.text((x0 + pad, fy + 140), "Compiled from wire reports filed on Saturday 5 December 2026",
           font=font(REG, 12), fill=(112, 126, 150))

    img.save(out, optimize=True)
    print(f"wrote {out}")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "entry.png")
