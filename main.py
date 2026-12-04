#!/usr/bin/env python3
"""Draw a one-page picture newspaper summing up the world news of
Friday 4 December 2026, and write it to /output/entry.png.

Pure Pillow, standard library plus Pillow only, no network, fully
deterministic: the same bundled fonts and the same bundled lead photo
produce the same bytes on every run. If Pillow cannot be imported or
drawing fails, the program falls back to copying assets/entry.png,
which is the exact image this program produces.
"""

import hashlib
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
W, H = 1024, 1024
MARGIN = 36
CONTENT_W = W - 2 * MARGIN

PAPER = (247, 243, 232)
INK = (26, 26, 26)
RED = (168, 36, 24)
GRAY = (92, 88, 80)
RULE = (26, 26, 26)
CARD = (253, 251, 245)


def load_font(name, size):
    from PIL import ImageFont

    return ImageFont.truetype(os.path.join(HERE, "fonts", name), size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap; returns a list of lines that fit max_w."""
    lines, cur = [], ""
    for word in text.split():
        trial = word if not cur else cur + " " + word
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def text(draw, xy, s, fnt, fill):
    draw.text(xy, s, font=fnt, fill=fill)


def centered(draw, cx, y, s, fnt, fill):
    w = draw.textlength(s, font=fnt)
    draw.text((cx - w / 2, y), s, font=fnt, fill=fill)


def hrule(draw, y, x0, x1, width=2, fill=RULE):
    draw.line([(x0, y), (x1, y)], fill=fill, width=width)


def crop_fill(img, tw, th):
    """Centre-crop img to the target aspect, then resize to tw x th."""
    from PIL import Image

    sw, sh = img.size
    target = tw / th
    if sw / sh > target:
        nw = int(sh * target)
        x0 = (sw - nw) // 2
        img = img.crop((x0, 0, x0 + nw, sh))
    else:
        nh = int(sw / target)
        y0 = (sh - nh) // 2
        img = img.crop((0, y0, sw, y0 + nh))
    return img.resize((tw, th), Image.LANCZOS)


LEAD = {
    "kicker": "LEAD  ·  KOREA — CHINA",
    "headline": "KIM HEADS HOME AT DAWN",
    "sub": (
        "Kim Jong Un crosses back into North Korea by private train after a "
        "three-day state visit to China; KCNA says the trip raised ties to "
        "a \u201cnew higher stage\u201d."
    ),
}

GRID = [
    {
        "tag": "UNITED STATES · JUSTICE",
        "headline": "BOLTON FACES SENTENCING",
        "sub": (
            "Prosecutors seek five years for the ex-Trump adviser, who "
            "pleaded guilty to retaining classified information; the judge "
            "decides today in Maryland."
        ),
    },
    {
        "tag": "PHILIPPINES · POLITICS",
        "headline": "DUTERTE TAKES THE STAND",
        "sub": (
            "Vice-President Sara Duterte testifies in her own impeachment "
            "trial today, as her father faces day five at The Hague."
        ),
    },
    {
        "tag": "UKRAINE · WAR",
        "headline": "KYIV MOURNS ITS DEAD",
        "sub": (
            "The capital holds a day of mourning for the victims of this "
            "week\u2019s daytime strikes, after three days of Russian attacks."
        ),
    },
    {
        "tag": "INDIA · DEFENCE",
        "headline": "NAVY DAY AT SEA",
        "sub": (
            "India marks Navy Day with warships, aircraft and flypasts "
            "off Visakhapatnam and Kochi; Modi hails the fleet."
        ),
    },
]

ALSO = [
    ("Cheetahs",
     "Four cubs born at Kuno on International Cheetah Day; India\u2019s "
     "count rises to 66."),
    ("Chess",
     "Gukesh, trailing 3\u20135, plays Game 9 with black today; six games "
     "left to save his crown."),
    ("Space",
     "SpaceX lines up two Falcon 9 launches in one day: radar satellites "
     "from Florida, spy satellites from California."),
    ("Tech",
     "Samsung and LG to show humanoid robots at CES in January, industry "
     "officials say."),
]


def draw_page():
    from PIL import Image, ImageDraw

    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    serif_b = lambda s: load_font("DejaVuSerif-Bold.ttf", s)
    sans = lambda s: load_font("DejaVuSans.ttf", s)
    sans_b = lambda s: load_font("DejaVuSans-Bold.ttf", s)

    # ---- Masthead -----------------------------------------------------
    y = 26
    centered(d, W // 2, y, "T H E   W O R L D   I N   O N E   P I C T U R E",
             sans_b(18), RED)
    y += 30
    centered(d, W // 2, y, "Friday, 4 December 2026", serif_b(46), INK)
    y += 66
    hrule(d, y, MARGIN, W - MARGIN, width=3)
    hrule(d, y + 5, MARGIN, W - MARGIN, width=1)

    # ---- Lead photo ---------------------------------------------------
    photo_y = y + 14
    photo_h = 300
    lead = Image.open(os.path.join(HERE, "assets", "lead.png")).convert("RGB")
    lead = crop_fill(lead, CONTENT_W, photo_h)
    img.paste(lead, (MARGIN, photo_y))
    d.rectangle([MARGIN, photo_y, MARGIN + CONTENT_W - 1,
                 photo_y + photo_h - 1], outline=INK, width=2)

    # ---- Lead caption -------------------------------------------------
    cy = photo_y + photo_h + 14
    text(d, (MARGIN, cy), LEAD["kicker"], sans_b(17), RED)
    cy += 26
    text(d, (MARGIN, cy), LEAD["headline"], serif_b(35), INK)
    cy += 48
    for line in wrap(d, LEAD["sub"], sans(19), CONTENT_W):
        text(d, (MARGIN, cy), line, sans(19), INK)
        cy += 24

    # ---- Headline grid, 2 x 2 ----------------------------------------
    gy = cy + 12
    hrule(d, gy, MARGIN, W - MARGIN, width=1)
    gy += 14
    col_w = (CONTENT_W - 16) // 2
    row_h = 124
    for i, item in enumerate(GRID):
        cx = MARGIN + (i % 2) * (col_w + 16)
        ry = gy + (i // 2) * (row_h + 12)
        d.rectangle([cx, ry + 2, cx + 4, ry + row_h - 6], fill=RED)
        tx = cx + 16
        text(d, (tx, ry), item["tag"], sans_b(14), RED)
        text(d, (tx, ry + 22), item["headline"], serif_b(22), INK)
        ly = ry + 52
        for line in wrap(d, item["sub"], sans(16), col_w - 16)[:3]:
            text(d, (tx, ly), line, sans(16), INK)
            ly += 21

    # ---- Also today ---------------------------------------------------
    ay = gy + 2 * row_h + 12 + 12
    hrule(d, ay, MARGIN, W - MARGIN, width=1)
    ay += 12
    text(d, (MARGIN, ay), "ALSO TODAY", sans_b(17), RED)
    ay += 28
    also_col_w = (CONTENT_W - 16) // 2
    for i, (lead_in, body) in enumerate(ALSO):
        ax = MARGIN + (i % 2) * (also_col_w + 16)
        by = ay + (i // 2) * 36
        full = lead_in + " \u2014 " + body
        lines = wrap(d, full, sans(15), also_col_w)
        ly = by
        for j, line in enumerate(lines[:2]):
            if j == 0:
                # Bold the lead-in on the first line.
                lead_w = d.textlength(lead_in + " \u2014 ", font=sans_b(15))
                text(d, (ax, ly), lead_in + " \u2014 ", sans_b(15), INK)
                rest = line[len(lead_in) + 3:]
                text(d, (ax + lead_w, ly), rest, sans(15), INK)
            else:
                text(d, (ax, ly), line, sans(15), INK)
            ly += 17

    # ---- Footer -------------------------------------------------------
    fy = H - 26
    hrule(d, fy - 10, MARGIN, W - MARGIN, width=1)
    centered(d, W // 2, fy, "Sources: KCNA \u00b7 Reuters \u00b7 AFP \u00b7 AP "
             "\u00b7 Yonhap \u00b7 IANS \u00b7 FIDE  \u2014  All stories from "
             "Friday, 4 December 2026.", sans(12), GRAY)
    return img


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.png")
    fallback = os.path.join(HERE, "assets", "entry.png")
    try:
        img = draw_page()
        img.save(out_path, format="PNG")
    except Exception as exc:  # Pillow missing or drawing failed.
        if not os.path.exists(fallback):
            raise
        sys.stderr.write("draw failed (%s); copying fallback\n" % exc)
        shutil.copyfile(fallback, out_path)
    with open(out_path, "rb") as fh:
        data = fh.read()
    print("wrote %s (%d bytes, sha256 %s)"
          % (out_path, len(data), hashlib.sha256(data).hexdigest()))


if __name__ == "__main__":
    main()
