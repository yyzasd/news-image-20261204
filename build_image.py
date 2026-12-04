#!/usr/bin/env python3
"""Draw the 4 December 2026 world-news front page (1024x1024 PNG).

Every story below was checked against a real news report dated
4 December 2026 (Reuters, Nikkei Asia, GMA News, Dawn, Apple Newsroom,
Indian press round-ups of the day). Layout: newspaper front page --
masthead, one lead story, then 12 stories in a 3 x 4 grid.
"""
import textwrap

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 234)
INK = (18, 18, 18)
RED = (178, 34, 34)
BLUE = (27, 58, 88)
GREY = (90, 86, 78)
RULE = (60, 58, 52)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF_REG = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    """Greedy word wrap returning a list of lines fitting `width` px."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


# (kicker, headline, summary, icon key, accent colour)
STORIES = [
    ("UKRAINE",
     "Russian strike hits Kyiv mall; four killed",
     "Third straight day of daytime strikes on the capital as attacks across Ukraine kill dozens.",
     "blast", (178, 34, 34)),
    ("UNITED STATES",
     "Senate grills Nvidia chief Huang on China chips",
     "Huang concedes Nvidia chips were probably smuggled to China; pressed on affair with alleged spy.",
     "chip", (27, 58, 88)),
    ("UNITED STATES",
     "Senate clears Epstein files bill for Trump",
     "Bill to force release of more Epstein records passes unanimously after House vote of 419-4.",
     "doc", (90, 60, 20)),
    ("INDIA",
     "Parliament passes women's quota bills",
     "Delimitation and women's reservation bills clear both Houses; Lok Sabha seats set to expand.",
     "parl", (34, 100, 60)),
    ("SUDAN",
     "UAE quits Quad peace group on Sudan",
     "Abu Dhabi walks out with immediate effect, citing no consensus on a ceasefire and civilian rule.",
     "hand", (120, 60, 140)),
    ("CLIMATE",
     "Strongest El Nino on record set to peak",
     "UN warns the phenomenon peaks in December-January, with impacts lasting long after.",
     "sun", (200, 120, 20)),
    ("AFRICA",
     "UN seeks $2.8bn to fight hunger in Africa",
     "Guterres appeals for aid as famine and malnutrition threaten the Horn of Africa.",
     "wheat", (160, 130, 40)),
    ("TURKEY",
     "Magnitude 5.5 quake shakes central Turkey",
     "Tremor strikes Corum province, disaster agency reports; no major damage yet confirmed.",
     "quake", (100, 100, 100)),
    ("NEPAL",
     "Nepal declares 3,915 flood missing dead",
     "August flash floods toll now 5,366, including 213 Indian nationals, disaster authority says.",
     "wave", (20, 110, 160)),
    ("CHESS",
     "Gukesh draws Game 7, still trails Sindarov",
     "World champion holds with black in Geneva; challenger leads 4.5-2.5 at the halfway mark.",
     "knight", (60, 60, 60)),
    ("CRICKET",
     "Abhishek's 140 powers record T20 match",
     "Punjab post 326/7; the 582-run game with Mumbai is the highest aggregate in men's T20 history.",
     "bat", (34, 120, 34)),
    ("TECHNOLOGY",
     "Apple names 17 App Store Award winners",
     "(Not Boring) Camera is iPhone App of the Year; BALL x PIT takes iPhone Game of the Year.",
     "apple", (180, 40, 90)),
]

LEAD = ("KYIV UNDER FIRE",
        "Russian missile hits Kyiv shopping mall, killing four",
        "Third straight day of daytime strikes on Kyiv; the toll from three days of Russian attacks passes 30.")


def draw_icon(d, key, x, y, s, color):
    """Small pictogram drawn with primitives, inside an s x s box."""
    if key == "blast":  # explosion starburst
        cx, cy = x + s // 2, y + s // 2
        for k in range(8):
            import math
            a = k * math.pi / 4
            d.line([cx, cy, cx + int(0.48 * s * math.cos(a)),
                    cy + int(0.48 * s * math.sin(a))], fill=color, width=3)
        d.ellipse([cx - s // 5, cy - s // 5, cx + s // 5, cy + s // 5], fill=color)
    elif key == "chip":
        d.rectangle([x + s // 6, y + s // 6, x + 5 * s // 6, y + 5 * s // 6],
                    outline=color, width=3)
        d.rectangle([x + s // 3, y + s // 3, x + 2 * s // 3, y + 2 * s // 3],
                    fill=color)
        for i in range(3):
            px = x + s // 4 + i * s // 4
            py = y + s // 4 + i * s // 4
            d.line([px, y, px, y + s // 6], fill=color, width=2)
            d.line([px, y + 5 * s // 6, px, y + s], fill=color, width=2)
            d.line([x, py, x + s // 6, py], fill=color, width=2)
            d.line([x + 5 * s // 6, py, x + s, py], fill=color, width=2)
    elif key == "doc":
        d.rectangle([x + s // 4, y + s // 10, x + 3 * s // 4, y + 9 * s // 10],
                    outline=color, width=3)
        for i in range(3):
            yy = y + s // 4 + i * s // 5
            d.line([x + s // 3, yy, x + 2 * s // 3, yy], fill=color, width=2)
    elif key == "parl":
        d.rectangle([x + s // 6, y + s // 6, x + 5 * s // 6, y + s // 3],
                    fill=color)
        for i in range(3):
            cx = x + s // 4 + i * s // 4
            d.rectangle([cx - 2, y + s // 3, cx + 2, y + 3 * s // 4],
                        fill=color)
        d.rectangle([x + s // 6, y + 3 * s // 4, x + 5 * s // 6, y + 5 * s // 6],
                    fill=color)
    elif key == "hand":  # flag on a pole
        d.line([x + s // 5, y + s // 10, x + s // 5, y + 9 * s // 10],
               fill=color, width=3)
        d.polygon([(x + s // 5, y + s // 10), (x + 4 * s // 5, y + s // 4),
                   (x + s // 5, y + 2 * s // 5)], fill=color)
    elif key == "sun":
        cx, cy = x + s // 2, y + s // 2
        d.ellipse([cx - s // 4, cy - s // 4, cx + s // 4, cy + s // 4],
                  fill=color)
        for k in range(8):
            import math
            a = k * math.pi / 4
            d.line([cx + int(0.32 * s * math.cos(a)), cy + int(0.32 * s * math.sin(a)),
                    cx + int(0.48 * s * math.cos(a)), cy + int(0.48 * s * math.sin(a))],
                   fill=color, width=3)
    elif key == "wheat":
        d.line([x + s // 2, y + s, x + s // 2, y + s // 5], fill=color, width=3)
        for i in range(3):
            yy = y + s // 4 + i * s // 5
            d.line([x + s // 2, yy, x + s // 5, yy - s // 8], fill=color, width=2)
            d.line([x + s // 2, yy, x + 4 * s // 5, yy - s // 8], fill=color, width=2)
    elif key == "quake":
        pts = [(x + s // 10, y + s // 2), (x + 3 * s // 10, y + s // 4),
               (x + s // 2, y + 3 * s // 4), (x + 7 * s // 10, y + s // 4),
               (x + 9 * s // 10, y + s // 2)]
        d.line(pts, fill=color, width=3, joint="curve")
    elif key == "wave":
        for i in range(2):
            yy = y + s // 3 + i * s // 4
            d.arc([x, yy, x + s // 2, yy + s // 3], start=180, end=360,
                  fill=color, width=3)
            d.arc([x + s // 2, yy, x + s, yy + s // 3], start=180, end=360,
                  fill=color, width=3)
    elif key == "knight":
        d.text((x + s // 6, y - 2), "\u265e", font=font(SANS_B, int(s * 0.85)),
               fill=color)
    elif key == "bat":
        d.line([x + s // 5, y + 4 * s // 5, x + 4 * s // 5, y + s // 5],
               fill=color, width=5)
        d.ellipse([x + 3 * s // 5, y + 3 * s // 5, x + s, y + s], fill=color)
def draw_masthead(d, img):
    f_title = font(SERIF, 64)
    f_date = font(SANS_B, 21)
    f_sub = font(SANS, 18)
    d.text((W // 2, 30), "THE WORLD IN ONE DAY", font=f_title, fill=INK,
           anchor="ma")
    d.text((W // 2, 108), "FRIDAY, 4 DECEMBER 2026", font=f_date, fill=RED,
           anchor="ma")
    d.text((W // 2, 136),
           "The day's most important news from every region and every field",
           font=f_sub, fill=GREY, anchor="ma")
    d.line([28, 168, W - 28, 168], fill=RULE, width=3)
    d.line([28, 174, W - 28, 174], fill=RULE, width=1)


def draw_lead(d, img):
    x0, y0, x1 = 28, 188, W - 28
    kicker, head, summ = LEAD
    d.text((x0, y0), kicker, font=font(SANS_B, 20), fill=RED)
    draw_icon(d, "blast", x1 - 84, y0 + 2, 72, RED)
    lines = wrap(d, head, font(SERIF, 33), x1 - x0 - 100)
    y = y0 + 28
    for ln in lines[:2]:
        d.text((x0, y), ln, font=font(SERIF, 33), fill=INK)
        y += 40
    slines = wrap(d, summ, font(SANS, 19), x1 - x0)
    y += 4
    for ln in slines[:2]:
        d.text((x0, y), ln, font=font(SANS, 19), fill=(50, 48, 44))
        y += 25
    d.line([x0, y + 4, x1, y + 4], fill=RULE, width=2)
    return y + 12  # bottom edge of the lead block


def draw_card(d, box, story):
    x0, y0, x1, y1 = box
    kicker, head, summ, icon, color = story
    d.rectangle([x0, y0, x1, y1], outline=(200, 194, 182), width=1)
    d.rectangle([x0, y0, x1, y0 + 4], fill=color)
    d.text((x0 + 12, y0 + 12), kicker, font=font(SANS_B, 15), fill=color)
    draw_icon(d, icon, x1 - 44, y0 + 8, 30, color)
    lines = wrap(d, head, font(SANS_B, 19), (x1 - x0) - 24)
    y = y0 + 42
    for ln in lines[:2]:
        d.text((x0 + 12, y), ln, font=font(SANS_B, 19), fill=INK)
        y += 23
    slines = wrap(d, summ, font(SANS, 14), (x1 - x0) - 24)
    y += 2
    for ln in slines[:3]:
        d.text((x0 + 12, y), ln, font=font(SANS, 14), fill=(58, 56, 50))
        y += 18


def draw_footer(d, y):
    d.line([28, y, W - 28, y], fill=RULE, width=1)
    d.text((W // 2, y + 8), "13 stories  |  Sources: Reuters, Nikkei Asia, GMA News, Dawn, Apple Newsroom",
           font=font(SANS, 15), fill=GREY, anchor="ma")


def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    draw_masthead(d, img)
    gy0 = draw_lead(d, img)
    cols, rows = 3, 4
    gx0 = 28
    cw = (W - 56 - (cols - 1) * 12) // cols
    ch = 150
    for i, story in enumerate(STORIES):
        r, c = divmod(i, cols)
        x0 = gx0 + c * (cw + 12)
        y0 = gy0 + r * (ch + 8)
        draw_card(d, (x0, y0, x0 + cw, y0 + ch), story)
    draw_footer(d, gy0 + rows * (ch + 8) + 2)
    return img


if __name__ == "__main__":
    import sys
    out = sys.argv[1] if len(sys.argv) > 1 else "entry.png"
    img = build()
    img.save(out, "PNG", optimize=True)
    print("saved", out, img.size)

