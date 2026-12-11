"""Reel 04 — Os 3 minutos de Lima (Arquivo Rubro-Negro)."""
import sys, math
import base; base.setup("align04.json")
from base import *

G1 = wt("um", wt("Borré"))                 # River 1 x 0 ("Um a zero")
G2 = wt("Um", S[14])                       # 1 x 1
G3 = wt("Dois", S[17])                     # 2 x 1


def sc_data(L, d, t, t0, t1):
    calendario(L, d, W / 2, 560, 0.95 * pop(t, t0 + 0.05), "NOV", 23)
    put(L, stamp("23 . 11 . 2019", 74, RED), W / 2, 830, pop(t, wt("2019")))
    tl = wt("Lima")
    put(L, icon("globo_pin"), W / 2 - 250, 1010, 0.3 * pop(t, tl))
    put(L, txt("LIMA • PERU", "anton", 104, GOLD), W / 2 + 70, 1010 + rise(t, tl), 1, fade(t, tl))
    put(L, txt("FINAL DA LIBERTADORES", "anton", 84, WHITE), W / 2, 1180, pop(t, wt("Final")))


def sc_unico(L, d, t, t0, t1):
    put(L, icon("taca_libertadores"), W / 2, 640 + rise(t, t0, 120, 0.6), 0.95, fade(t, t0))
    put(L, txt("PELA 1ª VEZ", "anton", 110, WHITE), W / 2, 1010, 1, fade(t, wt("primeira", t0)))
    put(L, stamp("FINAL EM JOGO ÚNICO", 76, RED), W / 2, 1170, pop(t, wt("jogo", t0)))


def sc_38(L, d, t, t0, t1):
    tn = wt("trinta", t0)
    put(L, txt(str(counter(t, tn - 0.2, 38, 0.9)), "anton", 380, RED), W / 2, 640, 1, fade(t, t0))
    put(L, txt("ANOS SEM A TAÇA", "anton", 110, WHITE), W / 2, 920, pop(t, wt("anos", t0)))
    put(L, txt("A ÚLTIMA FOI EM 1981", "b", 44, GOLD), W / 2, 1040, 1, fade(t, wt("anos", t0) + 0.3))


def sc_river(L, d, t, t0, t1):
    put(L, txt("DO OUTRO LADO", "b", 46, GREY), W / 2, 620, 1, fade(t, t0))
    put(L, txt("RIVER PLATE", "anton", 190, WHITE), W / 2, 800 + rise(t, wt("River", t0)), 1, fade(t, wt("River", t0)))
    put(L, stamp("ATUAL CAMPEÃO", 80, GOLD), W / 2, 1020, pop(t, wt("atual", t0)))


def linha_tempo(L, d, t, marcos, y=1250, fim=93):
    put(L, txt("0'", "b", 28, GREY), 90, y - 60)
    put(L, txt("90'", "b", 28, GREY), 90 + 900 * 90 / fim, y + 140)
    d.line([90, y, 990, y], fill=(70, 70, 70), width=7)
    for tt, m, nome, cor in marcos:
        if t >= tt:
            x = 90 + 900 * m / fim; s = pop(t, tt, 0.4)
            d.ellipse([x - 22 * s, y - 22 * s, x + 22 * s, y + 22 * s], fill=cor, outline=WHITE, width=4)
            lab = nome.split("|")
            up = m > 90  # rótulo do acréscimo vai acima da linha
            put(L, txt(lab[0], "b", 28, WHITE), min(x, 960), y + (-100 if up else 56), 1, clamp(s))
            put(L, txt(lab[1], "b", 26, GOLD), min(x, 960), y + (-64 if up else 92), 1, clamp(s))


def sc_borre(L, d, t, t0, t1):
    placar(L, d, t, "FLAMENGO", "RIVER", 0, 1 if t >= G1 else 0, y=300, bump=G1)
    tb = wt("Borré", t0)
    put(L, icon("jogador_chutando"), W / 2, 870, 0.62 * back((t - t0) / 0.35))
    put(L, txt("BORRÉ 14'", "anton", 110, WHITE), W / 2, 1110, pop(t, tb))
    linha_tempo(L, d, t, [(wt("catorze", t0), 14, "BORRÉ|14'", GREY)])


def sc_relogio(L, d, t, t0, t1):
    cx, cy, R = W / 2, 640, 230
    t88 = wt("oitenta", t0)
    m = 14 + (88 - 14) * eo(clamp((t - t0) / (t88 - t0 + 0.3)))
    p = m / 90
    d.ellipse([cx - R - 22, cy - R - 22, cx + R + 22, cy + R + 22], fill=WHITE)
    d.ellipse([cx - R, cy - R, cx + R, cy + R], fill=(20, 20, 20))
    d.rectangle([cx - 40, cy - R - 80, cx + 40, cy - R - 30], fill=WHITE)
    d.pieslice([cx - R, cy - R, cx + R, cy + R], -90, -90 + 360 * p, fill=RED)
    for k in range(12):
        a = math.radians(k * 30)
        d.line([cx + math.sin(a) * (R - 10), cy - math.cos(a) * (R - 10), cx + math.sin(a) * (R - 40), cy - math.cos(a) * (R - 40)], fill=WHITE, width=8)
    a = math.radians(360 * p)
    d.line([cx, cy, cx + math.sin(a) * (R - 55), cy - math.cos(a) * (R - 55)], fill=WHITE, width=14)
    d.ellipse([cx - 18, cy - 18, cx + 18, cy + 18], fill=WHITE)
    put(L, txt(f"{int(m)}'", "anton", 170, GOLD), W / 2, 1000)
    tr = wt("relógio", t0)
    put(L, txt("O RELÓGIO VIROU O ADVERSÁRIO", "anton", 72, WHITE), W / 2, 1160, 1, fade(t, tr) * (1 - fade(t, t88 - 0.2)))
    put(L, txt("A TAÇA PARECIA ARGENTINA", "anton", 80, RED), W / 2, 1160, pop(t, wt("taça", t88)))


def sc_virada(L, d, t, t0, t1):
    gf = (1 if t >= G2 else 0) + (1 if t >= G3 else 0)
    placar(L, d, t, "FLAMENGO", "RIVER", gf, 1, y=300, bump=G3 if t >= G3 else G2)
    acts = [(t0, "cronometro"), (wt("cruzamento", t0), "jogador_correndo"), (wt("Gabigol", t0), "jogador_chutando"),
            (G2 - 0.05, "bola_rede"), (S[15], "cronometro"), (wt("bola", S[15]), "jogador_correndo"),
            (wt("Gabigol", S[15]), "jogador_chutando"), (G3 - 0.05, "artilheiro_comemorando")]
    cur = max([a for a in acts if t >= a[0]], key=lambda a: a[0], default=acts[0])
    put(L, icon(cur[1]), W / 2, 860, 0.6 * back((t - cur[0]) / 0.35))
    if t >= G2:
        nome, tt = ("GABIGOL 90+2'", G3) if t >= G3 else ("GABIGOL 89'", G2)
        put(L, txt(nome, "anton", 100, RED), W / 2, 1100, pop(t, tt))
    else:
        put(L, txt("89'", "anton", 110, GOLD), W / 2, 1100, pop(t, wt("oitenta", t0)))
    linha_tempo(L, d, t, [(t0 - 1, 14, "BORRÉ|14'", GREY), (G2, 89, "GABIGOL|89'", RED), (G3, 92, "GABIGOL|90+2'", RED)])


def sc_gloria(L, d, t, t0, t1):
    put(L, txt("EM 3 MINUTOS", "anton", 140, GOLD), W / 2, 460, pop(t, t0))
    put(L, txt("DO DESESPERO", "anton", 100, GREY), W / 2, 640, 1, fade(t, wt("desespero", t0)))
    put(L, txt("À GLÓRIA", "anton", 150, RED), W / 2, 790, pop(t, wt("glória", t0)))
    tc = wt("campeão", t0)
    put(L, icon("taca_libertadores"), W / 2, 1060 + rise(t, tc, 80), 0.6, fade(t, wt("voltou", t0)))
    put(L, txt("CAMPEÃO DA AMÉRICA", "anton", 80, WHITE), W / 2, 1300, pop(t, tc))


def sc_brasileiro(L, d, t, t0, t1):
    put(L, txt("E NÃO PAROU AÍ", "anton", 110, WHITE), W / 2, 460, 1, fade(t, t0))
    calendario(L, d, W / 2, 740, 0.75 * pop(t, wt("dia", t0)), "NOV", 24)
    put(L, txt("NO DIA SEGUINTE", "b", 44, GOLD), W / 2, 920, 1, fade(t, wt("seguinte", t0)))
    put(L, txt("SEM ENTRAR EM CAMPO", "b", 40, GREY), W / 2, 990, 1, fade(t, wt("entrar", t0)))
    tc = wt("campeão", t0)
    put(L, icon("taca_estadual"), W / 2, 1150, 0.42 * pop(t, tc))
    put(L, txt("CAMPEÃO BRASILEIRO", "anton", 92, RED), W / 2, 1330, pop(t, wt("brasileiro", t0)))


def sc_duas(L, d, t, t0, t1):
    put(L, icon("taca_libertadores"), W / 2 - 220, 640, 0.75 * pop(t, t0))
    put(L, icon("taca_estadual"), W / 2 + 220, 660, 0.75 * pop(t, t0 + 0.2))
    put(L, txt("2 TAÇAS GIGANTES", "anton", 120, WHITE), W / 2, 1000, pop(t, wt("taças", t0)))
    th = wt("vinte", t0)
    put(L, txt(f"EM MENOS DE {counter(t, th, 24, 0.8)} HORAS", "anton", 90, GOLD), W / 2, 1150, 1, fade(t, wt("menos", t0)))


def sc_feliz(L, d, t, t0, t1):
    put(L, icon("torcida"), W / 2, 620, 1.1 * pop(t, t0))
    put(L, txt("O FIM DE SEMANA", "anton", 120, WHITE), W / 2, 950, 1, fade(t, wt("fim", t0)))
    put(L, txt("MAIS FELIZ DA VIDA", "anton", 130, RED), W / 2, 1100, pop(t, wt("feliz", t0)))


SCENES = [(0, S[3], sc_data), (S[3], S[4], sc_unico), (S[4], S[5], sc_38), (S[5], S[6], sc_river),
          (S[6], S[8], sc_borre), (S[8], S[12], sc_relogio), (S[12], S[18], sc_virada), (S[18], S[20], sc_gloria),
          (S[20], S[22], sc_brasileiro), (S[22], S[23], sc_duas), (S[23], S[24], sc_feliz), (S[24], 0, sc_fim)]
base.MASCOTE[:] = [(S[4], S[5] - 0.2, 6, "d"), (G1 - 0.1, S[8] - 0.2, 7, "e"), (wt("oitenta", S[8]), S[12] - 0.2, 6, "d"),
                  (G2 - 0.05, S[18] - 0.2, 2, "e"), (S[18], S[20] - 0.2, 3, "d"), (S[22], S[23] - 0.2, 5, "e")]
base.run(SCENES, sys.argv)
