"""Front page for make.fun bounty news-image-20261126.

A newspaper front page summing up Thursday 26 November 2026, drawn
with Pillow. All six stories were verified against news reports of
that day:

  - Trump proposes new Section 301 tariffs on dozens of countries
    after the Supreme Court struck down the original tariffs: China
    from 20% up to 40%, the EU 15% up to 25%; US inflation 3.8%
    in October.
  - Russia approves a record post-Soviet military budget, about
    $606B for 2027-2029, $208.9B in 2027 alone.
  - The FCC clears SpaceX to launch one million orbital satellites
    for orbital AI data centres, first deployment by 2033.
  - Solomon Islands signs a security treaty with Australia, which
    becomes its preferred security partner, backed by A$740M in
    grants and loans.
  - Germany's Merz warns Moscow's ambitions reach beyond Ukraine;
    Berlin raises defence spending 30% and gives EUR 11.6B to Kyiv
    in 2027.
  - Eisenkot secures the first Israeli coalition agreement, 48 of
    120 Knesset seats, with a 6 December deadline to form a
    government.
  - Also: UK steps up drone precautions at RAF airbases; judges
    recommend dropping the Netanyahu bribery case.

Output: entry.png, 1024x1024, well under 1 MiB.
"""

from PIL import Image, ImageDraw, ImageFont

PAGE_W, PAGE_H = 1024, 1024
PAPER = (250, 246, 238)
NAVY = (13, 36, 66)
NAVY_DARK = (20, 26, 40)
GOLD = (232, 184, 75)
RED = (178, 34, 34)
DARKRED = (140, 22, 22)
INK = (24, 24, 24)
BODY_GREY = (60, 60, 60)
GREY = (92, 92, 92)
WHITE = (255, 255, 255)
TEAL = (18, 110, 130)
SKY = (126, 190, 214)
SEA = (24, 84, 122)
CARD_LINE = (200, 192, 176)

FONTS = "/usr/share/fonts/truetype/dejavu/"


def serif_bold(size):
    return ImageFont.truetype(FONTS + "DejaVuSerif-Bold.ttf", size)


def serif(size):
    return ImageFont.truetype(FONTS + "DejaVuSerif.ttf", size)


def sans_bold(size):
    return ImageFont.truetype(FONTS + "DejaVuSans-Bold.ttf", size)


def sans(size):
    return ImageFont.truetype(FONTS + "DejaVuSans.ttf", size)


def wrap_text(draw, text, font, max_width):
    """Greedy word wrap; returns a list of lines fitting max_width."""
    words = text.split()
    lines, current = [], ""
    for word in words:
        trial = (current + " " + word).strip()
        if draw.textlength(trial, font=font) <= max_width:
            current = trial
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def draw_para(draw, x, y, text, font, max_width, fill, leading=None):
    """Draw a wrapped paragraph; returns (y_after, line_count)."""
    lines = wrap_text(draw, text, font, max_width)
    step = leading or int(font.size * 1.28)
    for line in lines:
        draw.text((x, y), line, font=font, fill=fill)
        y += step
    return y, len(lines)


def shrink_to_fit(draw, text, make_font, max_width, max_lines, start_size):
    """Shrink the font until the text fits in max_lines at max_width."""
    size = start_size
    while size > 12:
        font = make_font(size)
        if len(wrap_text(draw, text, font, max_width)) <= max_lines:
            return font, wrap_text(draw, text, font, max_width)
        size -= 2
    font = make_font(size)
    return font, wrap_text(draw, text, font, max_width)


def card(draw, box, fill=WHITE, outline=CARD_LINE, width=2):
    draw.rectangle(box, fill=fill, outline=outline, width=width)


def story(draw, x, y, width, kicker, kicker_fill, headline,
          headline_size, body, body_size, head_lines=2, body_lines=3):
    """Kicker + headline + body block. Returns the y below the block."""
    draw.text((x, y), kicker, font=sans_bold(15), fill=kicker_fill)
    y += 22
    font, lines = shrink_to_fit(draw, headline, serif_bold, width,
                                head_lines, headline_size)
    for line in lines:
        draw.text((x, y), line, font=font, fill=INK)
        y += int(font.size * 1.12)
    y += 4
    font, lines = shrink_to_fit(draw, body, sans, width, body_lines,
                                body_size)
    for line in lines:
        draw.text((x, y), line, font=font, fill=BODY_GREY)
        y += int(font.size * 1.28)
    return y


# ---------- illustrations ----------

def pic_ship(draw, box):
    """Container ship on the sea with a red tariff tag."""
    x0, y0, x1, y1 = box
    draw.rectangle(box, fill=SKY)
    draw.rectangle([x0, y0 + 96, x1, y1], fill=SEA)
    # containers in a row on deck
    cols = [(178, 52, 44), (232, 184, 75), (46, 120, 80),
            (24, 66, 120), (30, 140, 140)]
    heights = [44, 54, 48, 58, 64]
    for i, col in enumerate(cols):
        cx = x0 + 30 + i * 56
        h = heights[i]
        draw.rectangle([cx, y0 + 78 - h, cx + 48, y0 + 78],
                       fill=col, outline=(30, 30, 30), width=2)
    # hull
    draw.polygon([(x0 + 14, y0 + 78), (x1 - 14, y0 + 78),
                  (x1 - 44, y0 + 112), (x0 + 44, y0 + 112)],
                 fill=(40, 44, 52))
    # bridge tower on the right
    draw.rectangle([x1 - 96, y0 + 30, x1 - 52, y0 + 78],
                   fill=(230, 230, 230), outline=(30, 30, 30), width=2)
    draw.rectangle([x1 - 90, y0 + 38, x1 - 58, y0 + 54], fill=(60, 90, 120))
    # tariff tag
    draw.rounded_rectangle([x0 + 14, y0 + 12, x0 + 178, y0 + 50], radius=8,
                           fill=RED, outline=WHITE, width=2)
    draw.text((x0 + 26, y0 + 19), "20-40% TARIFF", font=sans_bold(17),
              fill=WHITE)


def pic_budget(draw, box):
    """Ascending budget bars; the last one gold with a red star."""
    x0, y0, x1, y1 = box
    draw.rectangle(box, fill=NAVY_DARK)
    draw.text((x0 + 16, y0 + 12), "$606B", font=sans_bold(34), fill=WHITE)
    draw.text((x0 + 16, y0 + 52), "2027-2029", font=sans_bold(16),
              fill=(170, 180, 200))
    heights = [20, 28, 36, 44, 52]
    base = y1 - 8
    for i, h in enumerate(heights):
        bx = x0 + 22 + i * 58
        fill = GOLD if i == len(heights) - 1 else (64, 96, 140)
        draw.rectangle([bx, base - h, bx + 42, base], fill=fill,
                       outline=(140, 160, 190), width=2)
    # red star above the tallest bar
    sx, sy = x0 + 22 + 4 * 58 + 21, base - 52 - 16
    star = [(sx, sy - 12), (sx + 4, sy - 3), (sx + 13, sy - 3),
            (sx + 6, sy + 3), (sx + 9, sy + 12), (sx, sy + 6),
            (sx - 9, sy + 12), (sx - 6, sy + 3), (sx - 13, sy - 3),
            (sx - 4, sy - 3)]
    draw.polygon(star, fill=RED)


def pic_orbit(img, draw, box):
    """Earth arc first, then the orbit ring, rocket and satellites.

    Drawn on a layer the size of the box so the wide Earth arc is
    clipped to the illustration and cannot spill onto the text below.
    """
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    layer = Image.new("RGB", (w, h), (16, 20, 36))
    ld = ImageDraw.Draw(layer)
    # stars
    for sx, sy in ((30, 14), (90, 30), (190, 10), (260, 26), (330, 16),
                   (400, 32), (140, 44), (300, 48)):
        ld.ellipse([sx - 2, sy - 2, sx + 2, sy + 2], fill=WHITE)
    # Earth: wide shallow arc, drawn FIRST
    ld.pieslice([-60, h - 58, w + 60, h + 150], 180, 360,
                fill=(36, 96, 160))
    ld.ellipse([60, h - 30, 150, h - 8], fill=(46, 140, 90))
    ld.ellipse([280, h - 34, 380, h - 10], fill=(46, 140, 90))
    # orbit ring
    cx, cy = w // 2, 66
    ld.ellipse([cx - 190, cy - 26, cx + 190, cy + 26],
               outline=(180, 200, 220), width=2)
    # satellites on the ring
    for sx, sy in ((cx - 150, cy - 18), (cx + 120, cy - 24),
                   (cx + 165, cy + 8), (cx - 60, cy + 22)):
        ld.rectangle([sx - 12, sy - 5, sx + 12, sy + 5],
                     fill=(200, 205, 210), outline=(120, 125, 135), width=1)
        ld.line([(sx - 18, sy), (sx - 12, sy)], fill=(150, 160, 170), width=2)
        ld.line([(sx + 12, sy), (sx + 18, sy)], fill=(150, 160, 170), width=2)
    # rocket standing on the arc, drawn LAST so it stays visible
    rx = cx - 8
    ld.polygon([(rx + 8, 34), (rx, 62), (rx + 16, 62)], fill=(230, 230, 235))
    ld.rectangle([rx, 62, rx + 16, 88], fill=(200, 60, 50))
    ld.polygon([(rx, 88), (rx + 8, 104), (rx + 16, 88)], fill=(255, 170, 40))
    ld.rectangle([rx + 4, 70, rx + 12, 80], fill=(180, 210, 235))
    img.paste(layer, (x0, y0))


def pic_island(draw, box):
    """Tropical island with a palm, a sun and a shield badge."""
    x0, y0, x1, y1 = box
    draw.rectangle(box, fill=(150, 200, 230))
    # sun
    draw.ellipse([x1 - 62, y0 + 10, x1 - 18, y0 + 54], fill=(255, 205, 80))
    # sea
    draw.rectangle([x0, y0 + 82, x1, y1], fill=(24, 110, 150))
    draw.line([(x0 + 10, y0 + 94), (x1 - 10, y0 + 94)], fill=(140, 200, 230),
              width=3)
    # sand island, kept inside the illustration box
    draw.ellipse([x0 + 40, y0 + 70, x1 - 40, y0 + 100], fill=(238, 214, 150))
    # palm trunk and fronds
    tx, ty = x0 + 110, y0 + 96
    draw.line([(tx, ty), (tx + 6, ty - 34)], fill=(120, 84, 40), width=5)
    for dx, dy in ((-26, -40), (-14, -46), (0, -48), (14, -44), (26, -38)):
        draw.line([(tx + 6, ty - 34), (tx + 6 + dx, ty - 34 + dy)],
                  fill=(40, 130, 70), width=4)
    # shield with a check
    sx, sy = x1 - 78, y0 + 66
    draw.polygon([(sx, sy), (sx + 26, sy), (sx + 26, sy + 18),
                  (sx + 13, sy + 30), (sx, sy + 18)], fill=NAVY,
                 outline=GOLD, width=2)
    draw.line([(sx + 5, sy + 13), (sx + 11, sy + 19), (sx + 21, sy + 7)],
              fill=GOLD, width=3)


def pic_skyline(draw, box):
    """City skyline under a warning triangle."""
    x0, y0, x1, y1 = box
    draw.rectangle(box, fill=(196, 214, 228))
    # buildings
    specs = [(x0 + 14, 58, 74), (x0 + 66, 44, 88), (x0 + 122, 64, 64),
             (x0 + 186, 40, 88), (x0 + 238, 56, 76)]
    for bx, bw, bh in specs:
        draw.rectangle([bx, y1 - bh, bx + bw, y1], fill=(70, 80, 96))
        for wy in range(y1 - bh + 10, y1 - 8, 16):
            for wx in range(bx + 8, bx + bw - 8, 14):
                draw.rectangle([wx, wy, wx + 6, wy + 8], fill=(232, 200, 90))
    # warning triangle hanging top-right
    tx, ty = x1 - 62, y0 + 14
    draw.polygon([(tx, ty), (tx + 34, ty), (tx + 17, ty + 30)],
                 fill=(255, 200, 40), outline=(160, 110, 20), width=2)
    draw.text((tx + 13, ty + 8), "!", font=sans_bold(16), fill=(120, 60, 0))
    # small drone dot with a circle
    draw.ellipse([x0 + 150, y0 + 12, x0 + 162, y0 + 24],
                 outline=(90, 90, 100), width=2)
    draw.ellipse([x0 + 154, y0 + 16, x0 + 158, y0 + 20], fill=(90, 90, 100))


def pic_parliament(draw, box):
    """Domed parliament building with a check banner."""
    x0, y0, x1, y1 = box
    draw.rectangle(box, fill=(238, 230, 210))
    # dome
    cx = (x0 + x1) // 2
    draw.pieslice([cx - 52, y0 + 8, cx + 52, y0 + 88], 180, 360,
                  fill=(200, 164, 80))
    draw.rectangle([cx - 52, y0 + 48, cx + 52, y0 + 58], fill=(180, 144, 70))
    # columns
    for i in range(5):
        colx = x0 + 26 + i * 56
        draw.rectangle([colx, y0 + 58, colx + 18, y1 - 16],
                       fill=(245, 242, 230), outline=(200, 190, 170), width=1)
    draw.rectangle([x0 + 14, y1 - 16, x1 - 14, y1 - 8], fill=(200, 190, 170))
    # banner with a check
    draw.rectangle([cx - 66, y0 + 66, cx + 66, y0 + 92], fill=NAVY)
    draw.line([(cx - 22, y0 + 79), (cx - 8, y0 + 87), (cx + 22, y0 + 71)],
              fill=GOLD, width=4)


# ---------- page ----------

def build(out_path="entry.png"):
    img = Image.new("RGB", (PAGE_W, PAGE_H), PAPER)
    d = ImageDraw.Draw(img)

    # masthead
    d.rectangle([0, 0, PAGE_W, 140], fill=NAVY)
    title = "THE WORLD IN ONE DAY"
    tf = serif_bold(62)
    d.text(((PAGE_W - d.textlength(title, font=tf)) / 2, 14), title,
           font=tf, fill=WHITE)
    date = "THURSDAY  ·  26 NOVEMBER 2026"
    df = sans_bold(29)
    d.text(((PAGE_W - d.textlength(date, font=df)) / 2, 90), date,
           font=df, fill=GOLD)
    d.rectangle([0, 140, PAGE_W, 147], fill=GOLD)

    # --- lead story: new US tariffs ---
    card(d, (28, 162, 996, 436))
    pic_ship(d, (44, 178, 380, 420))
    story(d, 404, 182, 576,
          "UNITED STATES  ·  TRADE", RED,
          "TRUMP UNVEILS NEW TARIFFS", 42,
          "New Section 301 duties on dozens of countries after the "
          "Supreme Court struck down the original tariffs: China from "
          "20% up to 40%, the EU 15% up to 25%. US inflation hit 3.8% "
          "in October.", 20)

    # --- row 2: two panels ---
    card(d, (28, 452, 500, 712))
    pic_budget(d, (44, 468, 484, 572))
    story(d, 44, 582, 440,
          "RUSSIA  ·  DEFENCE", DARKRED,
          "RUSSIA'S RECORD WAR BUDGET", 26,
          "Moscow approves about $606B for 2027-2029 — $208.9B in 2027 "
          "alone — the biggest military budget since the Soviet era.",
          17, body_lines=2)

    card(d, (524, 452, 996, 712))
    pic_orbit(img, d, (540, 468, 980, 572))
    story(d, 540, 582, 440,
          "SPACE  ·  SPACEX", TEAL,
          "A MILLION SATELLITES", 26,
          "The FCC clears SpaceX to launch one million orbital "
          "satellites — orbital AI data centres, first deployment "
          "by 2033.", 17, body_lines=2)

    # --- row 3: three panels ---
    boxes = [(28, 728, 340, 952), (356, 728, 668, 952),
             (684, 728, 996, 952)]
    pictures = [pic_island, pic_skyline, pic_parliament]
    items = [
        ("PACIFIC  ·  SECURITY", TEAL,
         "SOLOMONS SIGNS WITH CANBERRA",
         "Australia becomes the preferred security partner in a treaty "
         "backed by A$740M in grants and loans."),
        ("GERMANY  ·  EUROPE", (24, 66, 120),
         "MERZ: RUSSIA WANTS MORE",
         "Berlin warns Moscow's ambitions reach beyond Ukraine, raising "
         "defence 30% and EUR 11.6B for Kyiv in 2027."),
        ("ISRAEL  ·  POLITICS", DARKRED,
         "ISRAEL COALITION DEAL",
         "Eisenkot secures the first coalition agreement — 48 of 120 "
         "Knesset seats — with a 6 December deadline."),
    ]
    for (bx0, by0, bx1, by1), pic, (kick, kcol, head, body) in zip(
            boxes, pictures, items):
        card(d, (bx0, by0, bx1, by1))
        pic(d, (bx0 + 14, by0 + 12, bx1 - 14, by0 + 104))
        story(d, bx0 + 14, by0 + 116, bx1 - bx0 - 28,
              kick, kcol, head, 20, body, 15,
              head_lines=2, body_lines=2)

    # --- footer ticker ---
    d.rectangle([0, 964, PAGE_W, PAGE_H], fill=NAVY)
    ticker = ("ALSO ON 26 NOVEMBER  —  UK steps up drone precautions at RAF "
              "airbases  •  Judges recommend dropping the Netanyahu bribery "
              "case  •  Tariff rates: China 20% up to 40%, EU 15% up to 25%")
    tfont = sans(16)
    lines = wrap_text(d, ticker, tfont, PAGE_W - 56)
    assert len(lines) <= 2, f"ticker wraps to {len(lines)} lines"
    draw_para(d, 28, 972, ticker, tfont, PAGE_W - 56, (220, 225, 230))
    img.save(out_path, optimize=True)
    print("saved", out_path, img.size)


if __name__ == "__main__":
    build()
