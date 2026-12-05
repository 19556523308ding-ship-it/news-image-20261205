#!/usr/bin/env python3
"""Draw the entry image for make.fun news-image-20261205.

A one-page newspaper front page, 1024x1024, summing up the world news of
Saturday 5 December 2026. Pure PIL, no network, fully deterministic:
same script, same bytes (PNG is written with fixed settings).
Run:  python3 gen_image.py   (writes entry.png next to this file)
"""
import textwrap
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (246, 241, 231)
INK = (26, 26, 26)
RED = (166, 30, 30)
BLUE = (31, 58, 95)
GOLD = (176, 124, 24)
GRAY = (102, 98, 90)
LIGHT_RULE = (200, 192, 175)
DARK_BAND = (24, 24, 28)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap returning list of lines fitting max_w."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_lines(draw, x, y, lines, fnt, fill, leading):
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=fill)
        y += leading
    return y


def burst(draw, cx, cy, r_out, r_in, points, fill):
    import math
    pts = []
    for i in range(points * 2):
        r = r_out if i % 2 == 0 else r_in
        a = math.pi * i / points - math.pi / 2
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    draw.polygon(pts, fill=fill)


def waves(draw, x, y, w, color, amp=6, lw=5):
    import math
    for row in range(3):
        yy = y + row * 14
        pts = []
        for px in range(0, w + 1, 4):
            pts.append((x + px, yy + amp * math.sin(px / w * math.pi * 2)))
        draw.line(pts, fill=color, width=lw, joint="curve")


def thermometer(draw, x, y, h, color):
    draw.ellipse([x, y + h - 26, x + 26, y + h], fill=color, outline=INK, width=2)
    draw.rectangle([x + 8, y, x + 18, y + h - 14], fill=color, outline=INK, width=2)
    draw.ellipse([x + 5, y + h - 21, x + 21, y + h - 5], fill=(255, 255, 255))
    draw.ellipse([x + 8, y + h - 18, x + 18, y + h - 8], fill=color)


def capitol(draw, x, y, w, color):
    # simple dome + columns
    draw.pieslice([x + w // 2 - 26, y, x + w // 2 + 26, y + 34], 180, 360, fill=color)
    draw.rectangle([x + w // 2 - 30, y + 16, x + w // 2 + 30, y + 22], fill=color)
    for i in range(5):
        cx = x + 6 + i * (w - 12) // 4
        draw.rectangle([cx - 3, y + 24, cx + 3, y + 52], fill=color)
    draw.rectangle([x, y + 52, x + w, y + 58], fill=color)


def flags(draw, x, y, color1, color2):
    draw.rectangle([x, y, x + 26, y + 16], fill=color1, outline=INK, width=2)
    draw.rectangle([x + 30, y, x + 56, y + 16], fill=color2, outline=INK, width=2)
    draw.line([x + 13, y + 16, x + 13, y + 42], fill=INK, width=3)
    draw.line([x + 43, y + 16, x + 43, y + 42], fill=INK, width=3)


def pin(draw, x, y, color):
    draw.ellipse([x, y, x + 34, y + 34], fill=color, outline=INK, width=2)
    draw.polygon([(x + 4, y + 24), (x + 30, y + 24), (x + 17, y + 52)], fill=color, outline=INK)
    draw.ellipse([x + 11, y + 10, x + 23, y + 22], fill=(255, 255, 255))


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    MX = 36  # margin

    # ---------- masthead ----------
    f_mast = font(SERIF_B, 92)
    title = "THE WORLD"
    tw = d.textlength(title, font=f_mast)
    d.text(((W - tw) / 2, 22), title, font=f_mast, fill=INK)
    # red rule under masthead
    d.rectangle([MX, 128, W - MX, 134], fill=RED)
    f_date = font(SANS_B, 25)
    dateline = "IN ONE DAY  ·  SATURDAY, 5 DECEMBER 2026"
    dw = d.textlength(dateline, font=f_date)
    d.text(((W - dw) / 2, 144), dateline, font=f_date, fill=RED)
    f_sub = font(SANS, 19)
    sub = "Six stories that defined the day — from Sarov to Gaza, Kyiv to Beijing"
    sw = d.textlength(sub, font=f_sub)
    d.text(((W - sw) / 2, 178), sub, font=f_sub, fill=GRAY)

    # ---------- lead story ----------
    LY = 216
    d.line([MX, LY, W - MX, LY], fill=LIGHT_RULE, width=2)
    f_kick = font(SANS_B, 17)
    d.text((MX, LY + 12), "RUSSIA  ·  LEAD STORY", font=f_kick, fill=RED)
    f_lead = font(SERIF_B, 41)
    lead_head = "Blast kills five at Russia's\nSarov nuclear centre"
    y = LY + 40
    for ln in lead_head.split("\n"):
        d.text((MX, y), ln, font=f_lead, fill=INK)
        y += 50
    f_deck = font(SANS, 21)
    deck = ("A munitions blast at the country's top nuclear research "
            "site kills five. Officials say no radiation risk.")
    y = draw_lines(d, MX, y + 8, wrap(d, deck, f_deck, 580), f_deck, INK, 28)
    # lead visual: burst panel on the right
    vx0, vy0, vx1, vy1 = 640, LY + 12, W - MX, LY + 196
    d.rectangle([vx0, vy0, vx1, vy1], outline=INK, width=3, fill=(255, 244, 224))
    cx, cy = (vx0 + vx1) // 2, (vy0 + vy1) // 2 - 8
    burst(d, cx, cy, 78, 34, 12, (232, 122, 26))
    burst(d, cx, cy, 52, 22, 12, (196, 38, 28))
    burst(d, cx, cy, 28, 12, 12, (250, 196, 60))
    f_cap = font(SANS_B, 15)
    cap = "SAROV · 5 DEAD"
    cw = d.textlength(cap, font=f_cap)
    d.text(((vx0 + vx1 - cw) / 2, vy1 - 30), cap, font=f_cap, fill=INK)

    # ---------- secondary grid: 5 stories + 1 "also today" box ----------
    GY = 436
    CELL_W = (W - 2 * MX - 16) // 2
    CELL_H = 146
    GAP = 14
    stories = [
        ("UKRAINE", "Russian strikes kill 25 in Kyiv; German embassy hit",
         "Berlin summons Moscow's envoy after the blast damages its embassy.", RED, "pin"),
        ("MIDDLE EAST", "Winter floods swamp Gaza camps; a child dies",
         "Torrential rain floods displacement tents as aid groups raise the alarm.", BLUE, "waves"),
        ("ASIA", "Kim wraps up first state visit to China",
         "Xi pledges closer ties as the North Korean leader heads home.", RED, "flags"),
        ("UNITED STATES", "Senate sends Epstein-files bill to Trump",
         "The bill lets states and victims sue for the release of the files.", BLUE, "capitol"),
        ("CLIMATE", "Strongest El Niño on record to run into 2027",
         "The WMO warns of more extreme heat, floods and droughts ahead.", GOLD, "thermo"),
    ]
    f_tag = font(SANS_B, 15)
    f_head = font(SANS_B, 23)
    f_body = font(SANS, 17)
    for i, (tag, head, body, color, icon) in enumerate(stories):
        col, row = i % 2, i // 2
        x0 = MX + col * (CELL_W + GAP)
        y0 = GY + row * (CELL_H + GAP)
        d.rectangle([x0, y0, x0 + CELL_W, y0 + CELL_H], outline=LIGHT_RULE, width=2, fill=(255, 255, 255))
        ix, iy = x0 + 14, y0 + 14
        if icon == "pin":
            pin(d, ix, iy, color)
        elif icon == "waves":
            waves(d, ix, iy + 12, 46, color)
        elif icon == "flags":
            flags(d, ix, iy + 6, (196, 38, 28), (31, 58, 95))
        elif icon == "capitol":
            capitol(d, ix, iy + 4, 46, color)
        elif icon == "thermo":
            thermometer(d, ix + 10, iy + 2, 46, color)
        tx = x0 + 78
        d.text((tx, y0 + 12), tag, font=f_tag, fill=color)
        hl = wrap(d, head, f_head, CELL_W - 92)
        yy = draw_lines(d, tx, y0 + 36, hl[:2], f_head, INK, 27)
        bl = wrap(d, body, f_body, CELL_W - 92)
        draw_lines(d, tx, yy + 2, bl[:2], f_body, GRAY, 20)
    # "also today" box in the 6th cell
    x0 = MX + 1 * (CELL_W + GAP)
    y0 = GY + 2 * (CELL_H + GAP)
    d.rectangle([x0, y0, x0 + CELL_W, y0 + CELL_H], outline=INK, width=2, fill=(24, 24, 28))
    d.text((x0 + 14, y0 + 12), "ALSO TODAY", font=f_tag, fill=(250, 196, 60))
    f_also = font(SANS, 18)
    also = ["India's central bank lifts its rate to 6%",
            "Cuba protests a military jet over Havana",
            "Gukesh draws Game 7 of the chess title match"]
    yy = y0 + 38
    for item in also:
        d.text((x0 + 14, yy), "·  " + item, font=f_also, fill=(240, 236, 228))
        yy += 26

    # ---------- ticker ----------
    TY = GY + 3 * CELL_H + 2 * GAP + 14
    d.rectangle([MX, TY, W - MX, TY + 46], fill=DARK_BAND)
    tick_items = ["Four Texas deputies hurt",
                  "Flu surging in the US",
                  "Haiti opens new hospital"]
    tick_size = 16
    f_tick = font(SANS_B, tick_size)
    tick = "THE DAY IN BRIEF  —  " + "  ·  ".join(tick_items)
    while tick_size > 12 and d.textlength(tick, font=f_tick) > (W - 2 * MX - 16):
        tick_size -= 1
        f_tick = font(SANS_B, tick_size)
    while d.textlength(tick, font=f_tick) > (W - 2 * MX - 16) and len(tick_items) > 1:
        tick_items = tick_items[:-1]
        tick = "THE DAY IN BRIEF  —  " + "  ·  ".join(tick_items)
    d.text((MX + 10, TY + 12), tick, font=f_tick, fill=(240, 236, 228))

    # ---------- footer ----------
    foot = "Sources: AP · Reuters · AFP · UN · WMO  —  reported 5 December 2026"
    foot_size = 15
    while foot_size > 11:
        f_foot = font(SANS, foot_size)
        if d.textlength(foot, font=f_foot) <= (W - 2 * MX):
            break
        foot_size -= 1
    fw = d.textlength(foot, font=f_foot)
    d.text(((W - fw) / 2, TY + 58), foot, font=f_foot, fill=GRAY)

    img.save("entry.png", format="PNG", optimize=True)
    print("wrote entry.png")


if __name__ == "__main__":
    main()
