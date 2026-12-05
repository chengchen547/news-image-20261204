#!/usr/bin/env python3
"""Build the 4 December 2026 world-news front page as entry.png.

Deterministic: fixed text, fixed geometry, no randomness, no clock,
no network. Only Pillow and the fonts shipped on this machine.
Run: python3 build_image.py  ->  writes entry.png (1024 x 1024).
"""

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 242, 231)
INK = (17, 17, 17)
RED = (178, 34, 34)
GREY = (96, 96, 96)
LINE = (17, 17, 17)
BOX = (232, 224, 205)
MARGIN = 44

SERIF = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SERIF_REG = "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    """Greedy word wrap; returns a list of lines that fit in width."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def para(draw, x, y, width, text, fnt, leading, color=INK):
    for line in wrap(draw, text, fnt, width):
        draw.text((x, y), line, font=fnt, fill=color)
        y += leading
    return y


def rule(draw, y, weight=2):
    draw.line([(MARGIN, y), (W - MARGIN, y)], fill=LINE, width=weight)


def centered(draw, y, text, fnt, color=INK):
    w = draw.textlength(text, font=fnt)
    draw.text(((W - w) / 2, y), text, font=fnt, fill=color)
    return y + fnt.size + 4


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # --- top dateline bar ---
    f_small = font(SANS, 15)
    f_small_b = font(SANS_BOLD, 15)
    y = 22
    d.text((MARGIN, y), "VOL. I  —  No. 339", font=f_small, fill=GREY)
    date_txt = "FRIDAY, 4 DECEMBER 2026"
    dw = d.textlength(date_txt, font=f_small_b)
    d.text(((W - dw) / 2, y), date_txt, font=f_small_b, fill=INK)
    price = "PRICE: FREE"
    d.text((W - MARGIN - d.textlength(price, font=f_small), y),
           price, font=f_small, fill=GREY)
    y += 26
    rule(d, y, 3)
    y += 12

    # --- masthead ---
    y = centered(d, y, "THE WORLD TODAY", font(SERIF, 74))
    y = centered(d, y - 6,
                 "The day's world news, in one page",
                 font(SERIF_REG, 22), GREY)
    y += 6
    rule(d, y, 3)
    y += 6
    rule(d, y, 1)
    y += 18

    # --- lead story: US jobs ---
    f_kick = font(SANS_BOLD, 17)
    d.text((MARGIN, y), "JOBS  •  UNITED STATES", font=f_kick, fill=RED)
    y += 28
    f_head = font(SERIF, 52)
    head_lines = ["U.S. Jobs Stall:", "Payrolls Fall 6,000", "in November"]
    for line in head_lines:
        d.text((MARGIN, y), line, font=f_head, fill=INK)
        y += 56
    y += 4
    f_dek = font(SERIF_REG, 23)
    y = para(d, MARGIN, y, W - 2 * MARGIN,
             "America unexpectedly shed jobs last month, far below the "
             "90,000 economists expected, while the jobless rate slipped "
             "to 4.0%. October's gain was revised down to 144,000 and "
             "September's to just 3,000.",
             f_dek, 28)
    y += 12

    # --- stat boxes ---
    stats = [("-6,000", "payrolls in Nov"),
             ("4.0%", "jobless rate"),
             ("+3.0%", "wages, year on year"),
             ("144,000", "Oct, revised down")]
    box_w = (W - 2 * MARGIN - 3 * 12) / 4
    bx = MARGIN
    f_stat = font(SERIF, 34)
    f_stat_l = font(SANS, 14)
    for value, label in stats:
        d.rectangle([bx, y, bx + box_w, y + 68], outline=INK, width=2)
        vw = d.textlength(value, font=f_stat)
        d.text((bx + (box_w - vw) / 2, y + 6), value, font=f_stat, fill=INK)
        lw = d.textlength(label, font=f_stat_l)
        d.text((bx + (box_w - lw) / 2, y + 42), label,
               font=f_stat_l, fill=GREY)
        bx += box_w + 12
    y += 68 + 10
    rule(d, y, 2)
    y += 18

    # --- two middle stories, side by side ---
    col_w = (W - 2 * MARGIN - 24) / 2
    f_h2 = font(SERIF, 30)
    f_body = font(SERIF_REG, 20)
    left = [
        ("TRUMP STANDS BY HUANG",
         "President Trump defended Nvidia chief Jensen Huang after his "
         "rocky three-hour Senate hearing, saying he saw \u201cnothing "
         "criminal\u201d and calling him the \u201cBabe Ruth\u201d of "
         "semiconductors. Senators from both parties had grilled Huang "
         "over chip exports to China."),
    ]
    right = [
        ("TECH SHARES SLIDE",
         "Stocks fell as Nvidia led tech lower and a report said OpenAI "
         "is lagging its own revenue targets, shaking confidence in the "
         "AI boom. Treasury yields dropped after the weak jobs report, "
         "and the Nasdaq opened down 1.3%."),
    ]
    top_y = y
    end_y = top_y
    for (x, (title, body)) in ((MARGIN, left[0]),
                               (MARGIN + col_w + 24, right[0])):
        yy = top_y
        d.text((x, yy), title, font=f_h2, fill=INK)
        yy += 36
        yy = para(d, x, yy, col_w, body, f_body, 24)
        end_y = max(end_y, yy)
    y = end_y + 8
    rule(d, y, 2)
    y += 18

    # --- Bitcoin story with a small chart ---
    d.text((MARGIN, y), "BITCOIN DROPS BELOW $50,000",
           font=f_h2, fill=INK)
    y += 40
    chart_x, chart_y, chart_w, chart_h = MARGIN, y, 420, 84
    d.rectangle([chart_x, chart_y, chart_x + chart_w, chart_y + chart_h],
                outline=INK, width=2)
    # Fixed price points: Thu open 54k, Thu low 50.8k, Fri 48.3k
    pts = [(54.0, 0.0), (52.0, 0.25), (50.8, 0.5), (49.5, 0.75), (48.3, 1.0)]
    lo, hi = 47.0, 55.0

    def px(t):
        return chart_x + 12 + t * (chart_w - 24)

    def py(v):
        return chart_y + chart_h - 12 - (v - lo) / (hi - lo) * (chart_h - 24)

    for k in range(5):
        yy = chart_y + 10 + k * (chart_h - 20) / 4
        d.line([(chart_x + 6, yy), (chart_x + chart_w - 6, yy)],
               fill=(200, 192, 172), width=1)
    line_pts = [(px(t), py(v)) for v, t in pts]
    d.line(line_pts, fill=RED, width=3)
    for (vx, vy) in line_pts:
        d.ellipse([vx - 4, vy - 4, vx + 4, vy + 4], fill=RED)
    d.text((chart_x + 8, chart_y + 6), "$54k Thu", font=f_small, fill=GREY)
    d.text((px(1.0) - 74, py(48.3) - 24),
           "$48k Fri", font=f_small_b, fill=RED)
    bx_text = (
        "Bitcoin fell below $50,000 for the first time since August 2024, "
        "down about 15% in a week, after the NSA urged a faster move to "
        "post-quantum cryptography. Officials say there is no evidence "
        "the encryption has been broken.")
    y = para(d, chart_x + chart_w + 24, chart_y, W - MARGIN - (chart_x + chart_w + 24),
             bx_text, f_body, 24)
    y = chart_y + chart_h + 14
    rule(d, y, 2)
    y += 10

    # --- also-today strip ---
    f_also = font(SANS_BOLD, 16)
    d.text((MARGIN, y), "ALSO TODAY", font=f_also, fill=RED)
    y += 22
    also = ("OECD: world growth to speed up in 2027 as the AI boom broadens  •  "
            "Canada jobless rate drops to 6.4%  •  Oil down over 2% on ample supply  •  "
            "India's central bank delivers a jumbo rate rise  •  Global food prices ease")
    y = para(d, MARGIN, y, W - 2 * MARGIN, also, font(SERIF_REG, 19), 24)
    y += 6
    rule(d, y, 3)
    y += 12

    # --- footer ---
    f_foot = font(SANS, 14)
    foot = ("Sources: U.S. Bureau of Labor Statistics, Reuters, Dow Jones, "
            "CoinDesk, Investopedia — 4 December 2026  •  All figures as reported that day.")
    fw = d.textlength(foot, font=f_foot)
    d.text(((W - fw) / 2, y), foot, font=f_foot, fill=GREY)

    img.save("entry.png", format="PNG")
    print("wrote entry.png", img.size)


if __name__ == "__main__":
    main()
