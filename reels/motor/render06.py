"""Reel 06 — O tetra da Libertadores (Arquivo Rubro-Negro)."""
import sys, math
import base; base.setup("align06.json")
from base import *


def estrelas(d, t, tts, y=560, r=80, gap=220, n=4, quinta=None):
    tot = n + (1 if quinta is not None else 0)
    x0 = W / 2 - gap * (tot - 1) / 2
    for k in range(n):
        s = pop(t, tts[k]) if k < len(tts) else 0
        if s > 0: estrela(d, x0 + k * gap, y, r * s, GOLD)
    if quinta is not None and t >= quinta:
        pul = 1 + 0.08 * math.sin((t - quinta) * 6)
        estrela(d, x0 + n * gap, y, r * pul * pop(t, quinta), None, outline=WHITE, width=6)


def sc_abertura(L, d, t, t0, t1):
    estrelas(d, t, [t0 + k * 0.18 for k in range(4)], y=560, r=90, gap=230)
    put(L, txt("ÚNICO CLUBE BRASILEIRO", "b", 46, GREY), W / 2, 790, 1, fade(t, wt("único", t0)))
    put(L, txt("TETRACAMPEÃO", "anton", 170, WHITE), W / 2, 940, pop(t, wt("tetracampeão", t0)))
    put(L, txt("DA LIBERTADORES", "anton", 110, RED), W / 2, 1100, 1, fade(t, wt("Libertadores", t0)))
    put(L, stamp("4 CAPÍTULOS", 64, GOLD), W / 2, 1260, pop(t, wt("capítulos", t0)))


def capitulo(L, d, t, t0, ano, n):
    put(L, txt(f"CAPÍTULO {n}", "b", 40, GOLD), W / 2, 330, 1, fade(t, t0))
    put(L, txt(ano, "anton", 230, RED), W / 2, 500 + rise(t, t0, 50), 1, fade(t, t0))
    for k in range(4):
        estrela(d, W / 2 - 120 + k * 80, 680, 26, GOLD if k < n else (50, 50, 50))


def sc_1981(L, d, t, t0, t1):
    capitulo(L, d, t, t0, "1981", 1)
    tm = wt("Montevidéu", t0)
    put(L, txt("× COBRELOA", "anton", 110, WHITE), W / 2, 830, pop(t, wt("Cobreloa", t0)))
    put(L, txt("DESEMPATE EM MONTEVIDÉU", "b", 42, GREY), W / 2, 930, 1, fade(t, tm))
    tz = wt("Zico", t0)
    for k in range(2):
        put(L, icon("bola"), W / 2 - 90 + k * 180, 1060, 0.22 * pop(t, wt("dois", t0) + k * 0.15))
    put(L, txt("2 GOLS DE ZICO", "anton", 90, GOLD), W / 2, 1170, pop(t, tz))
    ts = S[6]
    put(L, icon("taca_mundial"), W / 2 - 330, 1310, 0.22 * pop(t, ts))
    put(L, txt("3 SEMANAS DEPOIS: O MUNDIAL", "anton", 64, WHITE), W / 2 + 70, 1310, 1, fade(t, wt("mundial", ts)))


def sc_2019(L, d, t, t0, t1):
    capitulo(L, d, t, t0, "2019", 2)
    put(L, txt("A VIRADA EM LIMA", "anton", 110, WHITE), W / 2, 840, pop(t, wt("virada", t0)))
    put(L, txt("GABIGOL", "anton", 150, RED), W / 2, 1010, pop(t, wt("Gabigol", t0)))
    put(L, txt("2 GOLS EM 3 MINUTOS", "anton", 84, GOLD), W / 2, 1150, 1, fade(t, wt("duas", t0)))
    put(L, txt("× RIVER PLATE", "b", 44, WHITE), W / 2, 1260, 1, fade(t, wt("River", t0)))


def sc_2022(L, d, t, t0, t1):
    capitulo(L, d, t, t0, "2022", 3)
    put(L, txt("GUAYAQUIL • EQUADOR", "anton", 90, WHITE), W / 2, 830, 1, fade(t, wt("Guayaquil", t0)))
    put(L, txt("× ATHLETICO PARANAENSE", "b", 42, GREY), W / 2, 930, 1, fade(t, wt("Athletico", t0)))
    tg = wt("Gabigol", t0)
    put(L, txt("GABIGOL DE NOVO", "anton", 110, RED), W / 2, 1060, pop(t, tg))
    put(L, txt("NOS ACRÉSCIMOS DO 1º TEMPO", "b", 40, WHITE), W / 2, 1160, 1, fade(t, wt("acréscimos", t0)))
    tu = S[13]
    put(L, txt("1 × 0", "anton", 110, WHITE), W / 2 - 220, 1290, pop(t, tu))
    put(L, stamp("CAMPANHA INVICTA", 52, GOLD), W / 2 + 170, 1290, pop(t, wt("campanha", tu)))


def sc_2025(L, d, t, t0, t1):
    capitulo(L, d, t, t0, "2025", 4)
    tl = wt("volta", t0)
    tp = wt("Palmeiras", t0)
    tesc = S[17]
    a1 = 1 - fade(t, tesc - 0.15, 0.25)
    put(L, txt("DE VOLTA A LIMA", "anton", 110, WHITE), W / 2, 840, pop(t, tl), a1)
    put(L, txt("× PALMEIRAS", "anton", 120, RED), W / 2, 1000, pop(t, tp), a1)
    put(L, txt("O RIVAL QUE VENCEU O FLA NA FINAL DE 2021", "b", 36, GOLD), W / 2, 1110, 1, fade(t, wt("mesmo", tp)) * a1)
    if t >= tesc - 0.15:
        ta = wt("Arrascaeta", tesc)
        tdn = wt("Danilo", tesc)
        tz = wt("Um", S[19])
        put(L, icon("bandeira_escanteio"), 200, 880, 0.4 * pop(t, tesc))
        put(L, txt("ESCANTEIO DE ARRASCAETA", "anton", 64, WHITE), W / 2 + 90, 880, 1, fade(t, ta))
        # bola em arco do escanteio até a cabeça
        p = eo(clamp((t - ta) / max(0.6, tdn - ta + 0.6)))
        if t >= ta:
            bx = lerp(260, W / 2 + 40, p); by = lerp(820, 1000, p) - math.sin(math.pi * p) * 180
            put(L, icon("bola"), bx, by, 0.12)
        put(L, icon("artilheiro_comemorando"), W / 2, 1110, 0.42 * pop(t, tdn))
        put(L, txt("DANILO", "anton", 130, RED), W / 2, 1290, pop(t, tdn))
        if t >= tz:
            put(L, txt("1 × 0", "anton", 110, GOLD), W / 2 + 310, 1110, pop(t, tz))


def sc_tetra(L, d, t, t0, t1):
    estrelas(d, t, [t0 + k * 0.15 for k in range(4)], y=560, r=90, gap=230)
    put(L, txt("ERA O TETRA", "anton", 190, WHITE), W / 2, 860, pop(t, wt("tetra", t0)))
    tp = wt("primeira", t0)
    put(L, txt("PELA 1ª VEZ, UM CLUBE BRASILEIRO", "anton", 72, GOLD), W / 2, 1040, 1, fade(t, tp))
    put(L, txt("COM 4 LIBERTADORES", "anton", 100, RED), W / 2, 1150, pop(t, wt("quatro", tp)))


def sc_finais(L, d, t, t0, t1):
    put(L, txt("4 FINAIS VENCIDAS", "anton", 110, WHITE), W / 2, 400, 1, fade(t, t0))
    t81 = wt("1981", t0)
    anos = [("1981", t81), ("2019", wt("2019", t81)), ("2022", wt("2022", t81)), ("2025", wt("2025", t81))]
    tl = wt("Lima", t0)
    for k, (a, tt) in enumerate(anos):
        y = 560 + k * 170
        s = pop(t, tt)
        if s > 0: estrela(d, 300, y, 44 * s, GOLD)
        lima = a in ("2019", "2025")
        put(L, txt(a, "anton", 130, RED if (lima and t >= tl) else WHITE), 520, y, 1, fade(t, tt))
        if lima:
            put(L, stamp("LIMA", 44, GOLD), 800, y, pop(t, tl + (0.2 if a == "2025" else 0)))
    put(L, txt("QUASE UMA SEGUNDA CASA RUBRO-NEGRA", "b", 40, WHITE), W / 2, 1290, 1, fade(t, wt("segunda", tl)))


def sc_quinta(L, d, t, t0, t1):
    estrelas(d, t, [t0 + k * 0.12 for k in range(4)], y=620, r=80, gap=190, quinta=wt("quinta", t0))
    put(L, txt("E A PERGUNTA QUE FICA", "b", 46, GREY), W / 2, 860, 1, fade(t, t0))
    tq = wt("quando", t0)
    put(L, txt("QUANDO VEM", "anton", 150, WHITE), W / 2, 1020, pop(t, tq))
    put(L, txt("A QUINTA?", "anton", 170, RED), W / 2, 1190, pop(t, wt("quinta", t0)))


SCENES = [(0, S[3], sc_abertura), (S[3], S[7], sc_1981), (S[7], S[10], sc_2019), (S[10], S[14], sc_2022),
          (S[14], S[20], sc_2025), (S[20], S[22], sc_tetra), (S[22], S[25], sc_finais), (S[25], S[27], sc_quinta),
          (S[27], 0, sc_fim)]
base.MASCOTE[:] = [(0.4, S[3] - 0.3, 5, "d"), (S[7], S[10] - 0.2, 2, "e"), (wt("Um", S[19]), S[22] - 0.2, 2, "d"),
                  (S[25], S[27] - 0.2, 8, "e")]
base.run(SCENES, sys.argv)
