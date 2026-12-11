"""Reel 02 — Por que o urubu (Arquivo Rubro-Negro)."""
import sys, math
import base; base.setup("align02.json")
from base import *


def sc_ofensa(L, d, t, t0, t1):
    put(L, icon("urubu_silhueta"), W / 2, 640, 1.1, 0.18 * fade(t, t0))
    put(L, txt("URUBU", "anton", 260, WHITE), W / 2, 760 + rise(t, t0), 1, fade(t, t0))
    put(L, stamp("ERA UMA OFENSA", 90, RED), W / 2, 1060, pop(t, wt("ofensa")))


def sc_provoca(L, d, t, t0, t1):
    sh = math.sin(t * 30) * 8 * clamp(1 - (t - t0) / 0.6)
    put(L, icon("megafone"), W / 2 + sh, 560, 0.7 * pop(t, t0))
    put(L, txt("RIVAIS PROVOCAVAM", "anton", 110, WHITE), W / 2, 860, 1, fade(t, wt("chamavam")))
    tp = wt("apelido")
    put(L, stamp("PRECONCEITO", 84, RED), W / 2, 1040, pop(t, wt("preconceito", tp)))
    put(L, txt("CONTRA A TORCIDA MAIS POPULAR DO RIO", "b", 42, GOLD), W / 2, 1180, 1, fade(t, wt("torcida", tp)))


def sc_1969(L, d, t, t0, t1):
    put(L, txt("ATÉ", "anton", 120, WHITE), W / 2, 620, 1, fade(t, t0))
    n = 1900 + counter(t, t0, 69, 0.7)
    put(L, txt(str(n), "anton", 330, RED), W / 2, 900, pop(t, t0))


def sc_classico(L, d, t, t0, t1):
    tl = wt("levou", t0)
    a1 = 1 - fade(t, tl - 0.1, 0.25)
    put(L, icon("estadio"), W / 2, 600, 1.1 * pop(t, t0), a1)
    put(L, txt("FLAMENGO × BOTAFOGO", "anton", 104, WHITE), W / 2, 920, 1, fade(t, wt("Botafogo", t0)) * a1)
    put(L, txt("MARACANÃ", "anton", 80, GOLD), W / 2, 1050, pop(t, wt("Maracanã", t0)), a1)
    put(L, txt("UM GRUPO DE AMIGOS FLAMENGUISTAS", "b", 40, WHITE), W / 2, 1170, 1, fade(t, wt("grupo", t0)) * a1)
    if t >= tl - 0.1:
        put(L, icon("urubu_silhueta"), W / 2, 620 + rise(t, tl, 80, 0.5), 1.15 * pop(t, tl))
        put(L, txt("UM URUBU DE VERDADE", "anton", 110, RED), W / 2, 930, pop(t, wt("urubu", tl)))
        put(L, txt("NA ARQUIBANCADA", "anton", 80, WHITE), W / 2, 1050, 1, fade(t, wt("arquibancada", tl)))
        put(L, stamp("BANDEIRA DO FLA AMARRADA NOS PÉS", 46, GOLD), W / 2, 1190, pop(t, wt("bandeira", tl)))


def sc_solta(L, d, t, t0, t1):
    te = wt("explodiu", t0)
    put(L, icon("campo"), W / 2, 1060, 0.85, fade(t, t0) * (1 - fade(t, te, 0.2)))
    p = eo(clamp((t - t0) / (wt("gramado", t0, end=True) - t0)))
    x = lerp(W / 2 - 260, W / 2, p) + 40 * math.sin(t * 3)
    y = lerp(380, 860, p)
    put(L, icon("urubu_silhueta"), x, y, lerp(0.6, 0.95, p), 1 - fade(t, te, 0.2))
    put(L, txt("A AVE FOI SOLTA", "anton", 96, WHITE), W / 2, 360, 1, fade(t, t0 + 0.2) * (1 - fade(t, te, 0.2)))
    if t >= te:
        sh = math.sin(t * 50) * 14 * clamp(1 - (t - te) / 0.7)
        put(L, icon("torcida"), W / 2 + sh, 620, 1.0 * pop(t, te))
        put(L, txt("O ESTÁDIO", "anton", 150, WHITE), W / 2 + sh, 900, pop(t, te))
        put(L, txt("EXPLODIU", "anton", 190, RED), W / 2 - sh, 1080, pop(t, te + 0.15))


def sc_grito(L, d, t, t0, t1):
    put(L, icon("torcida"), W / 2, 560, 0.9, fade(t, t0))
    put(L, txt("A TORCIDA INTEIRA GRITOU", "b", 46, GOLD), W / 2, 800, 1, fade(t, t0 + 0.1))
    t1a = wt("é", t0 + 0.3)
    t2a = wt("é", t1a + 0.3)
    for k, (tt, col) in enumerate([(t1a, WHITE), (t2a, RED)]):
        sh = math.sin(t * 40) * 6 * clamp(1 - (t - tt) / 0.5)
        put(L, txt("É URUBU!", "anton", 180, col), W / 2 + sh, 960 + k * 200, pop(t, tt))


def sc_placar(L, d, t, t0, t1):
    tv = wt("venceu", t0)
    gf = 2 if t >= wt("dois", tv) else 0
    gb = 1 if t >= wt("um", tv) else 0
    placar(L, d, t, "FLAMENGO", "BOTAFOGO", gf, gb, y=420, bump=max(wt("dois", tv), wt("um", tv)) if gb else wt("dois", tv))
    put(L, txt("E O FLAMENGO AINDA VENCEU", "anton", 84, WHITE), W / 2, 920, 1, fade(t, t0 + 0.2))
    put(L, icon("artilheiro_comemorando"), W / 2, 1180, 0.55 * pop(t, wt("venceu", t0)))


def sc_popeye(L, d, t, t0, t1):
    put(L, txt("ATÉ ENTÃO, O MASCOTE ERA", "b", 46, GREY), W / 2, 560, 1, fade(t, t0))
    put(L, txt("O MARINHEIRO POPEYE", "anton", 120, WHITE), W / 2, 700, pop(t, wt("marinheiro", t0)))
    tr = wt("tradição", t0)
    ondas(d, t, 900, 3, 16, (50, 50, 50))
    put(L, stamp("TRADIÇÃO NO REMO", 70, GOLD), W / 2, 1150, pop(t, tr))


def sc_ninguem(L, d, t, t0, t1):
    put(L, icon("urubu_silhueta"), W / 2, 640 + rise(t, t0, 100, 0.5), 1.3 * pop(t, t0))
    put(L, txt("NINGUÉM SEGUROU", "anton", 130, WHITE), W / 2, 980, 1, fade(t, wt("ninguém", t0)))
    put(L, txt("O URUBU", "anton", 170, RED), W / 2, 1150, pop(t, wt("urubu", t0)))


def sc_virou(L, d, t, t0, t1):
    rows = [("XINGAMENTO", "ORGULHO", wt("xingamento", t0 - 0.3), wt("orgulho", t0)),
            ("PROVOCAÇÃO", "IDENTIDADE", wt("provocação", t0), wt("identidade", t0))]
    for k, (a, b, ta, tb) in enumerate(rows):
        y = 640 + k * 380
        put(L, txt(a, "anton", 96, GREY), W / 2, y, 1, fade(t, ta))
        if t >= ta:
            d.line([W / 2 - 200, y + 4, W / 2 + 200, y + 4], fill=RED, width=10) if t >= tb else None
        put(L, txt("VIROU", "b", 36, WHITE), W / 2, y + 100, 1, fade(t, ta + 0.2))
        put(L, txt(b, "anton", 130, RED if k == 0 else GOLD), W / 2, y + 210, pop(t, tb))


def sc_hoje(L, d, t, t0, t1):
    put(L, txt("HOJE, O URUBU ESTÁ", "anton", 90, WHITE), W / 2, 420, 1, fade(t, t0))
    itens = [("NAS BANDEIRAS", "bandeiras"), ("NAS MÚSICAS", "músicas"), ("NAS TATUAGENS", "tatuagens"), ("NO CORAÇÃO", "coração")]
    for k, (lab, w) in enumerate(itens):
        tt = wt(w, t0)
        y = 600 + k * 150
        s = pop(t, tt)
        if s > 0:
            estrela(d, 230, y, 34 * s, GOLD)
        put(L, txt(lab, "anton", 96, RED if k == 3 else WHITE, 0, 640), 560, y, 1, fade(t, tt))
    put(L, txt("DE MILHÕES DE TORCEDORES", "b", 46, GOLD), W / 2, 1260, 1, fade(t, wt("milhões", t0)))


def sc_simbolo(L, d, t, t0, t1):
    cx, cy = W / 2, 640
    rot = (t - t0) * 12
    for k in range(16):
        a = math.radians(rot + k * 22.5); a2 = a + math.radians(7)
        L2 = 650 * fade(t, t0, 0.6)
        d.polygon([(cx, cy), (cx + math.cos(a) * L2, cy + math.sin(a) * L2), (cx + math.cos(a2) * L2, cy + math.sin(a2) * L2)], fill=(42, 34, 20))
    put(L, icon("urubu_silhueta"), cx, cy, 1.25 * pop(t, t0))
    put(L, txt("QUEM TENTOU OFENDER", "anton", 90, WHITE), W / 2, 960, 1, fade(t, t0 + 0.1))
    tm = wt("maior", t0)
    put(L, txt("CRIOU O MAIOR", "anton", 110, WHITE), W / 2, 1090, pop(t, wt("criando", t0)))
    put(L, txt("SÍMBOLO DA NAÇÃO", "anton", 120, RED), W / 2, 1230, pop(t, tm + 0.2))


SCENES = [(0, S[1], sc_ofensa), (S[1], S[3], sc_provoca), (S[3], S[4], sc_1969), (S[4], S[6], sc_classico),
          (S[6], S[9], sc_solta), (S[9], S[11], sc_grito), (S[11], S[12], sc_placar), (S[12], S[13], sc_popeye),
          (S[13], S[14], sc_ninguem), (S[14], S[16], sc_virou), (S[16], S[17], sc_hoje), (S[17], S[18], sc_simbolo),
          (S[18], 0, sc_fim)]
base.MASCOTE[:] = [(S[1], S[3] - 0.3, 7, "d"), (S[3], S[4] - 0.2, 4, "e"), (wt("explodiu", S[6]), S[11] - 0.2, 2, "d"),
                  (S[12], S[13] - 0.2, 6, "e"), (S[14], S[16] - 0.2, 3, "d"), (S[17], S[18] - 0.3, 5, "e")]
base.run(SCENES, sys.argv)
