#!/usr/bin/env python3
"""Draw the news-image-20261206 front page: WORLD NEWS, Sunday 6 Dec 2026.

All stories were verified live on the morning of 6 December 2026 against
Reuters / AP / CNN / CCTV-Xinhua / Chess.com reporting. The page is a
1024x1024 newspaper front page: one lead story plus five smaller stories,
each naming its source and the date 6 December 2026.
"""
import textwrap
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = "/home/hatch/workspace/makefun/entries/news-image-20261206/entry.png"

PAPER = (248, 243, 232)
INK = (24, 24, 24)
RULE = (24, 24, 24)
ACCENT = (158, 32, 24)          # deep newspaper red
MUTED = (90, 84, 72)

FD = "/usr/share/fonts/truetype/dejavu/"
SERIF_B = FD + "DejaVuSerif-Bold.ttf"
SERIF = FD + "DejaVuSerif.ttf"
SANS_B = FD + "DejaVuSans-Bold.ttf"
SANS = FD + "DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap returning lines that fit max_w pixels."""
    lines = []
    for para in text.split("\n"):
        words = para.split()
        cur = ""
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


def para(draw, xy, text, fnt, max_w, leading, fill=INK):
    """Draw wrapped paragraph; return y just below the last line."""
    x, y = xy
    for line in wrap(draw, text, fnt, max_w):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def rule(draw, x0, y, x1, w=2, fill=RULE):
    draw.line([(x0, y), (x1, y)], fill=fill, width=w)


def kicker(draw, x, y, text, size=14):
    f = font(SANS_B, size)
    draw.text((x, y), text.upper(), font=f, fill=ACCENT)
    return y + size + 6


# ---------------------------------------------------------------- scenes
def scene_image(scene_fn, w, h):
    """Render a scene onto its own canvas so no shape can overrun its box."""
    sc = Image.new("RGB", (w, h), PAPER)
    sd = ImageDraw.Draw(sc)
    scene_fn(sd, 0, 0, w, h)
    return sc


def scene_fort_hood(d, x, y, w, h):
    # Dusk sky over the base: dark blue bands, a flag at half-mast.
    sky = [(38, 52, 84), (52, 68, 104), (70, 88, 122)]
    for i, c in enumerate(sky):
        d.rectangle([x, y + i * h // 3, x + w, y + (i + 1) * h // 3], fill=c)
    # stars
    for sx, sy in [(30, 18), (90, 34), (150, 14), (210, 30), (270, 16),
                   (330, 36), (380, 20), (60, 60), (240, 58)]:
        d.ellipse([x + sx - 2, y + sy - 2, x + sx + 2, y + sy + 2], fill=(230, 230, 210))
    # distant buildings
    d.rectangle([x, y + h - 96, x + w, y + h - 40], fill=(30, 40, 62))
    for bx in range(0, w - 48, 52):
        d.rectangle([x + bx + 8, y + h - 130, x + bx + 40, y + h - 96], fill=(30, 40, 62))
    # ground
    d.rectangle([x, y + h - 40, x + w, y + h], fill=(58, 56, 48))
    # road
    d.polygon([(x, y + h), (x + w * 0.42, y + h - 40),
               (x + w * 0.58, y + h - 40), (x + w, y + h)], fill=(40, 40, 40))
    # flagpole + US flag at half-mast
    px = x + w - 78
    d.rectangle([px, y + 26, px + 5, y + h - 40], fill=(200, 200, 200))
    d.ellipse([px - 3, y + 20, px + 8, y + 31], fill=(220, 190, 60))
    fx, fy, fw, fh = px - 92, y + 62, 88, 52
    for i in range(7):
        col = (178, 34, 34) if i % 2 == 0 else (240, 240, 235)
        d.rectangle([fx, fy + i * fh // 7, fx + fw, fy + (i + 1) * fh // 7], fill=col)
    d.rectangle([fx, fy, fx + 36, fy + 28], fill=(40, 60, 130))
    for sx in range(3):
        for sy in range(3):
            d.ellipse([fx + 5 + sx * 11, fy + 5 + sy * 8,
                       fx + 9 + sx * 11, fy + 9 + sy * 8], fill=(255, 255, 255))
    # base gate sign
    d.rectangle([x + 18, y + h - 134, x + 218, y + h - 82], fill=(228, 224, 210))
    d.rectangle([x + 18, y + h - 134, x + 218, y + h - 82], outline=INK, width=2)
    d.text((x + 30, y + h - 126), "FORT HOOD", font=font(SANS_B, 24), fill=INK)
    d.text((x + 30, y + h - 98), "TEXAS", font=font(SANS, 15), fill=MUTED)


def scene_tunnel(d, x, y, w, h):
    # Tunnel mouth at night, flames and smoke, a bus caught behind.
    d.rectangle([x, y, x + w, y + h], fill=(28, 26, 30))
    d.pieslice([x + 8, y + 6, x + w - 8, y + h + 60], 180, 360, fill=(52, 48, 54))
    # road
    d.polygon([(x, y + h), (x + w * 0.36, y + h * 0.55),
               (x + w * 0.64, y + h * 0.55), (x + w, y + h)], fill=(70, 66, 70))
    # flames: tall tongues rising in front of the tunnel mouth
    flame = [(255, 200, 60), (255, 140, 20), (255, 90, 10)]
    for i, c in enumerate(flame):
        d.polygon([(x + w * 0.5 - 44 + i * 10, y + h * 0.78),
                   (x + w * 0.5 - 20 + i * 7, y + h * 0.34 - i * 6),
                   (x + w * 0.5 + 2 + i * 5, y + h * 0.62),
                   (x + w * 0.5 + 24 - i * 7, y + h * 0.30 - i * 5),
                   (x + w * 0.5 + 48 - i * 10, y + h * 0.78)], fill=c)
    # smoke above the flames
    for cx, cy, r in [(0.42, 0.26, 24), (0.58, 0.18, 28), (0.50, 0.10, 22)]:
        d.ellipse([x + w * cx - r, y + h * cy - r, x + w * cx + r, y + h * cy + r],
                  fill=(120, 116, 120))
    # bus silhouette behind the fire
    d.rectangle([x + 14, y + h - 52, x + 118, y + h - 14], fill=(200, 170, 40))
    for wx in range(4):
        d.rectangle([x + 22 + wx * 24, y + h - 46, x + 40 + wx * 24, y + h - 30],
                    fill=(180, 220, 235))
    d.ellipse([x + 26, y + h - 14, x + 44, y + h - 2], fill=(20, 20, 20))
    d.ellipse([x + 88, y + h - 14, x + 106, y + h - 2], fill=(20, 20, 20))


def scene_mine(d, x, y, w, h):
    # Balochistan desert, mine headframe, low sun.
    d.rectangle([x, y, x + w, y + h], fill=(233, 196, 130))
    d.ellipse([x + w - 66, y + 12, x + w - 14, y + 64], fill=(240, 120, 40))
    d.polygon([(x, y + h * 0.55), (x + w * 0.30, y + h * 0.28),
               (x + w * 0.55, y + h * 0.55)], fill=(188, 128, 74))
    d.polygon([(x + w * 0.45, y + h * 0.55), (x + w * 0.72, y + h * 0.22),
               (x + w, y + h * 0.55)], fill=(172, 112, 62))
    d.rectangle([x, y + h * 0.55, x + w, y + h], fill=(206, 150, 92))
    # headframe tower
    hx = x + w * 0.42
    d.line([(hx, y + h * 0.62), (hx + 26, y + h * 0.10)], fill=(60, 48, 40), width=5)
    d.line([(hx + 56, y + h * 0.62), (hx + 30, y + h * 0.10)], fill=(60, 48, 40), width=5)
    d.line([(hx + 6, y + h * 0.46), (hx + 50, y + h * 0.46)], fill=(60, 48, 40), width=4)
    d.line([(hx + 12, y + h * 0.30), (hx + 44, y + h * 0.30)], fill=(60, 48, 40), width=4)
    d.rectangle([hx + 18, y + h * 0.06, hx + 38, y + h * 0.14], fill=(60, 48, 40))
    # haul truck
    d.rectangle([x + w * 0.68, y + h * 0.72, x + w * 0.94, y + h * 0.88], fill=(120, 96, 60))
    d.rectangle([x + w * 0.86, y + h * 0.62, x + w * 0.94, y + h * 0.72], fill=(120, 96, 60))
    d.ellipse([x + w * 0.71, y + h * 0.86, x + w * 0.77, y + h * 0.96], fill=(30, 30, 30))
    d.ellipse([x + w * 0.87, y + h * 0.86, x + w * 0.93, y + h * 0.96], fill=(30, 30, 30))


def scene_whitehouse(d, x, y, w, h):
    # White House front: sky, lawn, columns and portico, flag.
    d.rectangle([x, y, x + w, y + h], fill=(168, 200, 228))
    d.ellipse([x + w - 60, y + 10, x + w - 16, y + 54], fill=(250, 240, 180))
    d.rectangle([x, y + h * 0.68, x + w, y + h], fill=(96, 150, 84))
    # main block
    d.rectangle([x + w * 0.18, y + h * 0.30, x + w * 0.82, y + h * 0.70], fill=(244, 242, 236))
    d.rectangle([x + w * 0.18, y + h * 0.30, x + w * 0.82, y + h * 0.70],
                outline=(180, 176, 168), width=2)
    # portico roof + columns
    d.polygon([(x + w * 0.34, y + h * 0.30), (x + w * 0.50, y + h * 0.14),
               (x + w * 0.66, y + h * 0.30)], fill=(236, 234, 228))
    for cx in [0.36, 0.44, 0.56, 0.64]:
        d.rectangle([x + w * cx, y + h * 0.32, x + w * cx + 8, y + h * 0.70],
                    fill=(220, 218, 210))
    d.rectangle([x + w * 0.47, y + h * 0.52, x + w * 0.53, y + h * 0.70], fill=(70, 60, 50))
    # windows
    for wx in [0.22, 0.28, 0.72, 0.78]:
        d.rectangle([x + w * wx, y + h * 0.42, x + w * wx + 12, y + h * 0.58],
                    fill=(90, 110, 130))
    # flag
    fx = x + w * 0.50
    d.rectangle([fx, y + 6, fx + 3, y + h * 0.16], fill=(60, 60, 60))
    for i in range(5):
        col = (178, 34, 34) if i % 2 == 0 else (245, 245, 240)
        d.rectangle([fx + 3, y + 6 + i * 4, fx + 31, y + 10 + i * 4], fill=col)
    d.rectangle([fx + 3, y + 6, fx + 14, y + 16], fill=(40, 60, 130))
    # podium + microphone in the foreground
    d.rectangle([x + w * 0.08, y + h * 0.78, x + w * 0.20, y + h * 0.96], fill=(70, 60, 54))
    d.line([(x + w * 0.14, y + h * 0.78), (x + w * 0.14, y + h * 0.70)],
           fill=(40, 40, 40), width=3)
    d.ellipse([x + w * 0.14 - 4, y + h * 0.70 - 4, x + w * 0.14 + 4, y + h * 0.70 + 4],
              fill=(40, 40, 40))


def scene_nvidia(d, x, y, w, h):
    # Dark market panel: a chip and a falling red chart line.
    d.rectangle([x, y, x + w, y + h], fill=(22, 30, 44))
    # chip
    cx, cy, s = x + 16, y + h - 58, 42
    d.rectangle([cx, cy, cx + s, cy + s], fill=(118, 185, 0))
    d.rectangle([cx + 10, cy + 10, cx + s - 10, cy + s - 10], fill=(22, 30, 44))
    d.text((cx + 15, cy + 14), "AI", font=font(SANS_B, 15), fill=(118, 185, 0))
    for px in range(4):
        d.line([(cx + 8 + px * 10, cy - 6), (cx + 8 + px * 10, cy)], fill=(150, 150, 150), width=2)
        d.line([(cx + 8 + px * 10, cy + s), (cx + 8 + px * 10, cy + s + 6)],
               fill=(150, 150, 150), width=2)
    # falling chart
    pts = [(x + 70, y + 16), (x + w * 0.38, y + 26), (x + w * 0.55, y + 22),
           (x + w * 0.72, y + 48), (x + w - 22, y + h - 16)]
    d.line(pts, fill=(220, 60, 50), width=5, joint="curve")
    # arrowhead
    d.polygon([(x + w - 22, y + h - 16), (x + w - 40, y + h - 22),
               (x + w - 34, y + h - 6)], fill=(220, 60, 50))
    d.text((x + w - 108, y + 10), "-7.8%", font=font(SANS_B, 26), fill=(240, 90, 80))


def scene_chess(d, x, y, w, h):
    # Match scoreboard on green baize: the two kings and the score.
    d.rectangle([x, y, x + w, y + h], fill=(38, 84, 58))
    d.rectangle([x, y, x + w, y + h], outline=(20, 50, 34), width=2)
    # a strip of board squares along the top
    sq = 18
    for c in range(8):
        col = (240, 220, 190) if c % 2 == 0 else (110, 78, 52)
        d.rectangle([x + 10 + c * sq, y + 8, x + 10 + (c + 1) * sq, y + 8 + sq], fill=col)
    rows = [("SINDAROV", "5½", (250, 250, 250), INK, 0.30),
            ("GUKESH", "3½", (40, 40, 40), (220, 220, 220), 0.66)]
    for name, score, col, outline, fy in rows:
        cy = y + h * fy
        d.ellipse([x + 22, cy - 16, x + 54, cy + 16], fill=col, outline=outline, width=2)
        d.text((x + 32, cy - 11), "+", font=font(SANS_B, 18), fill=outline)
        d.text((x + 66, cy - 12), name, font=font(SANS_B, 22), fill=(245, 240, 225))
        sw_ = d.textlength(score, font=font(SANS_B, 26))
        d.text((x + w - 18 - sw_, cy - 14), score, font=font(SANS_B, 26),
               fill=(255, 220, 120))


# ---------------------------------------------------------------- page
def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 26                      # outer margin
    CW = W - 2 * M              # content width = 972

    # Masthead
    d.rectangle([M, 22, W - M, 24], fill=RULE)
    title = "WORLD NEWS"
    tf = font(SERIF_B, 64)
    tw = d.textlength(title, font=tf)
    d.text(((W - tw) / 2, 30), title, font=tf, fill=INK)
    rule(d, M, 106, W - M, 3)
    rule(d, M, 112, W - M, 1)
    date_f = font(SANS_B, 21)
    dateline = "SUNDAY  6  DECEMBER  2026"
    dw = d.textlength(dateline, font=date_f)
    d.text(((W - dw) / 2, 120), dateline, font=date_f, fill=ACCENT)
    tag_f = font(SANS, 14)
    d.text((M, 122), "ONE PAGE  •  THE WHOLE DAY", font=tag_f, fill=MUTED)
    right_tag = "PRICE: FREE"
    d.text((W - M - d.textlength(right_tag, font=tag_f), 122), right_tag,
           font=tag_f, fill=MUTED)

    # ---------------- lead story ----------------
    ly = 154
    lh = 300
    d.rectangle([M, ly, W - M, ly + lh], outline=RULE, width=2)
    sx, sy, sw, sh = M + 12, ly + 12, 420, lh - 24
    img.paste(scene_image(scene_fort_hood, sw, sh), (sx, sy))
    d.rectangle([sx, sy, sx + sw, sy + sh], outline=INK, width=2)
    tx = sx + sw + 22
    tw_ = W - M - 12 - tx
    y = ly + 14
    y = kicker(d, tx, y, "Lead story — Fort Hood, Texas", 15)
    head = "FORT HOOD SHOOTER EXECUTED BY FIRING SQUAD"
    hf = font(SERIF_B, 36)
    for line in wrap(d, head, hf, tw_):
        d.text((tx, y), line, font=hf, fill=INK)
        y += 44
    y += 4
    body = ("Former US Army Major Nidal Hasan, 56, was executed by a "
            "14-soldier firing squad at Fort Hood, Texas, on Saturday, "
            "17 years after he killed 13 people there in 2009. It is the "
            "first US military execution since 1961.")
    bf = font(SERIF, 17)
    y = para(d, (tx, y), body, bf, tw_, 22)
    y += 6
    d.text((tx, y), "Sources: Reuters / AP  —  6 December 2026",
           font=font(SANS_B, 14), fill=MUTED)

    # ---------------- grid of five ----------------
    gy = ly + lh + 14
    gh = H - 26 - gy            # 1024-26-468 = 530
    gap = 12
    row1_h = 260
    row2_h = gh - row1_h - gap  # 258
    cards = [
        ("China", "TUNNEL FIRE KILLS 26",
         "A blaze in the Jikeng tunnel in Fujian killed 26 people, most of "
         "them bus passengers trapped behind a burning truck. The driver "
         "was detained.",
         "CCTV / Xinhua", scene_tunnel),
        ("Pakistan", "EIGHT KILLED AT GOLD MINE",
         "Militants attacked Barrick's Reko Diq mine, killing eight — an "
         "Australian, two South Africans and five Pakistanis. All seven "
         "gunmen died.",
         "Reuters", scene_mine),
        ("White House", "WALTZ NAMED PRESS SECRETARY",
         "President Trump named UN Ambassador Mike Waltz as the next White "
         "House press secretary, starting 1 January 2027.",
         "AP / CNN", scene_whitehouse),
        ("Markets", "NVIDIA SHARES FALL NEARLY 8%",
         "Nvidia shares fell 7.8% on Friday to $138.81 after reports that "
         "the chipmaker would delay its quarterly 10-Q filing, amid worries "
         "over AI spending and stalled OpenAI revenue growth.",
         "Reuters / Investopedia", scene_nvidia),
        ("Chess", "GAME 10 TODAY AS SINDAROV LEADS",
         "Defending champion D Gukesh, trailing 3½–5½ after Friday's drawn "
         "Game 9 against Javokhir Sindarov, has White in Game 10 in Geneva "
         "today, with five games left in the 14-game match.",
         "Chess.com / The Hindu", scene_chess),
    ]

    def card(x, y, w, h, kick, head, body, src, scene, scene_h=72, head_size=18):
        d.rectangle([x, y, x + w, y + h], outline=RULE, width=2)
        img.paste(scene_image(scene, w - 16, scene_h), (x + 8, y + 8))
        d.rectangle([x + 8, y + 8, x + w - 8, y + 8 + scene_h], outline=INK, width=1)
        cy = y + 8 + scene_h + 10
        cy = kicker(d, x + 12, cy, kick, 13)
        hf2 = font(SERIF_B, head_size)
        for line in wrap(d, head, hf2, w - 24):
            d.text((x + 12, cy), line, font=hf2, fill=INK)
            cy += head_size + 6
        cy += 4
        bf2 = font(SERIF, 15)
        cy = para(d, (x + 12, cy), body, bf2, w - 24, 18)
        # Fail loudly instead of overlapping the source line.
        if cy > y + h - 24:
            raise ValueError(f"card overflow: {head} (body ends {cy}, card ends {y + h})")
        src_text = f"Source: {src}  —  6 December 2026"
        src_f = font(SANS, 12)
        if d.textlength(src_text, font=src_f) > w - 24:
            src_f = font(SANS, 11)
        d.text((x + 12, y + h - 20), src_text, font=src_f, fill=MUTED)

    row1_w = (CW - 2 * gap) // 3
    for i in range(3):
        kick, head, body, src, scene = cards[i]
        card(M + i * (row1_w + gap), gy, row1_w, row1_h, kick, head, body, src, scene)
    row2_y = gy + row1_h + gap
    row2_w = (CW - gap) // 2
    for i in range(3, 5):
        kick, head, body, src, scene = cards[i]
        card(M + (i - 3) * (row2_w + gap), row2_y, row2_w, row2_h,
             kick, head, body, src, scene, scene_h=90, head_size=20)

    # footer
    fy = H - 20
    d.text((M, fy), "WORLD NEWS — all stories reported 6 December 2026. "
           "Drawn from live wire reports; see each card for its source.",
           font=font(SANS, 12), fill=MUTED)

    img.save(OUT, optimize=True)
    print("saved", OUT)


if __name__ == "__main__":
    main()
