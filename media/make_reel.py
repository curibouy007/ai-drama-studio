"""Kiosk Manager promo reel: 1080x1920, 30 fps, caption-led, built from app screenshots."""
import math
import os
import subprocess
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter, ImageFont

W, H, FPS = 1080, 1920, 30
HERE = Path(__file__).resolve().parent
UP = HERE / "assets"
OUT = Path(os.environ.get("REEL_OUT", "/tmp/reel_out"))
OUT.mkdir(parents=True, exist_ok=True)
FD = "/usr/share/fonts/truetype/google-fonts/ofl/"
HEAD = FD + "archivoblack/ArchivoBlack-Regular.ttf"
SUB = FD + "firasans/FiraSans-Medium.ttf"
BOLD = FD + "firasans/FiraSans-Bold.ttf"

DEEP = (34, 27, 74)
PURPLE = (61, 51, 115)
PINK = (244, 186, 248)
WHITE = (255, 255, 255)

# phone frame
PW, PH = 720, 1290
PX, PY = (W - PW) // 2, 590
BZ = 18
SW, SH = PW - 2 * BZ, PH - 2 * BZ


def font(p, s):
    return ImageFont.truetype(p, s)


def ease(t):
    t = max(0.0, min(1.0, t))
    return t * t * (3 - 2 * t)


def screen_img(name, blur_debts=False):
    im = Image.open(UP / f"{name}.jpg").convert("RGB")
    if blur_debts:
        # hide real customer names: summary line and the name on every card
        boxes = [(195, 270, 345, 294)] + [(18, 349 + 134 * k, 175, 368 + 134 * k) for k in range(19)]
        for b in boxes:
            region = im.crop(b).filter(ImageFilter.GaussianBlur(5))
            im.paste(region, b)
    scale = SW / im.width
    return im.resize((SW, round(im.height * scale)), Image.LANCZOS), scale


def background():
    bg = Image.new("RGB", (W, H), DEEP)
    d = ImageDraw.Draw(bg)
    for y in range(H):  # soft vertical gradient
        t = y / H
        c = tuple(round(DEEP[i] * (1 - t) + PURPLE[i] * t) for i in range(3))
        d.line([(0, y), (W, y)], fill=c)
    # glow behind the phone
    glow = Image.new("L", (W, H), 0)
    ImageDraw.Draw(glow).ellipse((PX - 120, PY + 150, PX + PW + 120, PY + PH - 100), fill=90)
    glow = glow.filter(ImageFilter.GaussianBlur(120))
    bg.paste(Image.new("RGB", (W, H), (170, 110, 210)), (0, 0), glow)
    # phone body + shadow
    sh = Image.new("L", (W, H), 0)
    ImageDraw.Draw(sh).rounded_rectangle((PX + 10, PY + 30, PX + PW + 10, PY + PH + 30), 78, fill=150)
    bg.paste((10, 6, 30), (0, 0), sh.filter(ImageFilter.GaussianBlur(28)))
    d = ImageDraw.Draw(bg)
    d.rounded_rectangle((PX, PY, PX + PW, PY + PH), 76, fill=(18, 16, 28))
    d.rounded_rectangle((PX + 3, PY + 3, PX + PW - 3, PY + PH - 3), 73, outline=(80, 74, 110), width=2)
    # app chip
    f = font(BOLD, 34)
    label = "Kiosk Manager"
    tw = d.textlength(label, font=f)
    x0 = (W - tw - 62) / 2
    d.rounded_rectangle((x0 - 30, 74, x0 + tw + 62 + 30, 140), 33, outline=PINK, width=2)
    ic = ICON.resize((50, 50), Image.LANCZOS)
    bg.paste(ic, (round(x0), 82), ic)
    d.text((x0 + 62, 107), label, font=f, fill=PINK, anchor="lm")
    return bg


ICON = Image.open(UP / "icon.png")
SCREEN_MASK = Image.new("L", (SW, SH), 0)
ImageDraw.Draw(SCREEN_MASK).rounded_rectangle((0, 0, SW - 1, SH - 1), 58, fill=255)


def caption_layer(title, sub):
    lay = Image.new("RGBA", (W, 420), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    size = 84
    while size > 52:
        f = font(HEAD, size)
        lines = wrap(d, title, f, 960)
        if len(lines) <= 2:
            break
        size -= 4
    y = 40 if len(lines) == 2 else 90
    for ln in lines:
        d.text((W / 2, y), ln, font=f, fill=WHITE, anchor="mt")
        y += int(size * 1.12)
    fs = font(SUB, 42)
    for ln in wrap(d, sub, fs, 920):
        d.text((W / 2, y + 22), ln, font=fs, fill=PINK, anchor="mt")
        y += 54
    return lay


def wrap(d, text, f, maxw):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=f) <= maxw:
            cur = t
        else:
            lines.append(cur)
            cur = w
    lines.append(cur)
    return lines


ICON = Image.open(UP / "icon.png")
BG = background()


def phone_scene(img, dur, y0, y1, title, sub, highlight=None, zoom=(1.0, 1.0)):
    cap = caption_layer(title, sub)
    n = round(dur * FPS)
    for i in range(n):
        t = i / FPS
        p = ease((t - 0.25) / max(0.1, dur - 0.6))
        fr = BG.copy()
        z = zoom[0] + (zoom[1] - zoom[0]) * ease(t / dur)
        y = y0 + (y1 - y0) * p
        cw, ch = SW / z, SH / z
        x0 = (SW - cw) / 2
        crop = img.crop((round(x0), round(y), round(x0 + cw), round(y + ch)))
        if z != 1.0:
            crop = crop.resize((SW, SH), Image.LANCZOS)
        fr.paste(crop, (PX + BZ, PY + BZ), SCREEN_MASK)
        if highlight:
            hx0, hy0, hx1, hy1 = highlight
            k = 0.5 + 0.5 * math.sin(t * 5)
            dd = ImageDraw.Draw(fr)
            sx = lambda v: PX + BZ + (v - x0) * z
            syy = lambda v: PY + BZ + (v - y) * z
            pad = 8 + 4 * k
            dd.rounded_rectangle((sx(hx0) - pad, syy(hy0) - pad, sx(hx1) + pad, syy(hy1) + pad), 34,
                                 outline=(255, 120, 200), width=round(6 + 3 * k))
        a = ease(t / 0.35)
        lay = cap.copy()
        lay.putalpha(lay.getchannel("A").point(lambda v: round(v * a)))
        fr.paste(lay, (0, 150 + round(30 * (1 - a))), lay)
        yield fr


def cta_scene(dur):
    art = Image.open(UP / "splash.jpg").convert("RGB").crop((0, 300, 1080, 2220))
    big, sub, chip = font(HEAD, 112), font(SUB, 46), font(BOLD, 48)
    n = round(dur * FPS)
    for i in range(n):
        t = i / FPS
        z = 1.0 + 0.04 * t / dur
        a = art.resize((round(W * z), round(H * z)), Image.LANCZOS)
        fr = a.crop(((a.width - W) // 2, (a.height - H) // 2, (a.width - W) // 2 + W, (a.height - H) // 2 + H))
        d = ImageDraw.Draw(fr)
        e = ease(t / 0.4)
        dy = round(40 * (1 - e))
        ic = ICON.resize((170, 170), Image.LANCZOS)
        fr.paste(ic, ((W - 170) // 2, 90 + dy), ic)
        d.text((W / 2, 360 + dy), "Kiosk", font=big, fill=DEEP, anchor="mm")
        d.text((W / 2, 480 + dy), "Manager", font=big, fill=DEEP, anchor="mm")
        d.text((W / 2, 580 + dy), "Your shop, organised.", font=sub, fill=PURPLE, anchor="mm")
        e2 = ease((t - 0.5) / 0.4)
        if e2 > 0:
            for k, line in enumerate(["Sales, stock, debts and profit", "Works without data"]):
                d.text((W / 2, 680 + k * 62), line, font=font(SUB, 42), fill=(70, 55, 120), anchor="mm")
        e3 = ease((t - 1.0) / 0.4)
        if e3 > 0:
            pulse = 1 + 0.03 * math.sin(t * 6)
            bw, bh = 860 * pulse, 150 * pulse
            cy = 1440
            d.rounded_rectangle((W / 2 - bw / 2, cy - bh / 2, W / 2 + bw / 2, cy + bh / 2), 75, fill=PINK)
            d.text((W / 2, cy - 18), "Interested? DM us", font=font(HEAD, 58), fill=DEEP, anchor="mm")
            d.text((W / 2, cy + 40), "Free 2-week trial", font=font(SUB, 36), fill=DEEP, anchor="mm")
        yield fr


def encode(name, frames):
    tmp = OUT / f"{name}.part.mp4"
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24",
                          "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast",
                          "-crf", "18", "-pix_fmt", "yuv420p", "-r", str(FPS), str(tmp)], stdin=subprocess.PIPE)
    for fr in frames:
        p.stdin.write(fr.tobytes())
    p.stdin.close()
    if p.wait() != 0:
        sys.exit(f"encode failed: {name}")
    tmp.rename(OUT / f"{name}.mp4")


VARIANTS = [
    ("Your customers owe you money.", "Do you know exactly how much?"),
    ("Still writing debts in a book?", "There's a faster way."),
    ("Where did today's profit go?", "Your phone can tell you."),
    ("Running a tuck shop?", "Stop guessing. Start tracking."),
    ("Who owes you, and since when?", "One app shows you in a second."),
    ("Out of stock again?", "Get warned before it happens."),
    ("Your shop, on your phone.", "Sales, stock, debts and profit."),
]
VARIANT = VARIANTS[int(os.environ.get("REEL_VARIANT", "0")) % len(VARIANTS)]


def scenes():
    dash, sd = screen_img("dashboard")
    debts, _ = screen_img("debts")
    sales, _ = screen_img("sales")
    home, _ = screen_img("home_long")
    rep, _ = screen_img("reports")
    exp, _ = screen_img("expenses")
    owe = tuple(v * sd for v in (557, 745, 1040, 972))
    return [
        ("s1", lambda: phone_scene(dash, 3.5, 0, 140, VARIANT[0], VARIANT[1], highlight=owe, zoom=(1.0, 1.12))),
        ("s2", lambda: phone_scene(debts, 4.5, 0, 950, "Every debt tracked.",
                                   "Who owes, how much, and for how many days.")),
        ("s3", lambda: phone_scene(sales, 3.5, 0, 900, "Sell in one tap.",
                                   "Stock goes down by itself.")),
        ("s4", lambda: phone_scene(home, 3.5, 1350, 2400, "Know before you run out.",
                                   "Low-stock alerts on the home screen.")),
        ("s5", lambda: phone_scene(rep, 4.5, 0, 1000, "See your real profit.",
                                   "Best sellers ranked. Slow movers flagged.")),
        ("s6", lambda: phone_scene(exp, 3.0, 0, 220, "Every cost counted.",
                                   "Transport, rent and stock in one place.")),
        ("s7", lambda: cta_scene(4.5)),
    ]


if __name__ == "__main__":
    sc = scenes()
    if sys.argv[1:] and sys.argv[1] == "preview":
        for name, gen in sc:
            frames = list(gen())
            frames[len(frames) * 2 // 3].resize((540, 960)).save(OUT / f"prev_{name}.jpg", quality=88)
        print("previews done")
    else:
        for name, gen in sc:
            encode(name, gen())
            print("scene", name)
        (OUT / "list.txt").write_text("".join(f"file '{OUT}/{n}.mp4'\n" for n, _ in sc))
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(OUT / "list.txt"),
                        "-f", "lavfi", "-i", "anullsrc=r=44100:cl=stereo", "-map", "0:v", "-map", "1:a",
                        "-c:v", "copy", "-c:a", "aac", "-shortest", "-movflags", "+faststart",
                        str(OUT / os.environ.get("REEL_NAME", "reel.mp4"))], check=True)
        print("done")
