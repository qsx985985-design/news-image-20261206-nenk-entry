#!/usr/bin/env python3
"""The World in One Day — Sunday 6 December 2026.

Draws a single newspaper front page (1024x1024 PNG) summing up the world
news of Sunday 6 December 2026, as reported by the morning of that day.
All stories are embedded in this file; the program makes no network calls
and reads no files besides the fonts it needs. Running it twice writes
byte-identical output.
"""

import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = "/output/entry.png"

PAPER = (247, 242, 231)
INK = (24, 24, 22)
MUTED = (74, 70, 62)
RED = (139, 26, 26)
RULE = (24, 24, 22)
CARD_BG = (252, 249, 242)
CARD_LINE = (178, 168, 148)
SKY = (176, 205, 224)
SKY_DUSK = (232, 178, 132)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    path = os.path.join(FONT_DIR, name)
    try:
        return ImageFont.truetype(path, size)
    except OSError:
        return ImageFont.load_default()


SERIF_B = lambda s: font("DejaVuSerif-Bold.ttf", s)
SERIF = lambda s: font("DejaVuSerif.ttf", s)
SERIF_I = lambda s: font("DejaVuSerif-Italic.ttf", s)
SANS = lambda s: font("DejaVuSans.ttf", s)
SANS_B = lambda s: font("DejaVuSans-Bold.ttf", s)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap; returns a list of lines that fit max_w."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def para(draw, x, y, max_w, text, fnt, fill=INK, leading=1.28):
    """Draw wrapped paragraph; returns y just below the last line."""
    for line in wrap(draw, text, fnt, max_w):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += int(fnt.size * leading)
    return y


def rule(draw, x0, y, x1, width=2, fill=RULE):
    draw.line([(x0, y), (x1, y)], fill=fill, width=width)


# ---------------------------------------------------------------- scenes
def scene_flag(d, x, y, w, h):
    """Dawn sky over a base gate with the Stars and Stripes."""
    d.rectangle([x, y, x + w, y + h], fill=(214, 196, 168))
    d.rectangle([x, y, x + w, y + int(h * 0.52)], fill=SKY_DUSK)
    d.ellipse([x + w - 52, y + 12, x + w - 12, y + 52], fill=(240, 196, 96))
    # distant hills
    d.polygon([(x, y + h * 0.55), (x + w * 0.3, y + h * 0.42),
               (x + w * 0.62, y + h * 0.55), (x + w, y + h * 0.46),
               (x + w, y + h * 0.62), (x, y + h * 0.62)],
              fill=(146, 128, 96))
    # gate building
    d.rectangle([x + 18, y + h * 0.58, x + w - 18, y + h], fill=(96, 84, 70))
    d.rectangle([x + 30, y + h * 0.62, x + w * 0.42, y + h * 0.80],
                fill=(66, 58, 48))
    d.rectangle([x + w * 0.58, y + h * 0.62, x + w - 30, y + h * 0.80],
                fill=(66, 58, 48))
    d.rectangle([x + w * 0.44, y + h * 0.52, x + w * 0.56, y + h * 0.80],
                fill=(52, 46, 38))
    # flagpole + flag
    px = x + w // 2
    d.line([(px, y + 14), (px, y + h * 0.52)], fill=(40, 36, 30), width=4)
    d.ellipse([px - 4, y + 10, px + 4, y + 18], fill=(212, 175, 55))
    for i in range(7):
        stripe = (178, 34, 52) if i % 2 == 0 else (245, 245, 240)
        d.rectangle([px + 2, y + 16 + i * 6, px + 56, y + 21 + i * 6],
                    fill=stripe)
    d.rectangle([px + 2, y + 16, px + 26, y + 34], fill=(38, 58, 108))
    # ground line
    d.rectangle([x, y + h - 8, x + w, y + h], fill=(52, 46, 38))


def scene_mine(d, x, y, w, h):
    """Desert hills and a mine headframe at Reko Diq."""
    d.rectangle([x, y, x + w, y + h], fill=(233, 214, 178))
    d.rectangle([x, y, x + w, y + int(h * 0.5)], fill=(188, 214, 228))
    d.ellipse([x + w - 46, y + 10, x + w - 10, y + 46], fill=(240, 200, 110))
    d.polygon([(x, y + h * 0.5), (x + w * 0.35, y + h * 0.30),
               (x + w * 0.7, y + h * 0.5), (x + w, y + h * 0.34),
               (x + w, y + h * 0.58), (x, y + h * 0.58)],
              fill=(176, 140, 96))
    # headframe tower
    bx, by = x + w * 0.18, y + h * 0.42
    d.line([(bx, y + h), (bx + 26, by)], fill=(74, 60, 44), width=5)
    d.line([(bx + 62, y + h), (bx + 36, by)], fill=(74, 60, 44), width=5)
    d.line([(bx + 8, y + h * 0.78), (bx + 54, y + h * 0.78)],
           fill=(74, 60, 44), width=4)
    d.ellipse([bx + 20, by - 8, bx + 42, by + 14], outline=(74, 60, 44),
              width=4)
    d.rectangle([bx + 66, y + h * 0.72, x + w - 14, y + h * 0.92],
                fill=(120, 96, 68))
    d.rectangle([x, y + h - 8, x + w, y + h], fill=(146, 112, 72))


def scene_tunnel(d, x, y, w, h):
    """Expressway tunnel mouth with fire glow and smoke."""
    d.rectangle([x, y, x + w, y + h], fill=(52, 52, 56))
    d.rectangle([x, y, x + w, y + int(h * 0.34)], fill=(120, 128, 140))
    d.ellipse([x + int(w * 0.5) - 40, y + int(h * 0.34),
               x + int(w * 0.5) + 40, y + int(h * 0.34) + 80],
              fill=(30, 30, 34))
    # flames
    for cx, cw, ch, col in ((0.42, 26, 62, (232, 120, 30)),
                            (0.52, 34, 84, (240, 170, 40)),
                            (0.62, 24, 56, (220, 90, 26))):
        fx = x + int(w * cx)
        d.polygon([(fx - cw // 2, y + h - 10), (fx, y + h - ch),
                   (fx + cw // 2, y + h - 10)], fill=col)
    d.ellipse([x + int(w * 0.30), y + 8, x + int(w * 0.44), y + 30],
              fill=(200, 200, 205))
    d.ellipse([x + int(w * 0.58), y + 4, x + int(w * 0.74), y + 26],
              fill=(190, 190, 196))
    d.rectangle([x, y + h - 8, x + w, y + h], fill=(34, 34, 38))


def scene_riyadh(d, x, y, w, h):
    """City skyline under a night sky, a missile trail arcing up."""
    d.rectangle([x, y, x + w, y + h], fill=(36, 48, 74))
    for sx, sy in ((0.12, 0.16), (0.3, 0.1), (0.5, 0.2), (0.68, 0.12),
                   (0.85, 0.18), (0.94, 0.08)):
        d.ellipse([x + int(w * sx), y + int(h * sy),
                   x + int(w * sx) + 3, y + int(h * sy) + 3],
                  fill=(240, 240, 220))
    d.ellipse([x + w - 44, y + 8, x + w - 12, y + 40], fill=(238, 232, 200))
    # towers
    for tx, tw, th in ((0.06, 0.16, 0.52), (0.26, 0.14, 0.66),
                       (0.44, 0.18, 0.44), (0.66, 0.13, 0.58),
                       (0.82, 0.14, 0.48)):
        d.rectangle([x + int(w * tx), y + h - int(h * th),
                     x + int(w * (tx + tw)), y + h], fill=(18, 24, 40))
        for wy in range(4):
            d.rectangle([x + int(w * tx) + 4, y + h - int(h * th) + 8 + wy * 12,
                         x + int(w * (tx + tw)) - 4,
                         y + h - int(h * th) + 14 + wy * 12],
                        fill=(240, 200, 90))
    # missile trail: a quadratic curve kept inside the scene box
    import math as _math
    p0 = (x + int(w * 0.08), y + int(h * 0.78))
    p1 = (x + int(w * 0.45), y + int(h * 0.02))
    p2 = (x + int(w * 0.78), y + int(h * 0.16))
    pts = []
    for _i in range(25):
        _t = _i / 24.0
        _px = (1 - _t) ** 2 * p0[0] + 2 * (1 - _t) * _t * p1[0] + _t ** 2 * p2[0]
        _py = (1 - _t) ** 2 * p0[1] + 2 * (1 - _t) * _t * p1[1] + _t ** 2 * p2[1]
        pts.append((_px, _py))
    d.line(pts, fill=(255, 190, 80), width=4)
    d.ellipse([p2[0] - 5, p2[1] - 5, p2[0] + 5, p2[1] + 5],
              fill=(255, 220, 120))


def scene_jet(d, x, y, w, h):
    """Sea and sky: a jet silhouette above the waves, rescue boat below."""
    d.rectangle([x, y, x + w, y + int(h * 0.58)], fill=(168, 198, 220))
    d.ellipse([x + 12, y + 10, x + 48, y + 46], fill=(244, 208, 110))
    d.rectangle([x, y + int(h * 0.58), x + w, y + h], fill=(44, 90, 124))
    for wy in (0.64, 0.74, 0.86):
        d.arc([x + 6, y + int(h * wy), x + int(w * 0.5), y + int(h * wy) + 22],
              start=180, end=360, fill=(210, 230, 240), width=3)
        d.arc([x + int(w * 0.5), y + int(h * wy) + 4,
               x + w - 6, y + int(h * wy) + 26], start=180, end=360,
              fill=(210, 230, 240), width=3)
    # jet
    jx, jy = x + int(w * 0.30), y + int(h * 0.30)
    d.polygon([(jx, jy), (jx + 66, jy + 10), (jx, jy + 20)], fill=(52, 58, 66))
    d.polygon([(jx + 18, jy + 4), (jx + 34, jy - 12), (jx + 40, jy + 6)],
              fill=(52, 58, 66))
    d.polygon([(jx + 18, jy + 16), (jx + 34, jy + 32), (jx + 40, jy + 14)],
              fill=(52, 58, 66))
    # rescue boat
    bx, by = x + int(w * 0.58), y + int(h * 0.78)
    d.polygon([(bx, by), (bx + 52, by), (bx + 44, by + 14), (bx + 8, by + 14)],
              fill=(220, 80, 40))
    d.rectangle([bx + 20, by - 12, bx + 32, by], fill=(240, 240, 235))


def scene_whitehouse(d, x, y, w, h):
    """White House portico and dome on the lawn."""
    d.rectangle([x, y, x + w, y + h], fill=(190, 214, 228))
    d.ellipse([x + w - 42, y + 8, x + w - 10, y + 40], fill=(244, 210, 120))
    d.rectangle([x, y + int(h * 0.72), x + w, y + h], fill=(110, 150, 90))
    # main block
    d.rectangle([x + int(w * 0.14), y + int(h * 0.42), x + int(w * 0.86),
                 y + int(h * 0.74)], fill=(244, 244, 238))
    # dome
    d.pieslice([x + int(w * 0.40), y + int(h * 0.12), x + int(w * 0.60),
                y + int(h * 0.46)], start=180, end=360, fill=(240, 240, 234))
    d.rectangle([x + int(w * 0.47), y + int(h * 0.06), x + int(w * 0.53),
                 y + int(h * 0.14)], fill=(120, 120, 116))
    # columns
    for cx in (0.22, 0.34, 0.46, 0.58, 0.70):
        d.rectangle([x + int(w * cx), y + int(h * 0.52),
                     x + int(w * cx) + 7, y + int(h * 0.74)],
                    fill=(210, 210, 202))
    d.rectangle([x + int(w * 0.14), y + int(h * 0.38), x + int(w * 0.86),
                 y + int(h * 0.44)], fill=(232, 232, 224))
    # flag
    d.line([(x + int(w * 0.5), y + int(h * 0.06)),
            (x + int(w * 0.5), y + 2)], fill=(60, 60, 58), width=2)
    d.rectangle([x + int(w * 0.5), y + 2, x + int(w * 0.5) + 20, y + 12],
                fill=(178, 34, 52))


def scene_markets(d, x, y, w, h):
    """Falling chart bars and a chip."""
    d.rectangle([x, y, x + w, y + h], fill=(238, 240, 244))
    base = y + h - 22
    bars = [0.62, 0.55, 0.68, 0.48, 0.58, 0.40, 0.30]
    bw = w // 9
    for i, frac in enumerate(bars):
        bx = x + 10 + i * bw
        bh = int(h * frac)
        col = (178, 34, 52) if i >= 4 else (52, 90, 140)
        d.rectangle([bx, base - bh, bx + bw - 6, base], fill=col)
    d.line([(x + 8, base - int(h * 0.66)), (x + w - 8, base - int(h * 0.28))],
           fill=(178, 34, 52), width=4)
    # down arrow
    ax, ay = x + w - 34, base - int(h * 0.28)
    d.polygon([(ax, ay - 4), (ax + 16, ay - 4), (ax + 8, ay + 12)],
              fill=(178, 34, 52))
    # chip
    cx, cy = x + 12, y + 10
    d.rectangle([cx, cy, cx + 34, cy + 34], fill=(40, 44, 52))
    d.rectangle([cx + 8, cy + 8, cx + 26, cy + 26], fill=(90, 160, 200))
    for k in range(3):
        d.line([(cx + 6 + k * 11, cy - 4), (cx + 6 + k * 11, cy)],
               fill=(40, 44, 52), width=3)


SCENES = {
    "flag": scene_flag,
    "mine": scene_mine,
    "tunnel": scene_tunnel,
    "riyadh": scene_riyadh,
    "jet": scene_jet,
    "whitehouse": scene_whitehouse,
    "markets": scene_markets,
}

STORIES = [
    {
        "scene": "mine",
        "kicker": "PAKISTAN · BALOCHISTAN",
        "headline": "Eight hostages killed as Pakistan mine siege ends",
        "body": "Gunmen stormed the Reko Diq camp and seized about 30 workers. "
            "Seven attackers were killed; eight hostages died, including "
            "an Australian and two South Africans.",
        "source": "Associated Press",
    },
    {
        "scene": "tunnel",
        "kicker": "CHINA · FUJIAN",
        "headline": "Tunnel fire in China kills 26",
        "body": "A lorry caught fire inside the Jikeng tunnel on the Shenyang\u2013Haikou expressway late on Friday, filling the tunnel with smoke. State media put the death toll at 26.",
        "source": "Reuters",
    },
    {
        "scene": "riyadh",
        "kicker": "MIDDLE EAST · RIYADH",
        "headline": "Houthis threaten Riyadh as coalition hits back",
        "body": "The Saudi-led coalition said it destroyed a ballistic missile launched by Yemen\u2019s Houthis and struck back at Ras Isa after the rebels threatened the Saudi capital.",
        "source": "Reuters",
    },
    {
        "scene": "jet",
        "kicker": "STRAIT OF HORMUZ",
        "headline": "U.S. jet downed near Hormuz; pilot rescued",
        "body": "A U.S. Air Force F-16 crashed near the Strait of Hormuz on Friday. The pilot was rescued by an unmanned boat, U.S. Central Command said.",
        "source": "U.S. Central Command",
    },
    {
        "scene": "whitehouse",
        "kicker": "WASHINGTON",
        "headline": "Trump names Waltz as press secretary",
        "body": "President Donald Trump said Mike Waltz, the U.S. ambassador to the United Nations, will become White House press secretary from 1 January.",
        "source": "Associated Press",
    },
    {
        "scene": "markets",
        "kicker": "MARKETS · NEW YORK",
        "headline": "Nvidia slides 7.7% as tech shares fall",
        "body": "U.S. technology shares fell, led by Nvidia, while chipmaker TSMC said it would add $100 billion to its investment plans in the United States.",
        "source": "Reuters",
    },
]

LEAD = {
    "kicker": "UNITED STATES \u00b7 FORT HOOD, TEXAS",
    "headline": "Fort Hood shooter executed by firing squad",
    "deck": "Former Army Maj. Nidal Hasan, 56, was put to death at 1:17 p.m. on "
            "Saturday at the Texas base where he killed 13 people in 2009 \u2014 "
            "the U.S. military\u2019s first execution since 1961, and its first "
            "by firing squad since 1945.",
    "source": "Associated Press",
}

DATE = "Sunday, 6 December 2026"


def draw_page():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    mx = 28  # margin

    # ---- masthead
    d.text((W // 2, 22), "THE WORLD IN ONE DAY", font=SERIF_B(58),
           fill=INK, anchor="ma")
    d.text((W // 2, 92), "The day\u2019s world news, on a single page",
           font=SERIF_I(20), fill=MUTED, anchor="ma")
    rule(d, mx, 128, W - mx, 3)
    d.text((mx, 138), DATE.upper(), font=SANS_B(17), fill=RED)
    d.text((W - mx, 138), "WORLD NEWS \u00b7 ONE PAGE", font=SANS_B(17),
           fill=MUTED, anchor="ra")
    rule(d, mx, 162, W - mx, 1)

    # ---- lead story
    ly = 176
    d.text((mx, ly), LEAD["kicker"], font=SANS_B(16), fill=RED)
    y = ly + 24
    y = para(d, mx, y, 560, LEAD["headline"], SERIF_B(38), leading=1.12)
    y += 6
    y = para(d, mx, y, 560, LEAD["deck"], SERIF(19), leading=1.28)
    y += 8
    d.text((mx, y), "Source: %s \u00b7 %s" % (LEAD["source"], "6 December 2026"),
           font=SANS(14), fill=MUTED)
    # lead illustration, right of the text
    ix, iy, iw, ih = 620, 176, W - mx - 620, 268
    SCENES["flag"](d, ix, iy, iw, ih)
    d.rectangle([ix, iy, ix + iw, iy + ih], outline=CARD_LINE, width=2)
    d.text((ix, iy + ih + 8),
           "Dawn breaks over Fort Hood, Texas, on the day of the execution.",
           font=SERIF_I(13), fill=MUTED)
    rule(d, mx, 470, W - mx, 2)

    # ---- smaller stories: 2 columns x 3 rows
    cw = (W - 2 * mx - 16) // 2
    ch = 158
    gx, gy = mx, 484
    for i, st in enumerate(STORIES):
        cx = gx + (i % 2) * (cw + 16)
        cy = gy + (i // 2) * (ch + 10)
        d.rectangle([cx, cy, cx + cw, cy + ch], fill=CARD_BG,
                    outline=CARD_LINE, width=1)
        iw2 = 100
        SCENES[st["scene"]](d, cx + 1, cy + 1, iw2, ch - 2)
        tx = cx + iw2 + 12
        tw = cw - iw2 - 24
        d.text((tx, cy + 8), st["kicker"], font=SANS_B(12), fill=RED)
        yy = para(d, tx, cy + 26, tw, st["headline"], SERIF_B(19),
                  leading=1.12)
        yy = para(d, tx, yy + 4, tw, st["body"], SERIF(13), leading=1.26)
        d.text((tx, cy + ch - 18),
               "Source: %s \u00b7 6 December 2026" % st["source"],
               font=SANS(12), fill=MUTED)

    # ---- footer
    rule(d, mx, 988, W - mx, 1)
    d.text((W // 2, 996),
           "Compiled from reports dated 6 December 2026 \u00b7 "
           "Every story names its source above",
           font=SANS(12), fill=MUTED, anchor="ma")
    return img


def main():
    os.makedirs("/output", exist_ok=True)
    img = draw_page()
    img.save(OUT, format="PNG", optimize=True)


if __name__ == "__main__":
    main()
