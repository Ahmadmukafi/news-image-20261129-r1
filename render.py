#!/usr/bin/env python3
"""Render the front page for news-image-20261129 (PIL, deterministic).

Draws a one-page newspaper front page, 1024x1024, summarising the world
news of Sunday 29 November 2026. No timestamps, no randomness: the output
bytes are identical on every run.
"""
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 234)
INK = (18, 18, 18)
RED = (139, 26, 26)
GREY = (90, 88, 82)
RULE = (40, 40, 40)
BOX = (255, 255, 255)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF_R = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS_R = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap returning a list of lines fitting max_w pixels."""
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


def draw_box(draw, x, y, w, h, label, headline, sub):
    """One secondary news box: region label, bold headline, one-line sub."""
    draw.rectangle([x, y, x + w, y + h], fill=BOX, outline=RULE, width=2)
    pad = 14
    cx = x + pad
    cw = w - 2 * pad
    ly = y + 12
    draw.text((cx, ly), label, font=font(SANS, 19), fill=RED)
    hy = ly + 28
    lines = wrap(draw, headline, font(SANS, 25), cw)
    for ln in lines[:3]:
        draw.text((cx, hy), ln, font=font(SANS, 25), fill=INK)
        hy += 30
    sy = hy + 4
    for ln in wrap(draw, sub, font(SANS_R, 17), cw)[:3]:
        draw.text((cx, sy), ln, font=font(SANS_R, 17), fill=GREY)
        sy += 21


def draw_school(draw, x, y, w, h):
    """Simple school silhouette with a smoke plume: the lead illustration."""
    draw.rectangle([x, y, x + w, y + h], fill=(226, 220, 205))
    # sky band and ground
    draw.rectangle([x, y, x + w, y + 8], fill=RED)
    draw.rectangle([x, y + h - 22, x + w, y + h], fill=(200, 192, 172))
    bx, by = x + 36, y + 152
    bw, bh = w - 72, 88
    # smoke plume rising from the roof (right of centre, clear of the flash)
    smoke = [(bx + bw - 118, by - 118, 40), (bx + bw - 84, by - 88, 46),
             (bx + bw - 46, by - 116, 36), (bx + bw - 104, by - 62, 34)]
    for sx, sy, r in smoke:
        draw.ellipse([sx, sy, sx + r, sy + r], fill=(120, 118, 112))
        draw.ellipse([sx + 8, sy + 8, sx + r - 8, sy + r - 8], fill=(150, 148, 142))
    # blast flash at the left of the roof peak
    draw.polygon([(bx + 52, by - 6), (bx + 78, by - 34),
                  (bx + 96, by - 10), (bx + 122, by - 30),
                  (bx + 104, by - 4)], fill=(214, 120, 40))
    # building body
    draw.rectangle([bx, by, bx + bw, by + bh], fill=(52, 52, 56))
    # roof
    draw.polygon([(bx - 12, by), (bx + bw // 2, by - 40),
                  (bx + bw + 12, by)], fill=(32, 32, 36))
    # flash poking above the left roof slope, drawn after the roof
    draw.polygon([(bx + 56, by - 14), (bx + 74, by - 52),
                  (bx + 90, by - 18), (bx + 110, by - 44),
                  (bx + 100, by - 10)], fill=(232, 140, 40))
    # one row of lit windows, fully inside the body
    for i in range(4):
        wx = bx + 20 + i * ((bw - 40) // 4)
        draw.rectangle([wx, by + 16, wx + 32, by + 50], fill=(240, 200, 90))
    # door below the windows, centred, fully inside the body
    draw.rectangle([bx + bw // 2 - 18, by + 54, bx + bw // 2 + 18, by + bh],
                   fill=(240, 200, 90))


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    mx = 34
    cw = W - 2 * mx

    # Masthead
    title = "THE WORLD"
    tf = font(SERIF, 96)
    d.text(((W - d.textlength(title, font=tf)) / 2, 22), title,
           font=tf, fill=INK)
    date = "SUNDAY, 29 NOVEMBER 2026"
    df = font(SANS, 32)
    d.text(((W - d.textlength(date, font=df)) / 2, 128), date,
           font=df, fill=RED)
    d.rectangle([mx, 172, W - mx, 178], fill=RULE)
    d.rectangle([mx, 182, W - mx, 184], fill=RULE)

    # Lead story
    ly = 200
    d.text((mx, ly), "AFGHANISTAN  —  LEAD STORY", font=font(SANS, 21), fill=RED)
    head = "SCHOOL BLAST KILLS AT LEAST SEVEN"
    hf = font(SANS, 44)
    hy = ly + 32
    for ln in wrap(d, head, hf, 590):
        d.text((mx, hy), ln, font=hf, fill=INK)
        hy += 52
    sub = ("A blast at a secondary school in eastern Afghanistan "
           "kills at least seven people and wounds others.")
    sy = hy + 8
    for ln in wrap(d, sub, font(SANS_R, 21), 590)[:3]:
        d.text((mx, sy), ln, font=font(SANS_R, 21), fill=GREY)
        sy += 27
    draw_school(d, 668, 200, 322, 268)
    d.rectangle([mx, 482, W - mx, 484], fill=RULE)

    # Secondary stories: two rows of three boxes
    stories = [
        ("ASIA", "TAIWAN VOTES AS CHINA DRILLS",
         "Local elections held as Chinese jets fly nearby."),
        ("EUROPE", "UKRAINE SINKS WARSHIP OFF BENGHAZI",
         "Kyiv says its drones sank Russia's Merkury."),
        ("MIDDLE EAST", "IRAN VOWS TO BREAK BLOCKADE",
         "Tehran says its port-blockade operation has begun."),
        ("EUROPE", "UK MIGRATION LOWEST SINCE 1997",
         "Net migration falls to its lowest level since 1997."),
        ("AMERICAS", "STORM CUTS POWER TO THOUSANDS",
         "Thanksgiving storm cuts power to US homes."),
        ("SPORT", "LYON DROPPED AFTER 13 YEARS",
         "Australia drop Nathan Lyon from the Test series."),
    ]
    gap = 14
    bw = (cw - 2 * gap) // 3
    bh = 206
    y0 = 498
    for i, (label, headline, sub) in enumerate(stories):
        r, c = divmod(i, 3)
        x = mx + c * (bw + gap)
        y = y0 + r * (bh + gap)
        draw_box(d, x, y, bw, bh, label, headline, sub)

    # Footer
    d.rectangle([mx, 936, W - mx, 938], fill=RULE)
    foot = "29 November 2026  —  The day in world news"
    ff = font(SERIF_R, 22)
    d.text(((W - d.textlength(foot, font=ff)) / 2, 952), foot,
           font=ff, fill=GREY)
    d.text((W - mx - 60, 952), "No. 1", font=font(SANS_R, 18), fill=GREY)

    img.save("entry.png", optimize=True)
    print("saved entry.png")


if __name__ == "__main__":
    main()
