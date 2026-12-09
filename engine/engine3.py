"""AI Visibility Score scenes for the AI Lead Finders engine (navy / gold, Roboto).
scan   : browser card, URL typed, Run Free Scan tapped, progress checks
score  : score badge counts up + 4 color-coded section bars (green 75+, orange 50-74, red <50)
engines: AI answer engines chips; who gets recommended?
endscore: end card pointing to aileadfinders.com/score
"""
import math
from PIL import ImageDraw
import engine as E
from engine import (W, H, F, NAVY2, GOLD, ORANGE, SKY, TEAL, WHITE, GRAY, GREEN,
                    ease, back, fade, layer, glow, ctext, fit, check)
import engine2  # registers presenter/contact/drone scenes

RED = (239, 68, 68); OK = (16, 185, 129); MID = (245, 158, 11)
SCORE_URL = "aileadfinders.com/score"
def col(v): return OK if v >= 75 else MID if v >= 50 else RED

def sc_scan(im, t, lt, p):
    d = ImageDraw.Draw(im); x0, y0, w = 110, 470, 860
    d.rounded_rectangle([x0, y0, x0 + w, y0 + 860], 36, fill=(8, 22, 52), outline=(50, 70, 110), width=2)
    for i, c in enumerate([(239, 68, 68), (245, 158, 11), (16, 185, 129)]):
        d.ellipse([x0 + 34 + i * 34, y0 + 30, x0 + 56 + i * 34, y0 + 52], fill=c)
    d.rounded_rectangle([x0 + 150, y0 + 22, x0 + w - 30, y0 + 62], 20, fill=(16, 32, 66))
    d.text((x0 + 176, y0 + 42), SCORE_URL, font=F("Regular", 26), fill=GRAY, anchor="lm")
    ctext(d, y0 + 150, "AI Visibility Score", F("Black", 62), WHITE)
    ctext(d, y0 + 215, "Free AEO readiness check", F("Medium", 32), GOLD)
    site = p.get("site", "yourwebsite.com"); n = int(max(0, min(len(site), lt / 1.0 * len(site))))
    d.rounded_rectangle([x0 + 50, y0 + 290, x0 + w - 50, y0 + 390], 50, fill=(16, 32, 66), outline=(60, 80, 120), width=2)
    d.text((x0 + 90, y0 + 340), site[:n] + ("|" if int(lt * 3) % 2 and n < len(site) else ""), font=F("Regular", 40), fill=WHITE, anchor="lm")
    tap = 1.25; k = 1 - 0.08 * math.exp(-((lt - tap) * 8) ** 2); bw = 420 * k
    L = layer(); g = ImageDraw.Draw(L)
    g.rounded_rectangle([W // 2 - bw / 2, y0 + 430, W // 2 + bw / 2, y0 + 530], 50, fill=GOLD + (255,))
    im = glow(im, L, 22, 0.9); d = ImageDraw.Draw(im)
    ctext(d, y0 + 480, "Run Free Scan", F("Bold", int(44 * k)), TEAL)
    steps = p.get("steps", ["AI crawlers & llms.txt", "Schema & entities", "Authority signals", "Content clarity"])
    for i, s in enumerate(steps):
        kk = ease((lt - tap - 0.3 - i * 0.45) / 0.25)
        if kk <= 0: continue
        y = y0 + 590 + i * 62
        d.ellipse([x0 + 80, y - 20, x0 + 120, y + 20], fill=fade(OK, kk)); check(d, x0 + 100, y, 22, fade(WHITE, kk))
        d.text((x0 + 140, y), s, font=F("Medium", 34), fill=fade(WHITE, kk), anchor="lm")
    return im

def sc_score(im, t, lt, p):
    d = ImageDraw.Draw(im); total = p.get("total", 62)
    pillars = p.get("pillars", [("AI Crawlers & llms.txt", 85), ("Schema & Entities", 40), ("Authority Signals", 70), ("Content Clarity", 55)])
    k = ease(lt / 1.4); v = int(total * k); c = col(v)
    ctext(d, 400, p.get("site", "yourwebsite.com"), F("Medium", 40), GRAY)
    L = layer(); g = ImageDraw.Draw(L)
    g.arc([W // 2 - 230, 450, W // 2 + 230, 910], 135, 405, fill=(30, 45, 80, 255), width=34)
    g.arc([W // 2 - 230, 450, W // 2 + 230, 910], 135, 135 + 270 * k * total / 100, fill=c + (255,), width=34)
    im = glow(im, L, 20, 0.9); d = ImageDraw.Draw(im)
    ctext(d, 660, str(v), F("Black", 170), c); ctext(d, 770, "/100", F("Bold", 50), GRAY)
    grade = "AI Ready" if total >= 75 else "Moderate" if total >= 50 else "Needs Work"
    if k > 0.95:
        gw = d.textlength(grade, font=F("Bold", 40)) + 60
        d.rounded_rectangle([W // 2 - gw / 2, 860, W // 2 + gw / 2, 930], 35, fill=c); ctext(d, 895, grade, F("Bold", 40), WHITE)
    for i, (name, val) in enumerate(pillars):
        kk = ease((lt - 0.6 - i * 0.3) / 0.6)
        if kk <= 0: continue
        y = 1010 + i * 120; cc = col(val)
        d.text((120, y), name, font=F("Medium", 34), fill=fade(WHITE, min(1, kk * 2)), anchor="lm")
        d.text((960, y), f"{int(val * kk)}/100", font=F("Bold", 34), fill=fade(cc, min(1, kk * 2)), anchor="rm")
        d.rounded_rectangle([120, y + 34, 960, y + 52], 9, fill=(30, 45, 80))
        d.rounded_rectangle([120, y + 34, 120 + max(18, int(840 * val / 100 * kk)), y + 52], 9, fill=cc)
    if p.get("note", True): ctext(d, 1500, "Example scan · Illustration only", F("Regular", 28), GRAY)
    return im

def sc_engines(im, t, lt, p):
    d = ImageDraw.Draw(im)
    ctext(d, 470, p.get("q", "\"Best realtor near me?\""), fit(d, p.get("q", ""), W - 160, 64, "Bold"), WHITE)
    names = p.get("names", ["ChatGPT", "Perplexity", "Claude", "Google AI"])
    for i, n in enumerate(names):
        kk = back((lt - 0.3 - i * 0.25) / 0.3)
        if kk <= 0: continue
        x = 140 + (i % 2) * 420; y = 600 + (i // 2) * 170
        d.rounded_rectangle([x, y, x + 380 * kk, y + 130], 65, fill=(8, 24, 56), outline=SKY, width=3)
        if kk > 0.8: d.text((x + 190, y + 65), n, font=F("Bold", 44), fill=WHITE, anchor="mm")
    k2 = back((lt - 1.6) / 0.35)
    if k2 > 0:
        L = layer(); g = ImageDraw.Draw(L)
        g.rounded_rectangle([140, 1000, 940, 1000 + 230 * k2], 40, fill=(8, 24, 56, 255), outline=GOLD + (255,), width=4)
        im = glow(im, L, 18, 0.8); d = ImageDraw.Draw(im)
        if k2 > 0.8:
            ctext(d, 1065, p.get("a1", "Recommends:"), F("Medium", 40), GRAY)
            ctext(d, 1150, p.get("a2", "You? Or a competitor?"), F("Black", 64), GOLD)
    return im

def sc_endscore(im, t, lt, p):
    L = layer(); g = ImageDraw.Draw(L)
    a1, a2, a3, a4 = (ease((lt - s) / 0.3) for s in (0, 0.35, 0.8, 1.2))
    head = p.get("head", ["Free AI", "Visibility Score"])
    for i, s in enumerate(head):
        g.text((W // 2, 500 + i * 120), s, font=F("Black", 100), fill=(WHITE if i == 0 else GOLD) + (int(255 * a1),), anchor="mm")
    if a2 > 0:
        s = 0.85 + 0.15 * back((lt - 0.35) / 0.3)
        g.rounded_rectangle([70, 830, 1010, 1000], 85, fill=GOLD + (int(255 * a2),))
        g.text((W // 2, 915), SCORE_URL, font=F("Black", int(70 * s)), fill=TEAL + (int(255 * a2),), anchor="mm")
    if a3 > 0:
        g.text((W // 2, 1100), p.get("sub", "Takes about 10 seconds"), font=F("Bold", 56), fill=(255, 255, 255, int(255 * a3)), anchor="mm")
    im = glow(im, L, 30, 0.6); d = ImageDraw.Draw(im)
    if a4 > 0:
        ctext(d, 1220, "Free report emailed to you", F("Medium", 42), fade(GRAY, a4))
        ctext(d, 1290, "Questions? Call 908-332-9330", F("Medium", 38), fade(GRAY, a4))
    return im

E.SCENES.update({k: E.sc_timer_wrap(v) for k, v in dict(scan=sc_scan, score=sc_score, engines=sc_engines, endscore=sc_endscore).items()})
