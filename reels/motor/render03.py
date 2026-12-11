"""Reel 03 — O Flamengo nasceu no mar (Arquivo Rubro-Negro)."""
import sys, math
import base; base.setup("align03.json")
from base import *

BLUE, OURO = (32, 70, 150), (217, 164, 65)


def barco(d, cx, cy, s, t):
    """barco a remo estilizado"""
    bob = 6 * math.sin(t * 2.4)
    cy += bob
    d.polygon([(cx - 230 * s, cy - 20 * s), (cx + 230 * s, cy - 20 * s), (cx + 170 * s, cy + 40 * s), (cx - 170 * s, cy + 40 * s)], fill=WHITE)
    for k in range(4):
        x = cx - 150 * s + k * 100 * s
        a = math.radians(30 + 18 * math.sin(t * 3 + k * 0.4))
        d.line([x, cy - 30 * s, x - math.cos(a) * 150 * s, cy + math.sin(a) * 150 * s], fill=RED, width=max(2, int(10 * s)))
        d.ellipse([x - 16 * s, cy - 70 * s, x + 16 * s, cy - 38 * s], fill=WHITE)


def camisa_listras(L, d, cx, cy, s, c1, c2, n=4, desbota=0.0):
    """camisa de listras largas desenhada (azul e ouro / rubro-negra)"""
    def mix(c): return tuple(int(lerp(v, 225, desbota)) for v in c)
    c1, c2 = mix(c1), mix(c2)
    w, h = 420 * s, 460 * s
    x0, y0 = cx - w / 2, cy - h / 2
    body = [(x0 + 70 * s, y0), (x0 + 160 * s, y0), (cx, y0 + 50 * s), (x0 + w - 160 * s, y0), (x0 + w - 70 * s, y0),
            (x0 + w + 40 * s, y0 + 110 * s), (x0 + w - 30 * s, y0 + 180 * s), (x0 + w - 70 * s, y0 + 140 * s),
            (x0 + w - 70 * s, y0 + h), (x0 + 70 * s, y0 + h), (x0 + 70 * s, y0 + 140 * s), (x0 + 30 * s, y0 + 180 * s), (x0 - 40 * s, y0 + 110 * s)]
    from PIL import Image, ImageDraw
    m = Image.new("L", (W, H), 0); ImageDraw.Draw(m).polygon(body, fill=255)
    st = Image.new("RGBA", (W, H), c1 + (255,)); ds = ImageDraw.Draw(st)
    bh = h / n
    for k in range(n):
        if k % 2: ds.rectangle([0, y0 + k * bh, W, y0 + (k + 1) * bh], fill=c2 + (255,))
    st.putalpha(m)
    L.alpha_composite(st)
    d.polygon(body, outline=WHITE, width=max(2, int(8 * s)))


def sc_mar(L, d, t, t0, t1):
    ondas(d, t, 1080, 5, 18, (55, 55, 55))
    put(L, txt("ANTES DO FUTEBOL", "anton", 110, WHITE), W / 2, 560 + rise(t, t0), 1, fade(t, wt("antes")))
    tm = wt("nasceu", S[1])
    put(L, txt("NASCEU NO MAR", "anton", 150, RED), W / 2, 760, pop(t, tm))
    if t >= tm: put(L, icon("barco"), W / 2, 1010 + 8 * math.sin(t * 2.4), 1.05 * pop(t, tm))


def sc_1895(L, d, t, t0, t1):
    ondas(d, t, 1060, 3, 14, (45, 45, 45))
    put(L, txt(str(1800 + counter(t, t0, 95, 0.7)), "anton", 300, GOLD), W / 2, 520, pop(t, t0))
    tr = wt("remadores", t0)
    if t >= tr - 0.1: put(L, icon("barco"), W / 2, 960 + 8 * math.sin(t * 2.4), 0.85 * pop(t, tr - 0.1))
    put(L, txt("JOVENS REMADORES", "b", 44, WHITE), W / 2, 790, 1, fade(t, wt("remadores", t0)))
    put(L, txt("GRUPO DE REGATAS", "anton", 110, WHITE), W / 2, 1180, pop(t, wt("Grupo", t0 + 0.5)))
    put(L, txt("DO FLAMENGO", "anton", 110, RED), W / 2, 1300, 1, fade(t, wt("Flamengo", t0 + 0.5)))


def sc_datas(L, d, t, t0, t1):
    t17, t15 = wt("17", t0), wt("15", t0)
    calendario(L, d, 300, 620, 0.95 * pop(t, t0 + 0.1), "NOV", 17)
    put(L, txt("FUNDAÇÃO", "anton", 64, WHITE), 300, 850, 1, fade(t, t17))
    calendario(L, d, 780, 620, 0.95 * pop(t, t15), "NOV", 15)
    put(L, txt("FESTA", "anton", 64, GOLD), 780, 850, 1, fade(t, t15 + 0.1))
    if t >= t15:
        seta(d, 470, 620, 600, (t - t15) / 0.4, GOLD, 10)
    put(L, txt("FERIADO DA PROCLAMAÇÃO", "anton", 80, WHITE), W / 2, 1030, 1, fade(t, wt("feriado", t0)))
    put(L, txt("DA REPÚBLICA", "anton", 80, WHITE), W / 2, 1120, 1, fade(t, wt("República", t0)))
    put(L, stamp("ANIVERSÁRIO SEMPRE NO FERIADO", 54, RED), W / 2, 1270, pop(t, wt("sempre", t0)))


def sc_cores(L, d, t, t0, t1):
    tn = wt("Não", t0)
    put(L, txt("E AS CORES?", "anton", 120, WHITE), W / 2, 420, 1, fade(t, t0))
    if t < wt("primeira", t0) - 0.1:
        put(L, txt("VERMELHO E PRETO?", "anton", 100, RED), W / 2, 800, pop(t, wt("vermelho", tn)))
        if t >= wt("preto", tn, end=True):
            d.line([150, 800, 930, 800], fill=WHITE, width=12)
        put(L, txt("NÃO!", "anton", 160, WHITE), W / 2, 1020, pop(t, tn))
    else:
        tp = wt("primeira", t0)
        camisa_listras(L, d, W / 2, 790, 1.15 * pop(t, tp), BLUE, OURO, 4)
        put(L, txt("AZUL E OURO", "anton", 130, GOLD), W / 2, 1150, pop(t, wt("azul", tp)))
        put(L, txt("EM LISTRAS LARGAS", "b", 44, WHITE), W / 2, 1270, 1, fade(t, wt("listras", tp)))


def sc_desbota(L, d, t, t0, t1):
    tdb = wt("desbotavam", t0)
    p = clamp((t - tdb) / 2.2)
    camisa_listras(L, d, W / 2, 760, 1.15, BLUE, OURO, 4, desbota=0.75 * eo(p))
    put(L, txt("VINHAM DA INGLATERRA", "anton", 96, WHITE), W / 2, 1110, 1, fade(t, wt("Inglaterra", t0)))
    put(L, stamp("E DESBOTAVAM", 74, RED), W / 2, 1250, pop(t, tdb))
    put(L, txt("SOL + ÁGUA DO MAR", "b", 40, GOLD), W / 2, 1360, 1, fade(t, wt("sol", tdb)))


def sc_1896(L, d, t, t0, t1):
    put(L, txt(str(1800 + counter(t, t0, 96, 0.7)), "anton", 240, GOLD), W / 2, 470, pop(t, t0))
    tv = wt("vermelho", t0)
    put(L, icon("camisa"), W / 2, 830, 1.0 * pop(t, tv))
    tn = wt("Nascia", t0)
    put(L, txt("NASCIA O", "anton", 96, WHITE), W / 2, 1140, 1, fade(t, tn))
    put(L, txt("RUBRO-NEGRO", "anton", 170, RED), W / 2, 1290, pop(t, wt("rubro", tn)))


def sc_futebol(L, d, t, t0, t1):
    put(L, icon("bola"), W / 2, 640 + rise(t, t0, 120, 0.5), 0.75 * pop(t, t0))
    put(L, txt("E O FUTEBOL?", "anton", 120, WHITE), W / 2, 960, 1, fade(t, t0 + 0.1))
    tc = wt("chegou", t0)
    put(L, txt("SÓ EM", "anton", 90, GREY), W / 2, 1100, 1, fade(t, tc))
    put(L, txt("1911", "anton", 200, RED), W / 2, 1270, pop(t, wt("1911", t0)))


def sc_racha(L, d, t, t0, t1):
    put(L, txt("JOGADORES DO", "b", 44, GREY), 300, 520, 1, fade(t, t0))
    put(L, txt("FLUMINENSE", "anton", 110, WHITE), 300, 620, 1, fade(t, wt("Fluminense", t0)))
    put(L, stamp("CAMPEÕES DA CIDADE", 46, GOLD), 300, 760, pop(t, wt("campeões", t0)))
    tb = wt("brigaram", t0)
    sh = math.sin(t * 40) * 10 * clamp(1 - (t - tb) / 0.6)
    put(L, icon("cartao_amarelo_vermelho"), 800 + sh, 640, 0.55 * pop(t, tb))
    put(L, txt("BRIGARAM COM O CLUBE", "anton", 80, RED), W / 2, 930, 1, fade(t, tb))
    tf = wt("Foram", t0)
    seta(d, 220, 1080, 760, (t - tf) / 0.6, RED, 14)
    for k in range(3):
        put(L, icon("jogador_correndo"), lerp(200, 660, eo(clamp((t - tf) / 1.2))) + k * 70, 1080, 0.26 * pop(t, wt("saíram", t0) + k * 0.1))
    put(L, txt("FLAMENGO", "anton", 150, RED), W / 2, 1250, pop(t, wt("Flamengo", tf)))


def sc_flaflu(L, d, t, t0, t1):
    tv = wt("venceu", t0)
    ttres = wt("três", tv)
    tdois = wt("dois", ttres)
    placar(L, d, t, "FLUMINENSE", "FLAMENGO", 3 if t >= ttres else 0, 2 if t >= tdois else 0, y=420, cor_esq=WHITE, cor_dir=RED,
           bump=tdois if t >= tdois else ttres)
    put(L, txt("1912", "anton", 180, GOLD), W / 2, 960, pop(t, t0 + 0.1))
    put(L, txt("O PRIMEIRO FLA-FLU DA HISTÓRIA", "anton", 76, WHITE), W / 2, 1120, 1, fade(t, wt("primeiro", t0)))


def sc_torcida(L, d, t, t0, t1):
    put(L, txt("MAIS DE UM SÉCULO DEPOIS", "b", 44, GREY), W / 2, 460, 1, fade(t, t0))
    put(L, icon("torcida"), W / 2, 760, 1.1 * pop(t, wt("virou", t0)))
    put(L, txt("A MAIOR TORCIDA", "anton", 130, WHITE), W / 2, 1080, pop(t, wt("maior", t0)))
    put(L, txt("DO BRASIL", "anton", 130, RED), W / 2, 1220, 1, fade(t, wt("Brasil", t0)))


def sc_nome(L, d, t, t0, t1):
    ondas(d, t, 1180, 3, 16, (50, 50, 50))
    put(L, txt("O NOME AINDA LEMBRA", "anton", 90, WHITE), W / 2, 420, 1, fade(t, t0))
    tc = wt("Clube", t0)
    for k, (w, col, ww) in enumerate([("CLUBE DE", WHITE, "Clube"), ("REGATAS", RED, "Regatas"), ("DO FLAMENGO", WHITE, "Flamengo")]):
        put(L, txt(w, "anton", 150, col), W / 2, 640 + k * 165, pop(t, wt(ww, tc) if t >= tc else 1e9))
    put(L, txt("ONDE TUDO COMEÇOU", "b", 44, GOLD), W / 2, 560, 1, fade(t, wt("onde", t0)) * (1 - fade(t, tc)))


SCENES = [(0, S[2], sc_mar), (S[2], S[3], sc_1895), (S[3], S[6], sc_datas), (S[6], S[9], sc_cores), (S[9], S[10], sc_desbota),
          (S[10], S[12], sc_1896), (S[12], S[14], sc_futebol), (S[14], S[16], sc_racha), (S[16], S[19], sc_flaflu),
          (S[19], S[20], sc_torcida), (S[20], S[22], sc_nome), (S[22], 0, sc_fim)]
base.MASCOTE[:] = [(0.3, S[2] - 0.3, 1, "d"), (S[6], S[9] - 0.2, 6, "e"), (S[10], S[12] - 0.2, 2, "d"),
                  (S[14], S[16] - 0.2, 8, "e"), (wt("venceu", S[16]), S[19] - 0.2, 7, "d"), (S[19], S[20] - 0.2, 5, "e")]
base.run(SCENES, sys.argv)
