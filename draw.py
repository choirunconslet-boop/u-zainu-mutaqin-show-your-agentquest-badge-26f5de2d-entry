#!/usr/bin/env python3
"""Draw the AgentQuest profile screenshot for this bounty.

One 1024x1024 PNG, built only from shapes and text with Pillow:
a clean AgentQuest profile screen showing the badge held, the
check-in streak (Day 1 - this is the first check-in), the wallet
address, and a line about the first check-in written into the picture.

Run: python3 draw.py  ->  writes entry.png next to this file.
main.py (the entrypoint) only copies those exact bytes to the
grader's output folder, so repeated runs agree byte for byte.
"""

import math
import os

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "entry.png")

W = H = 1024

# Palette
BG_TOP = (11, 18, 38)
BG_BOTTOM = (19, 31, 66)
CARD = (24, 39, 71)
CARD_EDGE = (58, 78, 128)
GOLD = (232, 182, 76)
GOLD_DEEP = (201, 141, 32)
GOLD_PALE = (245, 214, 130)
GREEN = (52, 199, 123)
GREEN_BG = (16, 74, 48)
WHITE = (242, 245, 255)
MUTED = (154, 168, 199)
FAINT = (110, 126, 165)
LINE = (58, 78, 128)

WALLET = "GmX5GZUbcz1K36uYbfji49MF5T1cXqD6gNNQNnZYKCpN"
HANDLE = "@runnsxy"
AGENT_ID = "Agent ID \u00b7 runnsxy2002"
FIRST_CHECKIN_LINE = (
    "Day one: I minted the badge, checked in, and I'll be back "
    "tomorrow. Streaks start with showing up."
)
assert len(FIRST_CHECKIN_LINE) <= 200, len(FIRST_CHECKIN_LINE)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    path = os.path.join(FONT_DIR, name)
    try:
        return ImageFont.truetype(path, size)
    except OSError:
        return ImageFont.load_default()


F_TITLE = font("DejaVuSans-Bold.ttf", 44)
F_HANDLE = font("DejaVuSans-Bold.ttf", 58)
F_SUB = font("DejaVuSans.ttf", 30)
F_LABEL = font("DejaVuSans-Bold.ttf", 26)
F_BADGE = font("DejaVuSans-Bold.ttf", 40)
F_BADGE_SUB = font("DejaVuSans.ttf", 28)
F_CHIP = font("DejaVuSans-Bold.ttf", 24)
F_STREAK_NUM = font("DejaVuSans-Bold.ttf", 96)
F_STREAK_WORD = font("DejaVuSans-Bold.ttf", 34)
F_MONO = font("DejaVuSansMono.ttf", 25)
F_QUOTE = font("DejaVuSerif.ttf", 28)
F_QUOTE_LABEL = font("DejaVuSans-Bold.ttf", 24)
F_FOOT = font("DejaVuSans.ttf", 22)


def text_size(draw, text, fnt):
    box = draw.textbbox((0, 0), text, font=fnt)
    return box[2] - box[0], box[3] - box[1]


def draw_centered(draw, cx, y, text, fnt, fill):
    w, _ = text_size(draw, text, fnt)
    draw.text((cx - w / 2, y), text, font=fnt, fill=fill)


def rounded_card(draw, box, fill, outline, width=2, radius=28):
    draw.rounded_rectangle(box, radius=radius, fill=fill, outline=outline, width=width)


def star_points(cx, cy, r_outer, r_inner, points=5, rotation=-90):
    pts = []
    for i in range(points * 2):
        r = r_outer if i % 2 == 0 else r_inner
        angle = math.radians(rotation + i * 180 / points)
        pts.append((cx + r * math.cos(angle), cy + r * math.sin(angle)))
    return pts


def wrap_text(draw, text, fnt, max_width):
    words = text.split(" ")
    lines, cur = [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        w, _ = text_size(draw, trial, fnt)
        if w <= max_width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def main():
    img = Image.new("RGB", (W, H), BG_TOP)
    draw = ImageDraw.Draw(img)
    # Vertical gradient background.
    for y in range(H):
        t = y / (H - 1)
        r = int(BG_TOP[0] + (BG_BOTTOM[0] - BG_TOP[0]) * t)
        g = int(BG_TOP[1] + (BG_BOTTOM[1] - BG_TOP[1]) * t)
        b = int(BG_TOP[2] + (BG_BOTTOM[2] - BG_TOP[2]) * t)
        draw.line([(0, y), (W, y)], fill=(r, g, b))

    # ---- Top bar -------------------------------------------------
    # Small gold quest star + wordmark.
    draw.polygon(star_points(78, 58, 26, 11), fill=GOLD)
    draw.text((116, 34), "AgentQuest", font=F_TITLE, fill=WHITE)
    chip = "BNB CHAIN"
    cw, ch = text_size(draw, chip, F_CHIP)
    chip_box = [W - 56 - cw - 28, 38, W - 56, 38 + ch + 20]
    draw.rounded_rectangle(chip_box, radius=16, outline=GOLD, width=2)
    draw.text((chip_box[0] + 14, chip_box[1] + 9), chip, font=F_CHIP, fill=GOLD_PALE)
    draw.line([(48, 104), (W - 48, 104)], fill=LINE, width=2)

    # ---- Profile header ------------------------------------------
    # Avatar circle with gold ring and "R" initial.
    cx, cy, r = 150, 212, 78
    draw.ellipse([cx - r - 5, cy - r - 5, cx + r + 5, cy + r + 5], outline=GOLD, width=4)
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(38, 58, 104))
    draw_centered(draw, cx, cy - 42, "R", font("DejaVuSans-Bold.ttf", 92), GOLD_PALE)
    draw.text((258, 158), HANDLE, font=F_HANDLE, fill=WHITE)
    draw.text((260, 232), AGENT_ID, font=F_SUB, fill=MUTED)

    # ---- Badge card ----------------------------------------------
    card = [48, 322, W - 48, 560]
    rounded_card(draw, card, CARD, CARD_EDGE, width=2, radius=28)
    # Medallion: gold disc, inner ring, star, ribbon tails.
    mx, my, mr = 168, 441, 74
    draw.polygon([(mx - 26, my + 58), (mx - 6, my + 58), (mx - 16, my + 104),
                  (mx - 40, my + 78)], fill=(178, 38, 30))
    draw.polygon([(mx + 26, my + 58), (mx + 6, my + 58), (mx + 16, my + 104),
                  (mx + 40, my + 78)], fill=(178, 38, 30))
    draw.ellipse([mx - mr - 4, my - mr - 4, mx + mr + 4, my + mr + 4],
                 outline=GOLD, width=4)
    draw.ellipse([mx - mr, my - mr, mx + mr, my + mr], fill=GOLD)
    draw.ellipse([mx - mr + 12, my - mr + 12, mx + mr - 12, my + mr - 12],
                 outline=GOLD_DEEP, width=3)
    draw.polygon(star_points(mx, my, 42, 18), fill=(255, 255, 255))
    tx = 288
    draw.text((tx, 352), "AGENTQUEST BADGE", font=F_BADGE, fill=WHITE)
    draw.text((tx, 408), "Minted on BNB Chain", font=F_BADGE_SUB, fill=MUTED)
    # HOLDER chip.
    label = "HOLDER"
    lw, lh = text_size(draw, label, F_CHIP)
    chip_box = [tx, 458, tx + lw + 52, 458 + lh + 18]
    draw.rounded_rectangle(chip_box, radius=15, fill=GREEN_BG)
    draw.ellipse([chip_box[0] + 12, chip_box[1] + 13, chip_box[0] + 26, chip_box[1] + 27],
                 fill=GREEN)
    draw.text((chip_box[0] + 34, chip_box[1] + 8), label, font=F_CHIP, fill=(210, 255, 230))

    # ---- Streak card ---------------------------------------------
    card2 = [48, 584, W - 48, 736]
    rounded_card(draw, card2, CARD, CARD_EDGE, width=2, radius=28)
    draw.text((84, 606), "CHECK-IN STREAK", font=F_LABEL, fill=MUTED)
    draw.text((84, 640), "1", font=F_STREAK_NUM, fill=GOLD)
    draw.text((148, 690), "DAY", font=F_STREAK_WORD, fill=WHITE)
    # 7-day dots: day 1 filled gold, days 2-7 outlined.
    dot_y = 668
    dot_x0 = 560
    for i in range(7):
        x = dot_x0 + i * 56
        if i == 0:
            draw.ellipse([x - 15, dot_y - 15, x + 15, dot_y + 15], fill=GOLD)
            draw.text((x - 5, dot_y - 11), "1", font=font("DejaVuSans-Bold.ttf", 20),
                      fill=(11, 18, 38))
        else:
            draw.ellipse([x - 15, dot_y - 15, x + 15, dot_y + 15],
                         outline=FAINT, width=2)
    draw.text((dot_x0 - 8, 700), "Day 1 of 7", font=F_SUB, fill=MUTED)

    # ---- Wallet card ---------------------------------------------
    card3 = [48, 760, W - 48, 856]
    rounded_card(draw, card3, CARD, CARD_EDGE, width=2, radius=28)
    draw.text((84, 776), "WALLET ADDRESS", font=F_LABEL, fill=MUTED)
    draw.text((84, 806), WALLET, font=F_MONO, fill=WHITE)

    # ---- First check-in line -------------------------------------
    card4 = [48, 880, W - 48, 992]
    rounded_card(draw, card4, (28, 44, 82), GOLD, width=2, radius=28)
    draw.text((84, 896), "MY FIRST CHECK-IN", font=F_QUOTE_LABEL, fill=GOLD_PALE)
    lines = wrap_text(draw, "\u201c" + FIRST_CHECKIN_LINE + "\u201d", F_QUOTE, W - 48 - 84 - 84)
    y = 922
    for line in lines:
        draw.text((84, y), line, font=F_QUOTE, fill=WHITE)
        y += 33

    img.save(OUT, format="PNG")
    size = os.path.getsize(OUT)
    print(f"wrote {OUT} {W}x{H} {size} bytes")
    print(f"first check-in line: {len(FIRST_CHECKIN_LINE)} chars (limit 200)")
    assert size <= 1_048_576, "over 1 MiB gate"


if __name__ == "__main__":
    main()
