"""Render The Monday Globe front page for Monday 7 December 2026.

Local build tool only (uses Pillow). The graded entrypoint main.py is
stdlib-only and ships the finished PNG bytes produced here.
"""
from PIL import Image, ImageDraw, ImageFont
import textwrap

W = H = 1024
PAPER = (247, 242, 231)
INK = (20, 20, 20)
RED = (176, 28, 28)
NAVY = (22, 48, 84)
MUTED = (92, 86, 76)
RULE = (60, 55, 48)
CARD = (255, 252, 245)

SERIF_B = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf"
SANS_B = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    words, lines, cur = text.split(), [], ""
    for word in words:
        trial = f"{cur} {word}".strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def block(draw, x, y, text, fnt, width, fill=INK, leading=4):
    for line in wrap(draw, text, fnt, width):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += fnt.size + leading
    return y


def scene_lead(draw, x, y, w, h):
    """Balochistan hills, a mine headframe and smoke over the site."""
    draw.rectangle([x, y, x + w, y + h], fill=(238, 205, 160))
    draw.ellipse([x + w - 92, y + 22, x + w - 34, y + 80], fill=(224, 122, 42))
    # distant and near ridges
    draw.polygon([(x, y + 150), (x + 90, y + 78), (x + 190, y + 138),
                  (x + 285, y + 70), (x + w, y + 145), (x + w, y + h), (x, y + h)],
                 fill=(166, 106, 66))
    draw.polygon([(x, y + 205), (x + 120, y + 140), (x + 245, y + 198),
                  (x + w, y + 150), (x + w, y + h), (x, y + h)],
                 fill=(112, 70, 44))
    # mine headframe
    cx = x + 150
    base = y + h - 28
    draw.line([(cx - 52, base), (cx, y + 118), (cx + 52, base)], fill=INK, width=7)
    draw.line([(cx - 34, base - 42), (cx + 34, base - 42)], fill=INK, width=5)
    draw.rectangle([cx - 16, y + 104, cx + 16, y + 132], fill=INK)
    draw.rectangle([x + 235, base - 44, x + 330, base], fill=(70, 52, 40))
    draw.polygon([(x + 228, base - 44), (x + 282, base - 72), (x + 337, base - 44)],
                 fill=(48, 38, 30))
    # smoke puffs
    for i, (dx, dy, r) in enumerate([(282, 150, 20), (300, 122, 26), (326, 92, 32)]):
        draw.ellipse([x + dx - r, y + dy - r, x + dx + r, y + dy + r],
                     fill=(96, 90, 86) if i else (70, 64, 60))
    draw.rectangle([x, y, x + w, y + h], outline=INK, width=3)


def icon(draw, kind, x, y):
    """Small supporting scene mark for a card, drawn in a 44x34 box."""
    if kind == "strike":
        draw.polygon([(x + 4, y + 30), (x + 22, y + 4), (x + 40, y + 30)], fill=RED)
        draw.ellipse([x + 16, y + 18, x + 28, y + 30], fill=(240, 160, 60))
    elif kind == "tower":
        draw.polygon([(x + 16, y + 32), (x + 22, y + 2), (x + 28, y + 32)], fill=NAVY)
        draw.ellipse([x + 18, y + 10, x + 26, y + 18], fill=PAPER)
        draw.line([(x + 2, y + 32), (x + 42, y + 32)], fill=INK, width=3)
    elif kind == "vote":
        draw.rectangle([x + 6, y + 14, x + 38, y + 32], fill=NAVY)
        draw.rectangle([x + 14, y + 2, x + 30, y + 16], fill=CARD, outline=INK, width=2)
        draw.line([(x + 18, y + 9), (x + 21, y + 13), (x + 27, y + 5)], fill=RED, width=3)
    elif kind == "power":
        draw.polygon([(x + 24, y + 2), (x + 10, y + 20), (x + 20, y + 20),
                      (x + 16, y + 32), (x + 34, y + 14), (x + 23, y + 14)], fill=(224, 150, 30))
    elif kind == "plane":
        draw.polygon([(x + 2, y + 20), (x + 42, y + 8), (x + 34, y + 18),
                      (x + 42, y + 28), (x + 14, y + 24)], fill=NAVY)
        draw.line([(x + 2, y + 30), (x + 42, y + 30)], fill=(70, 130, 170), width=3)
    else:  # flood
        for i in range(3):
            yy = y + 12 + i * 8
            pts = [(x + j * 6, yy + (3 if j % 2 else -3)) for j in range(8)]
            draw.line(pts, fill=(50, 110, 165), width=3)
        draw.polygon([(x + 14, y + 12), (x + 22, y + 2), (x + 30, y + 12)], fill=RED)


CARDS = [
    ("MIDDLE EAST", "strike", "Israel says Hamas military chief killed in Gaza strike",
     "Israel said Nafez Sabih, head of Hamas's al-Qassam Brigades in Gaza, was killed in an overnight strike.",
     "BBC News - 7 Dec 2026"),
    ("SAUDI ARABIA", "tower", "Drone hits Riyadh tower Houthis had named as target",
     "A drone slammed into the 267-metre Faisaliah Tower in Riyadh a day after Yemen's Houthis threatened it and Aramco's HQ. No claim or casualty report was on record.",
     "Reuters - 7 Dec 2026"),
    ("THE GAMBIA", "vote", "Gambia count narrows as Barrow seeks third term",
     "With about 90% counted, President Adama Barrow led Ousainou Darboe 39.1% to 35.2%; no winner was declared. Living costs and youth jobs dominated the vote.",
     "The Alkamba Times - 7 Dec 2026"),
    ("UKRAINE", "power", "Russian strikes wound dozens around Zaporizhzhia",
     "Drone and missile attacks hit several regions and targeted the Kaniv dam; officials put the Zaporizhzhia wounded at 29 to 40 in a day.",
     "Reuters - 7 Dec 2026"),
    ("MALAYSIA", "plane", "Search for missing flight MH370 resumes",
     "Families said the hunt for the Malaysia Airlines jet, missing for over 12 years, resumed on Sunday, renewing hope for answers.",
     "Reuters - 7 Dec 2026"),
    ("ECUADOR", "flood", "El Nino floods leave one dead, three missing",
     "Torrential rain flooded Ecuador's coast, triggered landslides and forced evacuations as a strong El Nino intensified.",
     "Al Jazeera - 7 Dec 2026"),
]


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    d.rectangle([14, 14, W - 15, H - 15], outline=INK, width=3)

    # Masthead
    d.text((W // 2, 26), "THE MONDAY GLOBE", font=font(SERIF_B, 58),
           fill=INK, anchor="ma")
    d.line([(36, 98), (W - 36, 98)], fill=INK, width=4)
    d.line([(36, 105), (W - 36, 105)], fill=RED, width=2)
    d.text((38, 112), "Monday 7 December 2026", font=font(SANS_B, 17), fill=RED)
    d.text((W - 38, 112), "World news in one page", font=font(SANS_B, 17),
           fill=NAVY, anchor="ra")

    # Lead story
    y = 142
    d.text((38, y), "LEAD STORY  -  PAKISTAN", font=font(SANS_B, 16), fill=RED)
    y = block(d, 38, y + 24, "Eight hostages killed in attack on Reko Diq gold mine",
              font(SERIF_B, 40), 545, leading=2)
    y += 6
    y = block(d, 38, y,
              "Militants exploded a car packed with 2,000 kg of explosives near the "
              "Reko Diq copper-gold project in Balochistan, then seized more than two "
              "dozen hostages. Officials said eight hostages were killed - one "
              "Australian, two South Africans and five Pakistanis - and all attackers died.",
              font(SANS, 18), 545, leading=5)
    d.text((38, y + 8), "Reuters - 7 Dec 2026", font=font(SANS_B, 15), fill=NAVY)
    scene_lead(d, 612, 166, 374, 252)
    d.text((612, 424), "The Reko Diq mine site in Balochistan, illustrated.",
           font=font(SANS, 13), fill=MUTED)

    d.line([(36, 452), (W - 36, 452)], fill=RULE, width=2)

    # Six smaller stories, 3 x 2
    col_w, row_h, x0, y0, gap = 308, 228, 36, 458, 14
    for i, (kicker, kind, head, body, source) in enumerate(CARDS):
        cx = x0 + (i % 3) * (col_w + gap)
        cy = y0 + (i // 3) * (row_h + gap)
        d.rectangle([cx, cy, cx + col_w, cy + row_h], fill=CARD, outline=RULE, width=2)
        d.rectangle([cx, cy, cx + col_w, cy + 6], fill=RED if i % 2 == 0 else NAVY)
        icon(d, kind, cx + col_w - 58, cy + 14)
        d.text((cx + 14, cy + 16), kicker, font=font(SANS_B, 14), fill=RED)
        hy = block(d, cx + 14, cy + 42, head, font(SERIF_B, 22), col_w - 28, leading=2)
        by = block(d, cx + 14, hy + 6, body, font(SANS, 16), col_w - 28, leading=3)
        d.text((cx + 14, cy + row_h - 28), source, font=font(SANS_B, 13), fill=NAVY)

    # Ticker footer
    ty = y0 + 2 * row_h + gap + 12
    d.rectangle([36, ty, W - 36, ty + 52], fill=NAVY)
    d.text((50, ty + 7), "ALSO TODAY", font=font(SANS_B, 14), fill=(255, 210, 90))
    block(d, 50, ty + 26,
          "Bitcoin fell 13.8% to $41,400; S&P 500 down 1.47% at 7,297.  |  "
          "Sri Lanka arrested 120 in a scam crackdown.  |  MI6 chief warned of AI peril.",
          font(SANS_B, 14), W - 100, fill=(255, 255, 255), leading=2)

    img.save("entry.png", optimize=True)
    print("wrote entry.png", img.size)


if __name__ == "__main__":
    main()
