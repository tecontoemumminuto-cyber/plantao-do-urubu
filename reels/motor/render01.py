"""Reel 01 — O dia em que o Flamengo parou o mundo (Arquivo Rubro-Negro)."""
import json, math, subprocess, sys, random
from functools import lru_cache
from PIL import Image, ImageDraw, ImageFont

W, H, FPS = 1080, 1920, 30
RED, WHITE, GOLD, GREY, BG = (215, 20, 26), (244, 241, 234), (217, 164, 65), (120, 120, 120), (14, 14, 14)
FD = "/usr/share/fonts/truetype/google-fonts/ofl/"
ICON = __import__("os").path.join(__import__("os").path.dirname(__file__), "icones/png/")
AL = json.load(open(__import__("os").path.join(__import__("os").path.dirname(__file__), "align01.json"), encoding="utf-8"))
WORDS, SENT = AL["words"], AL["sentences"]
TAIL = 2.6
TOTAL = AL["duration"] + TAIL
OUTV = sys.argv[1] if len(sys.argv) > 1 else "/home/claude/reels/v01_noaudio.mp4"
ONLY = [float(x) for x in sys.argv[2:]]  # tempos para frames de teste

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

def wt(word, after=0.0, end=False):
    """tempo de início (ou fim) da 1ª palavra que começa com `word` depois de `after`"""
    for w in WORDS:
        if w["s"] >= after - 0.01 and w["w"].strip(",.:").lower().startswith(word.lower()):
            return w["e"] if end else w["s"]
    raise KeyError(word)

S = [s["s"] for s in SENT]

@lru_cache(None)
def icon(name): return Image.open(ICON + name + ".png").convert("RGBA")

@lru_cache(None)
def txt(text, kind, size, color, stroke=0):
    f = font(kind, size)
    d0 = ImageDraw.Draw(Image.new("RGBA", (1, 1)))
    l, t, r, b = d0.textbbox((0, 0), text, font=f, stroke_width=stroke)
    im = Image.new("RGBA", (r - l + 8, b - t + 8), (0, 0, 0, 0))
    ImageDraw.Draw(im).text((4 - l, 4 - t), text, font=f, fill=color, stroke_width=stroke, stroke_fill=BG)
    return im

@lru_cache(None)
def stamp(text, size, color):
    t = txt(text, "anton", size, color)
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
    if s <= 0.02 or a <= 0.02: return
    key = id(spr); SPR[key] = spr
    im = scaled(key, round(s / 0.015) * 0.015) if abs(s - 1) > 0.008 else spr
    if a < 0.98:
        im = im.copy(); im.putalpha(im.getchannel("A").point(lambda v: int(v * a)))
    x, y = int(cx - im.width / 2), int(cy - im.height / 2)
    # recorte seguro
    sx, sy = max(0, -x), max(0, -y)
    ex, ey = min(im.width, W - x), min(im.height, H - y)
    if ex <= sx or ey <= sy: return
    if sx or sy or ex < im.width or ey < im.height: im = im.crop((sx, sy, ex, ey))
    layer.alpha_composite(im, (x + sx, y + sy))

def pop(t, t0, dur=0.45): return back((t - t0) / dur) if t >= t0 else 0.0
def fade(t, t0, dur=0.3): return eo((t - t0) / dur)

# ---------- fundo fixo ----------
bg = Image.new("RGB", (W, H), BG)
dbg = ImageDraw.Draw(bg)
for r in range(0, 900, 5):
    a = int(20 * (1 - r / 900))
    dbg.ellipse([W / 2 - r * 1.2, H / 2 - r * 1.6, W / 2 + r * 1.2, H / 2 + r * 1.6], outline=(14 + a,) * 3)
random.seed(3)
GRAIN = [Image.effect_noise((W, H), 30).convert("RGB") for _ in range(6)]
top = Image.new("RGBA", (W, H), (0, 0, 0, 0))
dt = ImageDraw.Draw(top)
for i in range(0, W, 60):
    dt.rectangle([i, 0, i + 30, 10], fill=RED); dt.rectangle([i + 30, 0, i + 60, 10], fill=(0, 0, 0))
top.alpha_composite(txt("PLANTÃO DO URUBU.", "anton", 34, WHITE), (56, 66))
top.alpha_composite(txt("ARQUIVO RUBRO-NEGRO", "b", 22, RED), (56, 110))

# ---------- cenas ----------
def sc_data(L, d, t, t0, t1):
    put(L, icon("calendario"), W / 2, 620, 0.62 * pop(t, t0 + 0.05))
    put(L, stamp("13 . 12 . 1981", 74, RED), W / 2, 930, pop(t, wt("dezembro")))
    tq = wt("Tóquio")
    put(L, icon("globo_pin"), W / 2 - 250, 1150, 0.32 * pop(tq, tq) if t >= tq else 0)
    put(L, txt("TÓQUIO • JAPÃO", "anton", 96, GOLD), W / 2 + 70, 1150 + 40 * (1 - eo((t - tq) / 0.4)), 1, fade(t, tq))

def sc_favorito(L, d, t, t0, t1):
    put(L, icon("estrela_titulo"), W / 2, 760, 1.15, 0.12 * fade(t, t0))
    put(L, txt("LIVERPOOL", "anton", 200, WHITE), W / 2, 760 + 30 * (1 - eo((t - t0) / 0.4)), 1, fade(t, t0))
    put(L, stamp("FAVORITO", 80, GOLD), W / 2, 1010, pop(t, wt("favorito")))

def sc_45(L, d, t, t0, t1):
    cx, cy, R = W / 2, 690, 230
    p = clamp((t - t0) / (wt("Flamengo", t0) - t0 + 0.2))
    d.ellipse([cx - R - 22, cy - R - 22, cx + R + 22, cy + R + 22], fill=WHITE)
    d.ellipse([cx - R, cy - R, cx + R, cy + R], fill=(20, 20, 20))
    d.rectangle([cx - 40, cy - R - 80, cx + 40, cy - R - 30], fill=WHITE)
    if p > 0: d.pieslice([cx - R, cy - R, cx + R, cy + R], -90, -90 + 360 * p * 0.75, fill=RED)
    for k in range(12):
        a = math.radians(k * 30)
        d.line([cx + math.sin(a) * (R - 10), cy - math.cos(a) * (R - 10), cx + math.sin(a) * (R - 40), cy - math.cos(a) * (R - 40)], fill=WHITE, width=8)
    a = math.radians(360 * p * 0.75)
    d.line([cx, cy, cx + math.sin(a) * (R - 55), cy - math.cos(a) * (R - 55)], fill=WHITE, width=14)
    d.ellipse([cx - 18, cy - 18, cx + 18, cy + 18], fill=WHITE)
    put(L, txt(f"{int(round(45 * eo(p)))}'", "anton", 150, GOLD), W / 2, 1040)
    tf = wt("Flamengo", t0)
    put(L, txt("O FLAMENGO", "anton", 150, RED), W / 2, 1230, pop(t, tf))

def sc_europa(L, d, t, t0, t1):
    put(L, icon("taca_estadual"), W / 2, 660 + 120 * (1 - eo((t - t0) / 0.6)), 0.95, fade(t, t0))
    put(L, txt("CAMPEÕES DA EUROPA", "anton", 104, WHITE), W / 2, 1040, pop(t, wt("campeões")))
    put(L, txt("LIVERPOOL • 1981", "b", 44, GOLD), W / 2, 1150, 1, fade(t, wt("Europa")))

def sc_liberta(L, d, t, t0, t1):
    tb, tz = wt("três", t0), wt("com", wt("Montevidéu"))
    a1 = 1 - fade(t, tz - 0.1, 0.25)
    put(L, icon("taca_libertadores"), W / 2, 620 + 140 * (1 - eo((t - t0) / 0.7)), 0.95, fade(t, t0) * a1)
    put(L, txt("1ª LIBERTADORES", "anton", 120, RED), W / 2, 1030, pop(t, wt("primeira")), a1)
    put(L, stamp("23 . 11 . 1981", 60, GOLD), W / 2, 1180, pop(t, tb), a1)
    put(L, txt("JOGO-DESEMPATE EM MONTEVIDÉU", "b", 40, WHITE), W / 2, 1290, 1, fade(t, wt("jogo")) * a1)
    if t >= tz - 0.1:
        put(L, icon("camisa_10"), W / 2, 640 + 60 * (1 - eo((t - tz) / 0.4)), 0.95, fade(t, tz - 0.1))
        put(L, txt("ZICO", "anton", 160, WHITE), W / 2, 1010, pop(t, wt("Zico", tz)))
        for k in range(2):
            put(L, icon("bola"), W / 2 - 90 + k * 180, 1210, 0.28 * pop(t, wt("dois", tz) + k * 0.18))
        put(L, txt("2 GOLS", "anton", 64, GOLD), W / 2, 1340, 1, fade(t, wt("gols", tz)))

RIO, TOK = (290, 1060), (800, 600)
def arc(p):
    x = RIO[0] + (TOK[0] - RIO[0]) * p
    y = RIO[1] + (TOK[1] - RIO[1]) * p - math.sin(math.pi * p) * 300
    return x, y

def sc_mapa(L, d, t, t0, t1):
    cx, cy, R = W / 2, 820, 440
    g = (48, 48, 48)
    for k in range(-4, 5):
        yy = cy + R * math.sin(math.radians(k * 18)); half = R * math.cos(math.radians(k * 18))
        d.line([cx - half, yy, cx + half, yy], fill=g, width=2)
    for k in range(1, 7):
        rx = R * k / 7; d.ellipse([cx - rx, cy - R, cx + rx, cy + R], outline=g, width=2)
    d.ellipse([cx - R, cy - R, cx + R, cy + R], outline=(70, 70, 70), width=3)
    tk = wt("dezoito")
    p = clamp((t - (t0 + 0.4)) / (wt("Tóquio", tk, end=True) - t0 - 0.4))
    n = int(80 * p)
    pts = [arc(i / 80) for i in range(n + 1)]
    for i in range(0, n - 1, 2):
        d.line([pts[i], pts[i + 1]], fill=RED, width=9)
    for (pt, name, dx, dy, tt) in [(RIO, "RIO DE JANEIRO", -40, 70, t0 + 0.1), (TOK, "TÓQUIO", 0, -80, wt("Tóquio", tk))]:
        s = pop(t, tt)
        if s > 0:
            d.ellipse([pt[0] - 18 * s, pt[1] - 18 * s, pt[0] + 18 * s, pt[1] + 18 * s], fill=WHITE)
            d.ellipse([pt[0] - 34 * s, pt[1] - 34 * s, pt[0] + 34 * s, pt[1] + 34 * s], outline=RED, width=5)
            put(L, txt(name, "b", 38, WHITE), pt[0] + dx, pt[1] + dy, 1, clamp(s))
    if 0 < p < 1:
        x, y = arc(p); x2, y2 = arc(min(1, p + 0.01))
        ang = math.degrees(math.atan2(-(y2 - y), x2 - x))
        SPR_PL = icon("aviao").rotate(ang - 35, resample=Image.BICUBIC, expand=False)
        put(L, SPR_PL, x, y, 0.3)
    km = int(18500 * eo(clamp((t - tk) / 1.6))) if t >= tk else 0
    put(L, txt(f"{km:,}".replace(",", ".") + " KM", "anton", 170, GOLD), W / 2, 1370, 1, fade(t, tk - 0.2))

def sc_estadio(L, d, t, t0, t1):
    put(L, icon("estadio"), W / 2, 640, 1.2 * pop(t, t0))
    tp = wt("sessenta")
    n = int(62000 * eo(clamp((t - tp) / 1.4))) if t >= tp else 0
    put(L, txt(f"{n:,}".replace(",", "."), "anton", 210, GOLD), W / 2, 1040, 1, fade(t, tp - 0.15))
    put(L, txt("PESSOAS", "anton", 90, WHITE), W / 2, 1220, pop(t, wt("pessoas")))

def sc_pouco(L, d, t, t0, t1):
    sh = math.sin(t * 40) * 10 * clamp(1 - (t - t0) / 0.8)
    put(L, icon("apito"), W / 2 + sh, 700, 0.9 * pop(t, t0))
    put(L, txt("E O JOGO", "anton", 140, WHITE), W / 2, 1040, 1, fade(t, t0 + 0.1))
    put(L, txt("DUROU POUCO.", "anton", 140, RED), W / 2, 1200, pop(t, wt("durou", t0)))

G1, G2, G3 = wt("um", S[11]), wt("dois", S[13]), wt("Três", S[15])
GOALS = [(G1, 13, "NUNES"), (G2, 34, "ADÍLIO"), (G3, 41, "NUNES")]
def sc_gols(L, d, t, t0, t1):
    # placar
    d.rounded_rectangle([90, 300, 990, 640], 26, fill=(24, 24, 24), outline=(64, 64, 64), width=3)
    put(L, txt("FLAMENGO", "anton", 62, RED), 290, 370)
    put(L, txt("LIVERPOOL", "anton", 62, WHITE), 790, 370)
    sc = sum(1 for g in GOALS if t >= g[0])
    last = max([g[0] for g in GOALS if t >= g[0]], default=-9)
    put(L, txt(str(sc), "anton", 210, WHITE), 290, 520, 1 + 0.35 * math.sin(math.pi * clamp((t - last) / 0.35)) if t - last < 0.35 else 1)
    put(L, txt("×", "anton", 100, GREY), W / 2, 520)
    put(L, txt("0", "anton", 210, WHITE), 790, 520)
    # ação
    acts = [(S[10], "jogador_correndo"), (wt("Nunes", S[10]), "jogador_correndo"), (G1 - 0.05, "bola_rede"),
            (S[12], "jogador_chutando"), (wt("goleiro", S[12]), "goleiro"), (wt("Adílio", S[12]), "jogador_chutando"), (G2 - 0.05, "bola_rede"),
            (S[14], "cronometro"), (wt("outro", S[14]), "jogador_correndo"), (wt("Nunes", wt("outro", S[14])), "artilheiro_comemorando")]
    cur = max([a for a in acts if t >= a[0]], key=lambda a: a[0], default=acts[0])
    drift = 30 * math.sin((t - cur[0]) * 2.2) if cur[1].startswith("jogador") else 0
    put(L, icon(cur[1]), W / 2 + drift, 900, 0.68 * back((t - cur[0]) / 0.35))
    # linha do tempo
    y = 1170
    put(L, txt("1º TEMPO", "b", 30, GREY), 160, y - 70)
    put(L, txt("INTERVALO", "b", 30, GREY), 910, y - 70)
    d.line([90, y, 990, y], fill=(70, 70, 70), width=7)
    reach = max([g[1] for g in GOALS if t >= g[0]], default=0)
    if reach: d.line([90, y, 90 + 900 * reach / 45, y], fill=RED, width=7)
    for gt, m, name in GOALS:
        if t >= gt:
            x = 90 + 900 * m / 45; s = pop(t, gt, 0.4)
            d.ellipse([x - 24 * s, y - 24 * s, x + 24 * s, y + 24 * s], fill=RED, outline=WHITE, width=4)
            put(L, txt(name, "b", 32, WHITE), x, y + 62, 1, clamp(s))
            put(L, txt(f"{m}'", "b", 26, GOLD), x, y + 100, 1, clamp(s))

def sc_zico(L, d, t, t0, t1):
    put(L, icon("camisa_10"), W / 2, 560, 0.8 * pop(t, t0))
    put(L, txt("ZICO", "anton", 150, WHITE), W / 2, 860, 1, fade(t, t0 + 0.1))
    put(L, txt("0 GOLS", "b", 44, GREY), W / 2, 970, 1, fade(t, wt("marcou")) * (1 - fade(t, wt("participou"))))
    tp = wt("três", S[17])
    for k in range(3):
        put(L, icon("bola"), W / 2 - 170 + k * 170, 1060, 0.24 * pop(t, tp + k * 0.15))
    put(L, txt("PARTICIPOU DOS 3 GOLS", "b", 42, WHITE), W / 2, 1160, 1, fade(t, wt("gols", tp)))
    tm = wt("melhor", S[17])
    put(L, icon("medalha"), W / 2 - 340, 1290, 0.3 * pop(t, tm))
    put(L, txt("MELHOR EM CAMPO", "anton", 80, GOLD), W / 2 + 90, 1290, pop(t, tm + 0.1))

def sc_mundial(L, d, t, t0, t1):
    cx, cy = W / 2, 640
    rot = (t - t0) * 12
    for k in range(16):
        a = math.radians(rot + k * 22.5)
        a2 = a + math.radians(7)
        L2 = 700 * fade(t, t0, 0.6)
        d.polygon([(cx, cy), (cx + math.cos(a) * L2, cy + math.sin(a) * L2), (cx + math.cos(a2) * L2, cy + math.sin(a2) * L2)], fill=(42, 34, 20))
    put(L, icon("taca_mundial"), cx, cy + 160 * (1 - eo((t - t0) / 0.8)), 1.0, fade(t, t0))
    put(L, txt("PRIMEIRO TÍTULO MUNDIAL", "anton", 92, WHITE), W / 2, 1040, pop(t, wt("primeiro", t0)))
    put(L, txt("DE UM CLUBE BRASILEIRO", "anton", 72, RED), W / 2, 1140, 1, fade(t, wt("clube", t0)))
    put(L, stamp("DESDE O SANTOS DE PELÉ", 48, GOLD), W / 2, 1270, pop(t, wt("Santos", t0)))

POS = {"Raul": (0.5, 0.92), "Leandro": (0.84, 0.72), "Marinho": (0.62, 0.76), "Mozer": (0.38, 0.76), "Júnior": (0.16, 0.72),
       "Andrade": (0.5, 0.52), "Adílio": (0.76, 0.46), "Zico": (0.24, 0.46),
       "Tita": (0.82, 0.22), "Nunes": (0.5, 0.15), "Lico": (0.18, 0.22)}
def sc_escalacao(L, d, t, t0, t1):
    x0, y0, x1, y1 = 120, 250, 960, 1380
    d.rectangle([x0, y0, x1, y1], fill=(22, 60, 36))
    for i in range(10):
        if i % 2 == 0: d.rectangle([x0, y0 + i * (y1 - y0) / 10, x1, y0 + (i + 1) * (y1 - y0) / 10], fill=(25, 68, 40))
    lw = (235, 235, 225)
    d.rectangle([x0 + 20, y0 + 20, x1 - 20, y1 - 20], outline=lw, width=5)
    my = (y0 + y1) / 2
    d.line([x0 + 20, my, x1 - 20, my], fill=lw, width=5)
    d.ellipse([W / 2 - 90, my - 90, W / 2 + 90, my + 90], outline=lw, width=5)
    for yb, sgn in ((y0 + 20, 1), (y1 - 20, -1)):
        d.rectangle(sorted_box(W / 2 - 200, yb, W / 2 + 200, yb + sgn * 170), outline=lw, width=5)
        d.rectangle(sorted_box(W / 2 - 90, yb, W / 2 + 90, yb + sgn * 60), outline=lw, width=5)
    start = S[19] - 0.3
    for name, (px, py) in POS.items():
        tt = wt(name, start)
        s = pop(t, tt, 0.4)
        if s <= 0: continue
        x, y = x0 + (x1 - x0) * px, y0 + (y1 - y0) * py
        d.ellipse([x - 34 * s, y - 34 * s, x + 34 * s, y + 34 * s], fill=RED, outline=WHITE, width=5)
        put(L, txt(name.upper(), "x", 34, WHITE, 5), x, y + 62, 1, clamp(s))
    tb = S[22]
    if t >= tb:
        a = fade(t, tb)
        d.rectangle([x0, 256, x1, 372], fill=(14, 14, 14, int(235 * a)))
        put(L, txt("TODO RUBRO-NEGRO SABE DE COR", "anton", 78, GOLD), W / 2, 314, 1, a)

def sorted_box(a, b, c, e): return [min(a, c), min(b, e), max(a, c), max(b, e)]

def sc_45anos(L, d, t, t0, t1):
    n = int(round(45 * eo(clamp((t - t0) / 1.3))))
    put(L, txt(str(n), "anton", 380, RED), W / 2, 560)
    put(L, txt("ANOS DEPOIS", "anton", 100, WHITE), W / 2, 830, pop(t, wt("anos", t0)))
    tp = wt("dia", t0)
    for i, (line, col) in enumerate([("O DIA EM QUE", WHITE), ("O FLAMENGO", RED), ("PAROU O MUNDO", WHITE)]):
        put(L, txt(line, "anton", 112, col), W / 2, 1010 + i * 125, pop(t, tp + i * 0.35))

def sc_fim(L, d, t, t0, t1):
    b = icon("banner_plantao")
    sc = 1000 / b.width
    put(L, b, W / 2, 820 + 60 * (1 - eo((t - t0) / 0.5)), sc * (0.85 + 0.15 * back((t - t0) / 0.5)), fade(t, t0, 0.35))
    put(L, txt("SEGUE PRA MAIS HISTÓRIA RUBRO-NEGRA", "b", 42, WHITE), W / 2, 1120, 1, fade(t, wt("histórias", t0)))

SCENES = [(0, S[2], sc_data), (S[2], S[3], sc_favorito), (S[3], S[4], sc_45), (S[4], S[5], sc_europa),
          (S[5], S[6], sc_liberta), (S[6], S[8], sc_mapa), (S[8], S[9], sc_estadio), (S[9], S[10], sc_pouco),
          (S[10], S[16], sc_gols), (S[16], S[18], sc_zico), (S[18], S[19], sc_mundial), (S[19], S[23], sc_escalacao),
          (S[23], S[24], sc_45anos), (S[24], TOTAL + 1, sc_fim)]
# cada cena começa um pouco antes da fala (antecipação visual)
SCENES = [(max(0, a - 0.15) if i else 0, b - 0.15 if i < len(SCENES) - 1 else b, f) for i, (a, b, f) in enumerate(SCENES)]

# ---------- legendas ----------
CAP, cur = [], []
for i, w in enumerate(WORDS):
    cur.append(i)
    txtlen = sum(len(WORDS[k]["w"]) + 1 for k in cur)
    if w["w"][-1] in ",.:" or len(cur) >= 3 or txtlen > 16:
        CAP.append(cur); cur = []
if cur: CAP.append(cur)

def draw_caption(fr, t):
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
    x = (W - sum(widths) - sp * (len(ws) - 1)) / 2
    y = 1470 + 14 * (1 - eo((t - s0) / 0.15))
    for k, w, wd in zip(c, ws, widths):
        active = WORDS[k]["s"] - 0.03 <= t < max(WORDS[k]["e"], WORDS[k]["s"] + 0.18)
        if active:
            d.rounded_rectangle([x - 12, y - 4, x + wd + 12, y + 80], 12, fill=RED)
        d.text((x, y), w, font=f, fill=WHITE, stroke_width=0 if active else 4, stroke_fill=BG)
        x += wd + sp

# ---------- render ----------
def frame(t, fi):
    fr = bg.copy().convert("RGBA")
    for (a, b, fn) in SCENES:
        if a - 0.001 <= t < b + 0.22:
            L = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            fn(L, ImageDraw.Draw(L), t, a, b)
            alpha = (1 if a == 0 else fade(t, a, 0.22)) * (1 - clamp((t - b) / 0.22))
            if alpha < 0.99: L.putalpha(L.getchannel("A").point(lambda v: int(v * alpha)))
            fr.alpha_composite(L)
    fr.alpha_composite(top)
    if t < AL["duration"] + 0.3: draw_caption(fr, t)
    out = Image.blend(fr.convert("RGB"), GRAIN[fi % 6], 0.06)
    if t > TOTAL - 0.5:
        out = Image.blend(out, Image.new("RGB", (W, H), BG), clamp((t - (TOTAL - 0.5)) / 0.5))
    return out

if ONLY:
    for t in ONLY:
        frame(t, 0).save(f"/home/claude/reels/test_{t:05.1f}.png")
    sys.exit()

n = int(TOTAL * FPS)
p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
                      "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-pix_fmt", "yuv420p", OUTV], stdin=subprocess.PIPE)
for i in range(n):
    p.stdin.write(frame(i / FPS, i).tobytes())
    if i % 300 == 0: print(f"{i}/{n}", flush=True)
p.stdin.close(); p.wait()
print("ok", n)
