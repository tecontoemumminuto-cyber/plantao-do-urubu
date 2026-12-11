"""Motor comum dos reels "Arquivo Rubro-Negro" (extraído do render01.py).
Uso em cada vídeo (renderNN.py):
    import base; base.setup("alignNN.json")
    from base import *
    def sc_x(L, d, t, t0, t1): ...
    base.run([(inicio, fim, sc_x), ...], sys.argv)
Fundo, cores, fontes, grão, legenda karaokê e encerramento são os mesmos do vídeo 01."""
import json, math, os, subprocess, sys, random
from functools import lru_cache
from PIL import Image, ImageDraw, ImageFont

W, H, FPS = 1080, 1920, 30
RED, WHITE, GOLD, GREY, BG = (215, 20, 26), (244, 241, 234), (217, 164, 65), (120, 120, 120), (14, 14, 14)
DARK = (24, 24, 24)
FD = "/usr/share/fonts/truetype/google-fonts/ofl/"
AQUI = os.path.dirname(os.path.abspath(__file__))
ICON = os.path.join(AQUI, "icones/png/")
TAIL = 2.6
AL = WORDS = SENT = S = None
TOTAL = 0.0


def setup(align):
    global AL, WORDS, SENT, S, TOTAL
    AL = json.load(open(os.path.join(AQUI, align), encoding="utf-8"))
    WORDS, SENT = AL["words"], AL["sentences"]
    S = [s["s"] for s in SENT]
    TOTAL = AL["duration"] + TAIL


# ---------- utilidades ----------
def clamp(x): return max(0.0, min(1.0, x))
def eo(x): x = clamp(x); return 1 - (1 - x) ** 3
def back(x):
    x = clamp(x); c1 = 1.9; c3 = c1 + 1
    return 1 + c3 * (x - 1) ** 3 + c1 * (x - 1) ** 2
def lerp(a, b, x): return a + (b - a) * x


@lru_cache(None)
def font(kind, size):
    if kind == "anton": return ImageFont.truetype(FD + "anton/Anton-Regular.ttf", size)
    f = ImageFont.truetype(FD + "montserrat/Montserrat[wght].ttf", size)
    f.set_variation_by_axes([{"m": 600, "b": 800, "x": 900}[kind]])
    return f


def norm(w): return w.strip(",.:;!?").lower()


def wt(word, after=0.0, end=False):
    """tempo de início (ou fim) da 1ª palavra que começa com `word` depois de `after`"""
    for w in WORDS:
        if w["s"] >= after - 0.01 and norm(w["w"]).startswith(word.lower()):
            return w["e"] if end else w["s"]
    raise KeyError(word)


ICON2 = os.path.join(AQUI, "icones2/png/")
IA = os.path.join(AQUI, "ia/")
MASC = os.path.join(AQUI, "..", "..", "mascotes/")
# ilustrações 3D (IA) e mascote no lugar de ícones do kit; o resto vem do kit v2 (vetores) e, se faltar, do v1
OVERRIDE = {"estadio": ("ia", "estadio", 1.15), "camisa_10": ("ia", "camisa10", 1.0), "taca_mundial": ("ia", "taca", 1.05),
            "barco": ("ia", "barco", 1.0), "urubu_silhueta": ("masc", "02_comemorando_vitoria", 1.0)}


def _hires(path, box=1024, fill=1.0):
    """recorta a área útil, encaixa num quadrado `box` e marca info['k'] para valer como 512 px"""
    im = Image.open(path).convert("RGBA")
    im = im.crop(im.getbbox())
    r = box * fill / max(im.size)
    im = im.resize((int(im.width * r), int(im.height * r)), Image.LANCZOS)
    c = Image.new("RGBA", (box, box), (0, 0, 0, 0))
    c.alpha_composite(im, ((box - im.width) // 2, (box - im.height) // 2))
    c.info["k"] = 512 / box
    return c


@lru_cache(None)
def icon(name):
    if name in OVERRIDE:
        kind, f, fill = OVERRIDE[name]
        return _hires((IA if kind == "ia" else MASC) + f + ".png", 1024, min(1.0, 0.92 * fill))
    if os.path.exists(ICON2 + name + ".png"):
        return Image.open(ICON2 + name + ".png").convert("RGBA")
    return Image.open(ICON + name + ".png").convert("RGBA")


@lru_cache(None)
def mascote(pose):
    """pose = número 1..8 (01 repórter, 02 comemorando, 03 guerreiro, 04 determinado, 05 óculos, 06 pensativo, 07 desespero, 08 apontando)"""
    import glob
    f = sorted(glob.glob(MASC + f"{pose:02d}_*.png"))[0]
    im = Image.open(f).convert("RGBA")
    im = im.crop(im.getbbox())
    h = 400
    return im.resize((int(im.width * h / im.height), h), Image.LANCZOS)


MASCOTE = []  # [(início, fim, pose, lado)] preenchido por cada renderNN.py; lado = "d" (direita) ou "e" (esquerda)


def draw_mascote(fr, t):
    for (a, b, pose, lado) in MASCOTE:
        if a <= t < b + 0.3:
            m = mascote(pose)
            if lado == "e": m = m.transpose(Image.FLIP_LEFT_RIGHT)
            pin = back((t - a) / 0.45)
            out = clamp((t - b) / 0.3)
            y = H - m.height + 60 + (1 - pin) * 420 + out * 420 + 6 * math.sin(t * 3.2)
            x = (W - m.width - 10) if lado == "d" else 10
            if y < H:
                fr.alpha_composite(m, (int(x), int(y)))


@lru_cache(None)
def txt(text, kind, size, color, stroke=0, maxw=980):
    f = font(kind, size)
    d0 = ImageDraw.Draw(Image.new("RGBA", (1, 1)))
    l, t, r, b = d0.textbbox((0, 0), text, font=f, stroke_width=stroke)
    if r - l > maxw and size > 20:
        return txt(text, kind, int(size * maxw / (r - l)) - 1, color, stroke, maxw)
    im = Image.new("RGBA", (r - l + 8, b - t + 8), (0, 0, 0, 0))
    ImageDraw.Draw(im).text((4 - l, 4 - t), text, font=f, fill=color, stroke_width=stroke, stroke_fill=BG)
    return im


@lru_cache(None)
def stamp(text, size, color):
    t = txt(text, "anton", size, color, 0, 900)
    pad = 26
    im = Image.new("RGBA", (t.width + pad * 2, t.height + pad), (0, 0, 0, 0))
    ImageDraw.Draw(im).rectangle([2, 2, im.width - 3, im.height - 3], outline=color, width=6)
    im.alpha_composite(t, (pad, pad // 2))
    return im


@lru_cache(maxsize=4000)
def scaled(spr_id, s):
    spr = SPR[spr_id]
    w, h = max(1, int(spr.width * s)), max(1, int(spr.height * s))
    return spr.resize((w, h), Image.LANCZOS)


SPR = {}
def put(layer, spr, cx, cy, s=1.0, a=1.0):
    s *= spr.info.get("k", 1.0) if hasattr(spr, "info") else 1.0
    if s <= 0.01 or a <= 0.02: return
    key = id(spr); SPR[key] = spr
    im = scaled(key, round(s / 0.015) * 0.015) if abs(s - 1) > 0.008 else spr
    if a < 0.98:
        im = im.copy(); im.putalpha(im.getchannel("A").point(lambda v: int(v * a)))
    x, y = int(cx - im.width / 2), int(cy - im.height / 2)
    sx, sy = max(0, -x), max(0, -y)
    ex, ey = min(im.width, W - x), min(im.height, H - y)
    if ex <= sx or ey <= sy: return
    if sx or sy or ex < im.width or ey < im.height: im = im.crop((sx, sy, ex, ey))
    layer.alpha_composite(im, (x + sx, y + sy))


def pop(t, t0, dur=0.45): return back((t - t0) / dur) if t >= t0 else 0.0
def fade(t, t0, dur=0.3): return eo((t - t0) / dur)
def rise(t, t0, dist=40, dur=0.4): return dist * (1 - eo((t - t0) / dur))
def sorted_box(a, b, c, e): return [min(a, c), min(b, e), max(a, c), max(b, e)]


def num(n): return f"{n:,}".replace(",", ".")


def counter(t, t0, n, dur=1.4):
    return int(round(n * eo(clamp((t - t0) / dur)))) if t >= t0 else 0


# ---------- peças reutilizáveis ----------
MESES = ["JAN", "FEV", "MAR", "ABR", "MAI", "JUN", "JUL", "AGO", "SET", "OUT", "NOV", "DEZ"]

def calendario(L, d, cx, cy, s, mes, dia):
    """calendário desenhado (o ícone PNG tem DEZ 13 fixo)"""
    if s <= 0.02: return
    w, h = 300 * s, 300 * s
    x0, y0 = cx - w / 2, cy - h / 2
    d.rounded_rectangle([x0, y0, x0 + w, y0 + h], int(26 * s), fill=WHITE)
    d.rounded_rectangle([x0, y0, x0 + w, y0 + 86 * s], int(26 * s), fill=RED)
    d.rectangle([x0, y0 + 50 * s, x0 + w, y0 + 86 * s], fill=RED)
    for k in (-1, 1):
        d.rounded_rectangle([cx + k * 80 * s - 10 * s, y0 - 24 * s, cx + k * 80 * s + 10 * s, y0 + 30 * s], int(8 * s), fill=(60, 60, 60))
    if s > 0.3:
        put(L, txt(mes, "anton", max(10, int(54 * s)), WHITE), cx, y0 + 46 * s)
        put(L, txt(str(dia), "anton", max(10, int(150 * s)), BG), cx, y0 + 190 * s)


def estrela(d, cx, cy, r, fill, outline=None, width=0, rot=0.0):
    pts = []
    for k in range(10):
        a = math.radians(-90 + rot + k * 36)
        rr = r if k % 2 == 0 else r * 0.45
        pts.append((cx + math.cos(a) * rr, cy + math.sin(a) * rr))
    d.polygon(pts, fill=fill, outline=outline, width=width)


def placar(L, d, t, esq, dir_, ge, gd, y=300, cor_esq=RED, cor_dir=WHITE, bump=-9.0):
    """placar no topo; bump = instante do último gol (pulsa o número)"""
    d.rounded_rectangle([90, y, 990, y + 340], 26, fill=DARK, outline=(64, 64, 64), width=3)
    put(L, txt(esq, "anton", 62, cor_esq, 0, 380), 290, y + 70)
    put(L, txt(dir_, "anton", 62, cor_dir, 0, 380), 790, y + 70)
    k = 1 + 0.35 * math.sin(math.pi * clamp((t - bump) / 0.35)) if 0 <= t - bump < 0.35 else 1
    put(L, txt(str(ge), "anton", 210, WHITE), 290, y + 220, k if ge else 1)
    put(L, txt("×", "anton", 100, GREY), W / 2, y + 220)
    put(L, txt(str(gd), "anton", 210, WHITE), 790, y + 220, k if gd else 1)


def seta(d, x0, y, x1, p, cor=RED, w=14):
    if p <= 0: return
    xe = lerp(x0, x1, eo(p))
    d.line([x0, y, xe, y], fill=cor, width=w)
    d.polygon([(xe + 26, y), (xe - 8, y - 26), (xe - 8, y + 26)], fill=cor)


def ondas(d, t, y0, n=5, amp=18, cor=(60, 60, 60), gap=46):
    for k in range(n):
        yy = y0 + k * gap
        pts = [(x, yy + amp * math.sin(x / 70 + t * 2.4 + k * 0.9)) for x in range(-20, W + 40, 20)]
        d.line(pts, fill=cor, width=6)


# ---------- fundo fixo ----------
bg = Image.new("RGB", (W, H), BG)
_dbg = ImageDraw.Draw(bg)
for r in range(0, 900, 5):
    a = int(20 * (1 - r / 900))
    _dbg.ellipse([W / 2 - r * 1.2, H / 2 - r * 1.6, W / 2 + r * 1.2, H / 2 + r * 1.6], outline=(14 + a,) * 3)
random.seed(3)
GRAIN = [Image.effect_noise((W, H), 30).convert("RGB") for _ in range(6)]
top = Image.new("RGBA", (W, H), (0, 0, 0, 0))
_dt = ImageDraw.Draw(top)
for i in range(0, W, 60):
    _dt.rectangle([i, 0, i + 30, 10], fill=RED); _dt.rectangle([i + 30, 0, i + 60, 10], fill=(0, 0, 0))
top.alpha_composite(txt("PLANTÃO DO URUBU.", "anton", 34, WHITE), (56, 66))
top.alpha_composite(txt("ARQUIVO RUBRO-NEGRO", "b", 22, RED), (56, 110))


def sc_fim(L, d, t, t0, t1):
    b = icon("banner_plantao")
    sc = 1000 / b.width
    put(L, b, W / 2, 820 + 60 * (1 - eo((t - t0) / 0.5)), sc * (0.85 + 0.15 * back((t - t0) / 0.5)), fade(t, t0, 0.35))
    put(L, txt("SEGUE PRA MAIS HISTÓRIA RUBRO-NEGRA", "b", 42, WHITE), W / 2, 1120, 1, fade(t, wt("histórias", t0)))


# ---------- legendas ----------
def _captions():
    cap, cur = [], []
    for i, w in enumerate(WORDS):
        cur.append(i)
        txtlen = sum(len(WORDS[k]["w"]) + 1 for k in cur)
        if w["w"][-1] in ",.:?!" or len(cur) >= 3 or txtlen > 16:
            cap.append(cur); cur = []
    if cur: cap.append(cur)
    return cap


def draw_caption(fr, t, CAP):
    for ci, c in enumerate(CAP):
        s0 = WORDS[c[0]]["s"] - 0.05
        s1 = WORDS[CAP[ci + 1][0]]["s"] - 0.05 if ci + 1 < len(CAP) else WORDS[c[-1]]["e"] + 0.4
        s1 = min(s1, WORDS[c[-1]]["e"] + 0.6)
        if s0 <= t < s1: break
    else:
        return
    f = font("x", 60)
    d = ImageDraw.Draw(fr)
    ws = [WORDS[k]["w"] for k in c]
    widths = [d.textlength(w, font=f) for w in ws]
    sp = d.textlength(" ", font=f)
    tot = sum(widths) + sp * (len(ws) - 1)
    if tot > 1000:  # palavra longa: reduz
        f = font("x", int(60 * 1000 / tot)); widths = [d.textlength(w, font=f) for w in ws]
        sp = d.textlength(" ", font=f); tot = sum(widths) + sp * (len(ws) - 1)
    x = (W - tot) / 2
    y = 1470 + 14 * (1 - eo((t - s0) / 0.15))
    for k, w, wd in zip(c, ws, widths):
        active = WORDS[k]["s"] - 0.03 <= t < max(WORDS[k]["e"], WORDS[k]["s"] + 0.18)
        if active:
            d.rounded_rectangle([x - 12, y - 4, x + wd + 12, y + 80], 12, fill=RED)
        d.text((x, y), w, font=f, fill=WHITE, stroke_width=0 if active else 4, stroke_fill=BG)
        x += wd + sp


# ---------- render ----------
def run(scenes, argv):
    """scenes: [(inicio, fim, função)]; a última vai até o fim do vídeo.
    argv[1] = saída .mp4 (sem áudio); argv[2:] = tempos para quadros de teste (PNG)."""
    scenes = [(max(0, a - 0.15) if i else 0, b - 0.15 if i < len(scenes) - 1 else TOTAL + 1, f)
              for i, (a, b, f) in enumerate(scenes)]
    CAP = _captions()
    out_v = argv[1]
    only = [float(x) for x in argv[2:]]

    def frame(t, fi):
        fr = bg.copy().convert("RGBA")
        for (a, b, fn) in scenes:
            if a - 0.001 <= t < b + 0.22:
                L = Image.new("RGBA", (W, H), (0, 0, 0, 0))
                fn(L, ImageDraw.Draw(L), t, a, b)
                alpha = (1 if a == 0 else fade(t, a, 0.22)) * (1 - clamp((t - b) / 0.22))
                if alpha < 0.99: L.putalpha(L.getchannel("A").point(lambda v: int(v * alpha)))
                fr.alpha_composite(L)
        fr.alpha_composite(top)
        draw_mascote(fr, t)
        if t < AL["duration"] + 0.3: draw_caption(fr, t, CAP)
        out = Image.blend(fr.convert("RGB"), GRAIN[fi % 6], 0.06)
        if t > TOTAL - 0.5:
            out = Image.blend(out, Image.new("RGB", (W, H), BG), clamp((t - (TOTAL - 0.5)) / 0.5))
        return out

    if only:
        base_ = os.path.splitext(out_v)[0]
        for t in only:
            frame(t, 0).save(f"{base_}_t{t:05.1f}.png")
        return
    n = int(TOTAL * FPS)
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                          "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "19",
                          "-pix_fmt", "yuv420p", out_v], stdin=subprocess.PIPE)
    for i in range(n):
        p.stdin.write(frame(i / FPS, i).tobytes())
        if i % 300 == 0: print(f"{i}/{n}", flush=True)
    p.stdin.close(); p.wait()
    print("ok", n)
