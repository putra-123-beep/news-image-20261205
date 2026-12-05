#!/usr/bin/env python3
"""Draw the news-image-20261205 front page from stories.json.

Reads stories.json (40 stories, 11 regions, 3 hero + 6 mini scenes),
renders a 1024x1024 newspaper front page with Pillow and writes
entry.png next to this file.

Deterministic: no network, no clock, no randomness — every shape has
fixed coordinates, so repeated runs write identical PNG bytes.
Only the DejaVu fonts shipped with the system are used.
"""

import json
import textwrap
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
W, H = 1024, 1024
PAPER = (251, 250, 245)
INK = (17, 17, 17)
GREY = (90, 90, 90)
RED = (185, 28, 28)
BLUE = (29, 78, 216)
PANEL = (239, 237, 230)
MAP_FILL = (220, 230, 238)
MAP_LINE = (120, 140, 160)
YELLOW = (255, 248, 220)

FONT_DIR = Path("/usr/share/fonts/truetype/dejavu")


def font(name, size):
    try:
        return ImageFont.truetype(str(FONT_DIR / name), size)
    except OSError:
        return ImageFont.load_default()


F_TITLE = font("DejaVuSerif-Bold.ttf", 46)
F_SECTION = font("DejaVuSans-Bold.ttf", 13)
F_STAT_VAL = font("DejaVuSans-Bold.ttf", 20)
F_STAT_LBL = font("DejaVuSans.ttf", 10)
F_HERO = font("DejaVuSans-Bold.ttf", 13)
F_MINI = font("DejaVuSans.ttf", 10)
F_GRID = font("DejaVuSans.ttf", 12)
F_GRID_NUM = font("DejaVuSans-Bold.ttf", 12)
F_SRC = font("DejaVuSans.ttf", 10)
F_DATE = font("DejaVuSans.ttf", 11)
F_DATE_B = font("DejaVuSans-Bold.ttf", 11)
F_MAP_H = font("DejaVuSans-Bold.ttf", 12)
F_DOT = font("DejaVuSans-Bold.ttf", 11)


def wrap(draw, text, fnt, width):
    """Greedy word wrap to a pixel width; returns a list of lines."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= width or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def truncate(draw, text, fnt, width):
    if draw.textlength(text, font=fnt) <= width:
        return text
    while text and draw.textlength(text + "…", font=fnt) > width:
        text = text[:-1]
    return text + "…"


# ---------------------------------------------------------------- scenes
def scene_city(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(183, 205, 224))
    d.ellipse([x + w - 52, y + 8, x + w - 20, y + 40], fill=(250, 204, 21))
    d.rectangle([x, y + h * 0.45, x + w, y + h], fill=(120, 130, 140))
    for bx, bw, bh in ((0.05, 0.20, 0.62), (0.30, 0.16, 0.80), (0.52, 0.22, 0.55),
                       (0.78, 0.16, 0.72)):
        bx0 = x + int(w * bx)
        bw0 = int(w * bw)
        bh0 = int(h * bh)
        d.rectangle([bx0, y + h - bh0, bx0 + bw0, y + h], fill=(52, 58, 64))
        for wy in range(3):
            for wx in range(2):
                d.rectangle([bx0 + 5 + wx * (bw0 // 2), y + h - bh0 + 6 + wy * 12,
                             bx0 + 11 + wx * (bw0 // 2), y + h - bh0 + 12 + wy * 12],
                            fill=(250, 204, 21))


def scene_rocket(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(15, 23, 42))
    for sx, sy in ((0.12, 0.15), (0.85, 0.12), (0.70, 0.30), (0.20, 0.45),
                   (0.90, 0.55), (0.08, 0.70), (0.55, 0.08), (0.35, 0.25)):
        d.ellipse([x + int(w * sx), y + int(h * sy), x + int(w * sx) + 3,
                   y + int(h * sy) + 3], fill=(255, 255, 255))
    cx = x + w // 2
    d.polygon([(cx, y + 12), (cx - 13, y + 62), (cx + 13, y + 62)], fill=(185, 28, 28))
    d.rectangle([cx - 13, y + 62, cx + 13, y + h - 34], fill=(226, 232, 240))
    d.ellipse([cx - 5, y + 70, cx + 5, y + 82], fill=(29, 78, 216))
    d.polygon([(cx - 13, y + h - 34), (cx + 13, y + h - 34), (cx, y + h - 8)],
              fill=(249, 115, 22))
    d.rectangle([x, y + h - 8, x + w, y + h], fill=(100, 116, 139))


def scene_sea(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(147, 197, 253))
    d.rectangle([x, y + int(h * 0.55), x + w, y + h], fill=(29, 78, 216))
    for wy in (0.62, 0.78, 0.92):
        yy = y + int(h * wy)
        d.arc([x + 8, yy - 6, x + w - 8, yy + 6], 0, 180, fill=(255, 255, 255), width=2)
    cx = x + w // 2
    d.polygon([(cx - 34, y + int(h * 0.55)), (cx + 34, y + int(h * 0.55)),
               (cx + 24, y + int(h * 0.72)), (cx - 24, y + int(h * 0.72))],
              fill=(120, 53, 15))
    d.polygon([(cx, y + int(h * 0.14)), (cx, y + int(h * 0.52)),
               (cx + 26, y + int(h * 0.52))], fill=(255, 255, 255))


def scene_parliament(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(233, 220, 190))
    cx = x + w // 2
    dome_h = max(10, int(h * 0.42))
    d.pieslice([cx - 34, y + 2, cx + 34, y + 2 + dome_h], 180, 360, fill=(148, 120, 80))
    d.rectangle([cx - 36, y + 2 + dome_h // 2, cx + 36, y + 2 + dome_h], fill=(148, 120, 80))
    col_top = y + 2 + dome_h
    col_bot = y + h - 12
    for i in range(5):
        colx = x + int(w * (0.14 + i * 0.18))
        d.rectangle([colx, col_top, colx + 8, col_bot], fill=(120, 96, 62))
    d.rectangle([x, y + h - 12, x + w, y + h - 6], fill=(100, 80, 52))
    d.rectangle([x, y + h - 6, x + w, y + h], fill=(80, 64, 42))


def scene_tent(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(238, 226, 196))
    d.rectangle([x, y + int(h * 0.62), x + w, y + h], fill=(214, 186, 140))
    for tx, tw in ((0.10, 0.24), (0.42, 0.28), (0.74, 0.20)):
        tx0 = x + int(w * tx)
        tw0 = int(w * tw)
        d.polygon([(tx0, y + int(h * 0.62)), (tx0 + tw0 // 2, y + int(h * 0.28)),
                   (tx0 + tw0, y + int(h * 0.62))], fill=(245, 245, 244))
        d.polygon([(tx0 + tw0 // 2 - 4, y + int(h * 0.62)),
                   (tx0 + tw0 // 2 + 4, y + int(h * 0.62)),
                   (tx0 + tw0 // 2, y + int(h * 0.48))], fill=(90, 70, 50))


def scene_flood(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(148, 163, 184))
    for hx, hw in ((0.08, 0.26), (0.40, 0.30), (0.74, 0.20)):
        hx0 = x + int(w * hx)
        hw0 = int(w * hw)
        d.rectangle([hx0, y + int(h * 0.30), hx0 + hw0, y + int(h * 0.62)],
                    fill=(120, 90, 60))
        d.polygon([(hx0 - 4, y + int(h * 0.30)), (hx0 + hw0 // 2, y + int(h * 0.12)),
                   (hx0 + hw0 + 4, y + int(h * 0.30))], fill=(90, 60, 40))
    d.rectangle([x, y + int(h * 0.62), x + w, y + h], fill=(59, 90, 130))
    for wy in (0.72, 0.86):
        yy = y + int(h * wy)
        d.arc([x + 8, yy - 5, x + w - 8, yy + 5], 0, 180, fill=(255, 255, 255), width=2)


def scene_summit(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(191, 219, 254))
    d.polygon([(x, y + h), (x + int(w * 0.30), y + int(h * 0.18)),
               (x + int(w * 0.58), y + h)], fill=(71, 85, 105))
    d.polygon([(x + int(w * 0.40), y + h), (x + int(w * 0.72), y + int(h * 0.08)),
               (x + w, y + h)], fill=(51, 65, 85))
    d.polygon([(x + int(w * 0.30) - 12, y + int(h * 0.18)),
               (x + int(w * 0.30) + 12, y + int(h * 0.18)),
               (x + int(w * 0.30), y + int(h * 0.30))], fill=(255, 255, 255))
    d.rectangle([x, y + h - 10, x + w, y + h], fill=(34, 197, 94))


SCENES = {"city": scene_city, "rocket": scene_rocket, "sea": scene_sea,
          "parliament": scene_parliament, "tent": scene_tent,
          "flood": scene_flood, "summit": scene_summit}


def scene_default(d, x, y, w, h, num):
    d.rectangle([x, y, x + w, y + h], fill=(226, 232, 240))
    d.polygon([(x, y + h), (x + w, y), (x + w, y + h)], fill=(191, 219, 254))
    d.text((x + w // 2, y + h // 2), str(num), font=font("DejaVuSans-Bold.ttf", 28),
           fill=RED, anchor="mm")


def draw_scene(d, kind, num, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], outline=INK, width=1)
    fn = SCENES.get(kind)
    if fn:
        fn(d, x + 1, y + 1, w - 2, h - 2)
    else:
        scene_default(d, x + 1, y + 1, w - 2, h - 2, num)
    d.rectangle([x, y, x + w, y + h], outline=INK, width=1)


# ---------------------------------------------------------------- page
def render(data):
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    d.rectangle([10, 10, 1014, 1014], outline=INK, width=2)
    d.rectangle([14, 14, 1010, 1010], outline=INK, width=1)

    stories = data["stories"]
    by_role = {"hero": [s for s in stories if s["role"] == "hero"],
               "mini": [s for s in stories if s["role"] == "mini"],
               "grid": [s for s in stories if s["role"] == "grid"]}

    # Masthead
    d.text((512, 48), data["title"], font=F_TITLE, fill=INK, anchor="mm")
    d.line([24, 80, 1000, 80], fill=RED, width=3)
    dateline = ("SATURDAY, 5 DECEMBER 2026  •  40 STORIES  •  11 REGIONS  •  "
                "EVERY STORY FIRST REPORTED TODAY")
    d.text((512, 96), dateline, font=F_SECTION, fill=INK, anchor="mm")
    d.line([24, 110, 1000, 110], fill=INK, width=1)

    # Big-number strip
    for i, stat in enumerate(data["big_numbers"][:5]):
        bx = 24 + i * 196
        d.rectangle([bx, 118, bx + 188, 156], fill=PANEL, outline=INK, width=1)
        d.text((bx + 94, 131), stat["value"], font=F_STAT_VAL, fill=RED, anchor="mm")
        d.text((bx + 94, 148), stat["label"], font=F_STAT_LBL, fill=GREY, anchor="mm")

    # Hero row: 3 drawn scenes
    for i, s in enumerate(by_role["hero"][:3]):
        px = 24 + i * 332
        draw_scene(d, s.get("scene", ""), s["n"], px, 166, 312, 134)
        lines = wrap(d, s["headline"], F_HERO, 312)[:2]
        yy = 308
        for line in lines:
            d.text((px, yy), line, font=F_HERO, fill=INK)
            yy += 16
        d.text((px, 340), f"{s['n']}  •  {s['region'].upper()}  •  {s['source']}",
               font=F_SRC, fill=GREY)

    # Mini scenes row: 6 drawn scenes
    d.text((24, 372), "SCENES FROM THE DAY", font=F_SECTION, fill=INK)
    d.line([24, 386, 1000, 386], fill=INK, width=1)
    for i, s in enumerate(by_role["mini"][:6]):
        px = 24 + i * 163
        draw_scene(d, s.get("scene", ""), s["n"], px, 394, 157, 56)
        lines = wrap(d, s["headline"], F_MINI, 157)[:2]
        yy = 454
        for line in lines:
            d.text((px, yy), line, font=F_MINI, fill=INK)
            yy += 12
        d.text((px, 478), f"{s['n']} • {s['region']}", font=F_SRC, fill=GREY)

    # Grid: the rest of the stories, one line each, two columns
    d.text((24, 498), "AROUND THE WORLD — THE DAY IN BRIEF", font=F_SECTION, fill=INK)
    d.line([24, 514, 1000, 514], fill=INK, width=1)
    grid = by_role["grid"]
    for idx, s in enumerate(grid):
        col = idx % 2
        row = idx // 2
        gx = 24 + col * 488
        gy = 520 + row * 17
        num = f"{s['n']:>2}."
        d.text((gx, gy), num, font=F_GRID_NUM, fill=RED)
        head = truncate(d, s["headline"], F_GRID, 474 - 30)
        d.text((gx + 28, gy), head, font=F_GRID, fill=INK)

    # Schematic world map with numbered dots
    d.text((24, 800), "WHERE IT HAPPENED", font=F_SECTION, fill=INK)
    d.line([24, 816, 1000, 816], fill=INK, width=1)
    continents = [
        [(70, 830), (180, 822), (260, 835), (250, 870), (180, 895), (110, 890), (60, 860)],
        [(270, 899), (320, 894), (340, 919), (310, 944), (275, 929)],
        [(470, 842), (530, 836), (545, 859), (510, 872), (475, 864)],
        [(480, 876), (540, 872), (560, 904), (530, 939), (495, 929), (475, 899)],
        [(560, 836), (760, 832), (900, 849), (930, 879), (850, 899),
         (700, 904), (600, 884), (555, 862)],
        [(830, 914), (890, 909), (905, 929), (860, 939), (835, 929)],
    ]
    for poly in continents:
        d.polygon(poly, fill=MAP_FILL, outline=MAP_LINE)
    dots = {1: (496, 860), 2: (948, 838), 3: (562, 879), 4: (532, 840),
            5: (520, 904), 6: (700, 874), 7: (830, 859), 8: (170, 869),
            9: (400, 919)}
    for num, (dx, dy) in sorted(dots.items()):
        d.ellipse([dx - 10, dy - 10, dx + 10, dy + 10], fill=RED, outline=(255, 255, 255), width=2)
        d.text((dx, dy - 1), str(num), font=F_DOT, fill=(255, 255, 255), anchor="mm")
    d.text((24, 928), "1–9: the day's drawn scenes, numbered as in the captions above.",
           font=F_SRC, fill=GREY)

    # Footer: date-check box
    d.rectangle([24, 948, 1000, 1004], fill=YELLOW, outline=INK, width=1)
    check_lines = wrap(d, "DATE CHECK — " + data["date_check"], F_DATE, 952 - 90)
    yy = 956
    for line in check_lines[:2]:
        d.text((36, yy), line, font=F_DATE, fill=INK)
        yy += 14
    d.text((36, 986), "Sources: BBC • Reuters • AP • Al Jazeera • NASA • Copernicus — "
                      "outlet named beside each story.",
           font=F_SRC, fill=GREY)
    return img


def main():
    data = json.loads((HERE / "stories.json").read_text())
    img = render(data)
    out = HERE / "entry.png"
    img.save(out, format="PNG")
    print("wrote", out, img.size, out.stat().st_size, "bytes")


if __name__ == "__main__":
    main()
