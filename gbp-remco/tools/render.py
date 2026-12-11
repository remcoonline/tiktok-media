import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps
from posts import POSTS, ORIG

W, H = 1200, 900
F = "/usr/share/fonts/truetype/google-fonts/ofl/"
ANTON = F + "anton/Anton-Regular.ttf"
import glob
MONT = glob.glob(F + "montserrat/Montserrat[[]wght[]].ttf")[0]

def mont(size, weight=700):
    f = ImageFont.truetype(MONT, size)
    try:
        f.set_variation_by_axes([weight])
    except Exception:
        pass
    return f

NAVY = (10, 28, 90)
ROYAL = (22, 72, 200)
CYAN = (56, 200, 255)
WHITE = (255, 255, 255)

def gradient():
    bg = Image.new("RGB", (W, H))
    px = bg.load()
    for y in range(H):
        for x in range(W):
            t = (x / W) * 0.55 + (y / H) * 0.45
            px[x, y] = tuple(int(NAVY[i] + (ROYAL[i] - NAVY[i]) * t) for i in range(3))
    # diagonal light streaks
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)
    for off, a in [(250, 28), (420, 18), (700, 22)]:
        d.polygon([(off, H), (off + 120, H), (off + 120 + 700, 0), (off + 700, 0)], fill=(120, 200, 255, a))
    ov = ov.filter(ImageFilter.GaussianBlur(6))
    bg = Image.alpha_composite(bg.convert("RGBA"), ov)
    return bg

BG = None

def shield_logo(d, x, y, s=58):
    # simple shield + house mark
    pts = [(x, y), (x + s, y), (x + s, y + s * 0.6), (x + s / 2, y + s * 1.05), (x, y + s * 0.6)]
    d.polygon(pts, fill=WHITE)
    i = 7
    pts2 = [(x + i, y + i), (x + s - i, y + i), (x + s - i, y + s * 0.58), (x + s / 2, y + s * 0.95), (x + i, y + s * 0.58)]
    d.polygon(pts2, fill=ROYAL)
    cx = x + s / 2
    d.polygon([(cx - 14, y + 30), (cx, y + 17), (cx + 14, y + 30)], fill=WHITE)
    d.rectangle([cx - 10, y + 30, cx + 10, y + 44], fill=WHITE)
    d.rectangle([cx - 3, y + 36, cx + 3, y + 44], fill=ROYAL)

def fit(text, fontpath, maxw, start):
    s = start
    while s > 20:
        f = ImageFont.truetype(fontpath, s)
        if f.getlength(text) <= maxw:
            return f
        s -= 2
    return ImageFont.truetype(fontpath, s)

def check(d, x, y, r=17):
    d.ellipse([x, y, x + 2 * r, y + 2 * r], fill=CYAN)
    d.line([(x + 9, y + r + 1), (x + r - 2, y + 2 * r - 10), (x + 2 * r - 8, y + 10)], fill=NAVY, width=5)

def render_new(p, out):
    img = BG.copy()
    art = Image.open(f"art/{p['art']}.webp").convert("RGB")
    if p["art"] == "a5":  # cover misspelled word baked into the illustration
        ImageDraw.Draw(art).rounded_rectangle([262, 278, 572, 350], 6, fill=(229, 231, 237))
    if p.get("mirror"):
        art = ImageOps.mirror(art)
    art = art.resize((660, 660), Image.LANCZOS)
    mask = Image.new("L", (660, 660), 0)
    ImageDraw.Draw(mask).ellipse([30, 30, 630, 630], fill=255)
    mask = mask.filter(ImageFilter.GaussianBlur(45))
    img.paste(art, (W - 660 + 20, 50), mask)
    d = ImageDraw.Draw(img)

    # logo
    shield_logo(d, 60, 48)
    d.text((132, 46), "Remco", font=mont(34, 800), fill=WHITE)
    d.text((132, 82), "Online LLC", font=mont(24, 700), fill=CYAN)

    # headline
    maxw = 640
    f1 = fit(p["h1"], ANTON, maxw, 96)
    d.text((60, 150), p["h1"], font=f1, fill=WHITE)
    y2 = 150 + f1.size + 40
    f2 = fit(p["h2"], ANTON, maxw - 40, 96)
    tw = f2.getlength(p["h2"])
    d.rounded_rectangle([50, y2 - 6, 50 + tw + 30, y2 + f2.size + 22], 14, fill=CYAN)
    d.text((65, y2 - 2), p["h2"], font=f2, fill=NAVY)

    # bullets
    by = y2 + f2.size + 60
    fb = mont(30, 700)
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    od = ImageDraw.Draw(ov)
    rows = []
    for b in p["bullets"]:
        bw = fb.getlength(b) + 90
        od.rounded_rectangle([60, by, 60 + bw, by + 58], 29, fill=(255, 255, 255, 34), outline=(140, 200, 255, 200), width=2)
        rows.append((b, by))
        by += 74
    img.alpha_composite(ov)
    d = ImageDraw.Draw(img)
    for b, yy in rows:
        check(d, 72, yy + 12)
        d.text((122, yy + 11), b, font=fb, fill=WHITE)

    # name
    d.text((60, H - 200), "Miguel Villarreal", font=mont(40, 800), fill=WHITE)
    d.text((60, H - 150), "Founder & Lead Counselor", font=mont(24, 600), fill=CYAN)

    # CTA bar
    d.rounded_rectangle([40, H - 100, W - 40, H - 28], 36, fill=WHITE)
    fw = mont(28, 800)
    web = "REMCOONLINE.COM  >"
    d.rounded_rectangle([50, H - 92, 50 + fw.getlength(web) + 56, H - 36], 28, fill=ROYAL)
    d.text((78, H - 82), web, font=fw, fill=WHITE)
    fp = mont(46, 800)
    ph = "(908) 514-8208"
    d.text((W - 80 - fp.getlength(ph), H - 92), ph, font=fp, fill=NAVY)
    img.convert("RGB").save(out, quality=90)

def render_orig(p, out):
    src = Image.open(ORIG[p["src"]]).convert("RGB")
    bg = src.resize((W, int(src.height * W / src.width))).crop((0, 0, W, H)).filter(ImageFilter.GaussianBlur(28))
    bg = Image.blend(bg, Image.new("RGB", (W, H), NAVY), 0.35)
    fg = src.resize((int(src.width * H / src.height), H), Image.LANCZOS)
    bg.paste(fg, ((W - fg.width) // 2, 0))
    bg.save(out, quality=90)

if __name__ == "__main__":
    BG = gradient()
    only = [int(a) for a in sys.argv[1:]]
    for i, p in enumerate(POSTS, 1):
        if only and i not in only:
            continue
        out = f"out/remco-day{i:02d}.jpg"
        (render_orig if p["kind"] == "orig" else render_new)(p, out)
        print(out)
