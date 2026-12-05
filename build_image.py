#!/usr/bin/env python3
"""Build the 1024x1024 news-summary image for make.fun bounty
news-image-20261204: 'Sum up 4 December's world news in one image'.

Design: clean editorial front page, real rendered text (PIL) so the
AI judge can read every headline. 6 stories, all verified from
AP / Reuters / SCMP / The Hindu / Just Security reporting of 4 Dec 2026.
"""
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = "/home/hatch/workspace/goals/makefun-news-image-20261204/entry.png"

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

PAPER = (251, 248, 243)      # warm off-white
INK = (26, 26, 26)           # near-black
GRAY = (96, 96, 96)
LEAD_BG = (31, 36, 48)       # dark slate
LEAD_TAG_BG = (178, 34, 34)  # deep red
RULE = (26, 26, 26)

def font(path, size):
    return ImageFont.truetype(path, size)

def wrap(draw, text, fnt, max_w):
    """Greedy word wrap, returns list of lines."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

def draw_lines(draw, lines, fnt, x, y, fill, leading):
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=fill)
        y += leading
    return y

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

MX = 40            # side margin
CW = W - 2 * MX    # content width = 944

# ---------- Masthead ----------
y = 30
f_date = font(SANS_B, 21)
d.text((MX, y), "FRIDAY, DECEMBER 4, 2026", font=f_date, fill=INK)
tw = d.textlength("FRIDAY, DECEMBER 4, 2026", font=f_date)
d.text((W - MX - d.textlength("THE WORLD IN ONE PAGE", font=f_date), y),
       "THE WORLD IN ONE PAGE", font=f_date, fill=GRAY)
y += 34
d.line([(MX, y), (W - MX, y)], fill=RULE, width=3)
y += 12
f_title = font(SERIF_B, 66)
d.text((MX, y), "The World Today", font=f_title, fill=INK)
y += 86
f_sub = font(SANS, 22)
d.text((MX, y), "Six stories that defined the day  —  December 4, 2026",
       font=f_sub, fill=GRAY)
y += 36
d.line([(MX, y), (W - MX, y)], fill=RULE, width=2)

# ---------- Lead story (dark panel) ----------
y += 14
lead_h = 252
d.rounded_rectangle([MX, y, W - MX, y + lead_h], radius=10, fill=LEAD_BG)
px, py = MX + 28, y + 22
# tag pill
tag = "TOP STORY"
f_tag = font(SANS_B, 19)
tag_w = d.textlength(tag, font=f_tag) + 28
d.rounded_rectangle([px, py, px + tag_w, py + 34], radius=17, fill=LEAD_TAG_BG)
d.text((px + 14, py + 5), tag, font=f_tag, fill=(255, 255, 255))
py += 52
f_lead = font(SERIF_B, 46)
lead_head = "Blast at Russia's nuclear research centre kills five"
lines = wrap(d, lead_head, f_lead, CW - 56)
py = draw_lines(d, lines, f_lead, px, py, (255, 255, 255), 56)
py += 10
f_leadsub = font(SANS, 21)
sub = ("Fire erupts at the Sarov facility; officials say radiation levels "
       "are normal and there is no threat to the public.")
slines = wrap(d, sub, f_leadsub, CW - 56)
draw_lines(d, slines, f_leadsub, px, py, (205, 205, 205), 30)
y += lead_h

# ---------- Five stories (rows) ----------
stories = [
    ("TECH", (176, 58, 32),
     "Nvidia chief admits chips were smuggled to China",
     "Jensen Huang grilled by US senators; Nvidia delays its quarterly filing."),
    ("EUROPE", (24, 84, 150),
     "Kremlin's fake Macron\u2013Burnham transcript denounced",
     "London and Paris reject the purported call as fabricated disinformation."),
    ("MIDDLE EAST", (128, 84, 0),
     "Houthi strike on Saudi base kills Syrian navy commander",
     "Attack also kills three Syrian officers, officials tell AP."),
    ("AMERICAS", (24, 120, 80),
     "Venezuela's Gonz\u00e1lez returns from exile",
     "Opposition figure lands in Caracas after two years abroad."),
    ("UKRAINE", (94, 58, 140),
     "EU releases \u20ac1.8bn more for Ukraine's defence",
     "New funding to back air defence and other priority needs."),
]

y += 16
row_h = 92
gap = 8
f_cat = font(SANS_B, 18)
f_head = font(SERIF_B, 25)
f_sum = font(SANS, 18)
for i, (cat, color, head, summ) in enumerate(stories):
    top = y + i * (row_h + gap)
    # left color bar
    d.rounded_rectangle([MX, top, MX + 7, top + row_h], radius=3, fill=color)
    tx = MX + 24
    # category tag
    d.text((tx, top + 8), cat, font=f_cat, fill=color)
    # headline
    hl = wrap(d, head, f_head, CW - 24)
    hy = top + 34
    hy = draw_lines(d, hl, f_head, tx, hy, INK, 32)
    # summary
    d.text((tx, top + 68), summ, font=f_sum, fill=GRAY)
    # divider (except after last)
    if i < len(stories) - 1:
        d.line([(MX + 24, top + row_h + 4), (W - MX, top + row_h + 4)],
               fill=(220, 216, 208), width=1)
y = y + len(stories) * (row_h + gap) - gap

# ---------- Footer ----------
y += 14
d.line([(MX, y), (W - MX, y)], fill=RULE, width=2)
y += 12
f_foot = font(SANS, 16)
d.text((MX, y), "Sources: AP  ·  Reuters  ·  SCMP  ·  The Hindu  ·  Just Security",
       font=f_foot, fill=GRAY)
d.text((W - MX - d.textlength("4 DECEMBER 2026", font=f_foot), y),
       "4 DECEMBER 2026", font=f_foot, fill=GRAY)

img.save(OUT, "PNG", optimize=True)
print("saved", OUT)
import os
print("bytes:", os.path.getsize(OUT), "size:", img.size)
