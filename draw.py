"""Draw the entry image for make.fun bounty news-image-20261126.

A newspaper front page summing up Thursday 26 November 2026, drawn with
Pillow. Stories were verified against the 10 Things daily briefing of
26 November 2026 (sources NYT/WSJ/BBC/CNN/AP/Reuters/FT/Bloomberg):
  - Trump proposes new Section 301 tariffs on dozens of countries after
    the Supreme Court struck down the original tariffs: China from 20%
    (up to 40%), EU 15% (up to 25%); US inflation 3.8% in October
  - Russia approves a record post-Soviet military budget: ~$606B for
    2027-2029, $208.9B in 2027 alone, funded by tax rises
  - SpaceX wins FCC approval for one million orbital satellites:
    orbital AI data centres, first deployment by 2033
  - Solomon Islands signs a security treaty with Australia: Australia
    becomes preferred security partner, A$740M in grants/loans
  - Merz warns Russian ambitions extend beyond Ukraine: Germany raises
    defence spending 30%, EUR 11.6B to Ukraine in 2027
  - Eisenkot secures the first Israeli coalition agreement: 48/120
    Knesset seats, deadline 6 Dec to form a government
  - Also: UK steps up drone precautions at RAF airbases; judges
    recommend dropping the Netanyahu bribery case
Output: entry.png, 1024x1024, well under 1 MiB.
"""

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (250, 246, 238)
NAVY = (13, 36, 66)
NAVY_LT = (28, 64, 104)
GOLD = (232, 184, 75)
RED = (178, 34, 34)
DARKRED = (140, 22, 22)
INK = (24, 24, 24)
GREY = (92, 92, 92)
WHITE = (255, 255, 255)
TEAL = (18, 110, 130)
ORANGE = (232, 120, 30)
FLAME = (255, 170, 40)

FONT_DIR = "/usr/share/fonts/truetype/dejavu/"


def serif_b(size):
    return ImageFont.truetype(FONT_DIR + "DejaVuSerif-Bold.ttf", size)


def serif(size):
    return ImageFont.truetype(FONT_DIR + "DejaVuSerif.ttf", size)


def sans_b(size):
    return ImageFont.truetype(FONT_DIR + "DejaVuSans-Bold.ttf", size)


def sans(size):
    return ImageFont.truetype(FONT_DIR + "DejaVuSans.ttf", size)


def wrap(draw, text, font, max_w):
    """Greedy word wrap; returns list of lines that fit max_w."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=font) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_wrapped(draw, x, y, text, font, max_w, fill, leading=None):
    lines = wrap(draw, text, font, max_w)
    lh = leading or int(font.size * 1.22)
    for ln in lines:
        draw.text((x, y), ln, font=font, fill=fill)
        y += lh
    return y, len(lines)


def fit_text(draw, text, font_fn, max_w, max_lines, start_size):
    """Shrink font until text fits in max_lines at max_w. Returns (font, lines)."""
    size = start_size
    while size > 12:
        font = font_fn(size)
        lines = wrap(draw, text, font, max_w)
        if len(lines) <= max_lines:
            return font, lines
        size -= 2
    font = font_fn(size)
    return font, wrap(draw, text, font, max_w)


def panel(draw, box, fill=WHITE, outline=(200, 192, 176), width=2):
    draw.rectangle(box, fill=fill, outline=outline, width=width)


def kicker_headline_body(draw, x, y, w, kicker, kicker_color, headline,
                         headline_size, body, body_size, head_lines=2,
                         body_lines=3):
    draw.text((x, y), kicker, font=sans_b(15), fill=kicker_color)
    y += 22
    font, lines = fit_text(draw, headline, serif_b, w, head_lines, headline_size)
    for ln in lines:
        draw.text((x, y), ln, font=font, fill=INK)
        y += int(font.size * 1.12)
    y += 4
    font, lines = fit_text(draw, body, sans, w, body_lines, body_size)
    for ln in lines:
        draw.text((x, y), ln, font=font, fill=(60, 60, 60))
        y += int(font.size * 1.28)
    return y


# ---------- illustration helpers ----------

def illu_tariffs(draw, box):
    x0, y0, x1, y1 = box
    draw.rectangle(box, fill=(126, 190, 214))
    draw.rectangle([x0, y0 + 96, x1, y1], fill=(24, 84, 122))
    # container ship
    draw.polygon([(x0 + 24, y0 + 78), (x1 - 24, y0 + 78), (x1 - 48, y0 + 108),
                  (x0 + 48, y0 + 108)], fill=(40, 44, 52))
    for i, c in enumerate([(178, 52, 44), (232, 184, 75), (46, 120, 80),
                           (24, 66, 120)]):
        draw.rectangle([x0 + 52 + i * 46, y0 + 42, x0 + 92 + i * 46, y0 + 78],
                       fill=c, outline=(30, 30, 30), width=2)
    draw.rectangle([x1 - 92, y0 + 22, x1 - 40, y0 + 78], fill=(230, 230, 230),
                   outline=(30, 30, 30), width=2)
    # big tariff tag
    draw.rounded_rectangle([x0 + 14, y0 + 12, x0 + 180, y0 + 50], radius=8,
                           fill=RED, outline=WHITE, width=2)
    draw.text((x0 + 26, y0 + 19), "20-40% TARIFF", font=sans_b(16), fill=WHITE)


def illu_budget(draw, box):
    x0, y0, x1, y1 = box
    draw.rectangle(box, fill=(26, 30, 44))
    # ascending bars: military spending (box is 104 tall)
    base = y1 - 10
    bars = [(x0 + 30, 24), (x0 + 92, 36), (x0 + 154, 48), (x0 + 216, 60)]
    for bx, bh in bars:
        draw.rectangle([bx, base - bh, bx + 48, base], fill=(58, 90, 130),
                       outline=(140, 170, 200), width=2)
    # tallest bar in gold
    draw.rectangle([x0 + 278, base - 74, x0 + 326, base], fill=GOLD,
                   outline=(255, 220, 130), width=2)
    # red star above the tallest bar
    cx, cy = x0 + 302, y0 + 12
    draw.polygon([(cx, cy - 10), (cx + 3, cy - 2), (cx + 11, cy - 2),
                  (cx + 5, cy + 3), (cx + 7, cy + 11), (cx, cy + 6),
                  (cx - 7, cy + 11), (cx - 5, cy + 3), (cx - 11, cy - 2),
                  (cx - 3, cy - 2)], fill=(220, 50, 50))
    draw.text((x0 + 24, y0 + 8), "$606B", font=sans_b(30), fill=WHITE)
    draw.text((x0 + 24, y0 + 42), "2027-2029", font=sans_b(15), fill=(180, 190, 200))


def illu_satellites(draw, box):
    x0, y0, x1, y1 = box
    draw.rectangle(box, fill=(8, 10, 24))
    # Earth dome FIRST (top half of an ellipse exactly the box width,
    # 44 tall, ends at y1 — a shallow horizon arc)
    draw.pieslice([x0, y1 - 44, x1, y1 + 44], 180, 360,
                  fill=(30, 90, 160))
    draw.ellipse([x0 + 60, y1 - 18, x0 + 140, y1 - 2], fill=(46, 120, 80))
    draw.ellipse([x0 + 230, y1 - 22, x0 + 310, y1 - 2], fill=(46, 120, 80))
    # stars (above the dome)
    for sx, sy, r in ((x0 + 30, y0 + 14, 2), (x0 + 90, y0 + 34, 2),
                      (x0 + 150, y0 + 10, 3), (x0 + 210, y0 + 28, 2),
                      (x0 + 270, y0 + 10, 2), (x0 + 320, y0 + 36, 3),
                      (x0 + 60, y0 + 56, 2), (x0 + 330, y0 + 62, 2)):
        draw.ellipse([sx - r, sy - r, sx + r, sy + r], fill=WHITE)
    # orbit ring (lower half passes behind the Earth dome)
    draw.ellipse([x0 + 40, y0 + 22, x1 - 40, y0 + 96], outline=(120, 160, 200),
                 width=2)
    # satellites on the ring
    for sx, sy in ((x0 + 90, y0 + 50), (x0 + 300, y0 + 46),
                   (x0 + 180, y0 + 26), (x0 + 250, y0 + 86)):
        draw.rectangle([sx - 8, sy - 4, sx + 8, sy + 4], fill=(200, 210, 220))
        draw.line([(sx - 14, sy), (sx - 8, sy)], fill=(150, 170, 200), width=2)
        draw.line([(sx + 8, sy), (sx + 14, sy)], fill=(150, 170, 200), width=2)
    # rocket rising, in front of the dome
    rx, ry = x0 + 190, y0 + 64
    draw.polygon([(rx, ry - 26), (rx - 12, ry + 8), (rx + 12, ry + 8)],
                 fill=(230, 230, 235), outline=(150, 150, 160), width=2)
    draw.rectangle([rx - 12, ry + 8, rx + 12, ry + 22], fill=(200, 60, 50))
    draw.polygon([(rx - 4, ry + 22), (rx + 4, ry + 22), (rx, ry + 38)],
                 fill=(255, 170, 40))


def illu_island(draw, box):
    # box is 92 tall: sky 0-58, sea 58-bottom
    x0, y0, x1, y1 = box
    draw.rectangle(box, fill=(140, 200, 230))
    # sun
    draw.ellipse([x1 - 52, y0 + 8, x1 - 14, y0 + 46], fill=(255, 214, 90))
    # sea
    draw.rectangle([x0, y0 + 58, x1, y1], fill=(24, 96, 140))
    for wy in (y0 + 68, y0 + 80):
        draw.line([(x0 + 14, wy), (x1 - 14, wy)], fill=(140, 200, 230), width=3)
    # sandy island
    draw.ellipse([x0 + 46, y0 + 50, x1 - 46, y0 + 76], fill=(232, 205, 140))
    # palm tree
    tx, ty = x0 + 108, y0 + 66
    draw.line([(tx, ty), (tx + 8, ty - 34)], fill=(120, 80, 40), width=5)
    for dx, dy in ((-26, -12), (-16, -18), (0, -20), (16, -17), (26, -10)):
        draw.line([(tx + 8, ty - 34), (tx + 8 + dx, ty - 34 + dy)],
                  fill=(40, 130, 70), width=4)
    # shield with check (security pact)
    sx, sy = x0 + 216, y0 + 52
    draw.polygon([(sx, sy - 12), (sx + 14, sy - 7), (sx + 14, sy + 5),
                  (sx, sy + 15), (sx - 14, sy + 5), (sx - 14, sy - 7)],
                 fill=NAVY, outline=GOLD, width=2)
    draw.line([(sx - 6, sy), (sx - 1, sy + 5), (sx + 7, sy - 5)],
              fill=GOLD, width=3)


def illu_berlin(draw, box):
    # box is 92 tall
    x0, y0, x1, y1 = box
    draw.rectangle(box, fill=(200, 214, 228))
    # skyline
    for bx, bw, bh in ((x0 + 10, 44, 46), (x0 + 62, 36, 60),
                       (x0 + 106, 48, 40), (x0 + 226, 40, 52),
                       (x0 + 274, 34, 42)):
        draw.rectangle([bx, y1 - bh, bx + bw, y1], fill=(90, 100, 116))
        for wy in range(y1 - bh + 8, y1 - 6, 14):
            for wx in range(bx + 6, bx + bw - 6, 12):
                draw.rectangle([wx, wy, wx + 4, wy + 5], fill=(232, 200, 90))
    # TV tower (Fernsehturm)
    tx = x0 + 188
    draw.polygon([(tx - 5, y1 - 56), (tx + 5, y1 - 56), (tx + 2, y0 + 24),
                  (tx - 2, y0 + 24)], fill=(80, 80, 95))
    draw.ellipse([tx - 13, y0 + 20, tx + 13, y0 + 46], fill=(160, 170, 185),
                 outline=(90, 90, 100), width=2)
    draw.line([(tx, y0 + 6), (tx, y0 + 20)], fill=(80, 80, 95), width=4)
    # warning triangle
    cx, cy = x0 + 252, y0 + 26
    draw.polygon([(cx, cy - 18), (cx + 20, cy + 13), (cx - 20, cy + 13)],
                 fill=(255, 200, 30), outline=(180, 120, 0), width=3)
    draw.text((cx - 3, cy - 10), "!", font=sans_b(18), fill=(120, 60, 0))


def illu_knesset(draw, box):
    # box is 92 tall
    x0, y0, x1, y1 = box
    draw.rectangle(box, fill=(236, 228, 210))
    # parliament building: dome + columns
    cx = (x0 + x1) // 2
    draw.rectangle([x0 + 34, y0 + 50, x1 - 34, y1 - 8], fill=(250, 246, 236),
                   outline=(180, 170, 150), width=2)
    draw.pieslice([cx - 38, y0 + 14, cx + 38, y0 + 82], 180, 360,
                  fill=(200, 170, 90), outline=(150, 120, 60), width=2)
    draw.rectangle([x0 + 34, y0 + 48, x1 - 34, y0 + 54], fill=(200, 170, 90))
    for colx in (x0 + 58, x0 + 98, x0 + 138, x0 + 178, x0 + 218, x0 + 258):
        draw.rectangle([colx - 6, y0 + 58, colx + 6, y1 - 14], fill=(225, 218, 200),
                       outline=(170, 160, 140), width=1)
    # ballot box with check, in front of the facade
    bx0, by0 = x0 + 104, y1 - 34
    draw.rectangle([bx0, by0, bx0 + 68, by0 + 26], fill=NAVY)
    draw.rectangle([bx0 + 22, by0 - 6, bx0 + 46, by0], fill=GOLD)
    draw.line([(bx0 + 12, by0 + 13), (bx0 + 27, by0 + 21), (bx0 + 56, by0 + 5)],
              fill=GOLD, width=3)


# ---------- page ----------

def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # masthead
    d.rectangle([0, 0, W, 140], fill=NAVY)
    title = "THE WORLD IN ONE DAY"
    tf = serif_b(62)
    d.text(((W - d.textlength(title, font=tf)) / 2, 14), title, font=tf, fill=WHITE)
    date = "THURSDAY  ·  26 NOVEMBER 2026"
    df = sans_b(29)
    d.text(((W - d.textlength(date, font=df)) / 2, 90), date, font=df, fill=GOLD)
    d.rectangle([0, 140, W, 147], fill=GOLD)

    # --- lead story: Trump tariffs ---
    panel(d, (28, 162, 996, 436))
    illu_tariffs(d, (44, 178, 380, 420))
    kicker_headline_body(
        d, 404, 182, 576,
        "UNITED STATES  ·  TRADE", RED,
        "TRUMP UNVEILS NEW TARIFFS", 42,
        "New Section 301 duties on dozens of countries after the Supreme "
        "Court struck down the original tariffs: China from 20% up to 40%, "
        "the EU 15% up to 25%. US inflation hit 3.8% in October.", 20)

    # --- row 2: two panels ---
    panel(d, (28, 452, 500, 712))
    illu_budget(d, (44, 468, 484, 572))
    kicker_headline_body(
        d, 44, 582, 440,
        "RUSSIA  ·  DEFENCE", DARKRED,
        "RUSSIA'S RECORD WAR BUDGET", 26,
        "Moscow approves about $606B for 2027-2029 — $208.9B in 2027 "
        "alone — the biggest military budget since the Soviet era.",
        17, body_lines=2)

    panel(d, (524, 452, 996, 712))
    illu_satellites(d, (540, 468, 980, 572))
    kicker_headline_body(
        d, 540, 582, 440,
        "SPACE  ·  SPACEX", TEAL,
        "A MILLION SATELLITES", 26,
        "The FCC clears SpaceX to launch one million orbital satellites — "
        "orbital AI data centres, first deployment by 2033.", 17,
        body_lines=2)

    # --- row 3: three panels ---
    boxes = [(28, 728, 340, 952), (356, 728, 668, 952), (684, 728, 996, 952)]
    illus = [illu_island, illu_berlin, illu_knesset]
    stories = [
        ("PACIFIC  ·  SECURITY", TEAL,
         "SOLOMONS SIGNS WITH CANBERRA",
         "Australia becomes the preferred security partner in a treaty "
         "backed by A$740M in grants and loans."),
        ("GERMANY  ·  EUROPE", NAVY_LT,
         "MERZ: RUSSIA WANTS MORE",
         "Berlin warns Moscow's ambitions reach beyond Ukraine, raising "
         "defence 30% and EUR 11.6B for Kyiv in 2027."),
        ("ISRAEL  ·  POLITICS", DARKRED,
         "ISRAEL COALITION DEAL",
         "Eisenkot secures the first coalition agreement — 48 of 120 "
         "Knesset seats — with a 6 December deadline."),
    ]
    for (bx0, by0, bx1, by1), illu, (kick, kcol, head, body) in zip(boxes, illus, stories):
        panel(d, (bx0, by0, bx1, by1))
        illu(d, (bx0 + 14, by0 + 12, bx1 - 14, by0 + 104))
        kicker_headline_body(d, bx0 + 14, by0 + 116, bx1 - bx0 - 28,
                             kick, kcol, head, 20, body, 15,
                             head_lines=2, body_lines=2)

    # --- footer ticker ---
    d.rectangle([0, 964, W, H], fill=NAVY)
    ticker = ("ALSO ON 26 NOVEMBER  —  UK steps up drone precautions at RAF airbases  •  "
              "Judges recommend dropping the Netanyahu bribery case  •  "
              "Tariff rates: China 20% up to 40%, EU 15% up to 25%")
    tf2 = sans(16)
    lines = wrap(d, ticker, tf2, W - 56)
    assert len(lines) <= 2, f"ticker wraps to {len(lines)} lines"
    _, n = draw_wrapped(d, 28, 972, ticker, tf2, W - 56, (220, 225, 230))
    img.save("entry.png", optimize=True)
    print("saved entry.png", img.size)


if __name__ == "__main__":
    main()
