"""Reel 07 — O maior público da história (Arquivo Rubro-Negro)."""
import sys, math
import base; base.setup("align07.json")
from base import *


def sc_data(L, d, t, t0, t1):
    calendario(L, d, W / 2, 540, 0.95 * pop(t, t0 + 0.05), "DEZ", 15)
    put(L, stamp("15 . 12 . 1963", 74, RED), W / 2, 810, pop(t, wt("1963")))
    put(L, txt("FINAL DO CAMPEONATO CARIOCA", "anton", 78, WHITE), W / 2, 960, 1, fade(t, wt("Final")))
    tf = wt("Flamengo")
    put(L, txt("FLAMENGO", "anton", 120, RED), W / 2, 1100, pop(t, tf))
    put(L, txt("× FLUMINENSE", "anton", 90, WHITE), W / 2, 1220, 1, fade(t, wt("Fluminense")))
    put(L, txt("NO MARACANÃ", "b", 46, GOLD), W / 2, 1330, 1, fade(t, wt("Maracanã")))


def sc_publico(L, d, t, t0, t1):
    sh = math.sin(t * 30) * 6 * clamp(1 - (t - wt("pessoas", t0)) / 0.6) if t >= wt("pessoas", t0) else 0
    put(L, icon("estadio"), W / 2 + sh, 600, 1.2 * pop(t, t0))
    tc = wt("cento", t0)
    n = counter(t, tc, 194603, 3.2)
    put(L, txt(num(n), "anton", 220, GOLD), W / 2, 1000, 1, fade(t, tc - 0.15))
    put(L, txt("PESSOAS", "anton", 100, WHITE), W / 2, 1180, pop(t, wt("pessoas", t0)))


def sc_recorde(L, d, t, t0, t1):
    put(L, icon("medalha"), W / 2, 560, 0.75 * pop(t, t0))
    put(L, txt("O MAIOR PÚBLICO", "anton", 140, WHITE), W / 2, 850, pop(t, wt("maior", t0)))
    put(L, txt("DA HISTÓRIA DO FUTEBOL", "anton", 90, RED), W / 2, 990, 1, fade(t, wt("história", t0)))
    put(L, txt("EM UM JOGO ENTRE CLUBES", "b", 44, GOLD), W / 2, 1090, 1, fade(t, wt("clubes", t0)))
    tr = S[5]
    put(L, stamp("RECORDE HÁ MAIS DE 60 ANOS", 62, GOLD), W / 2, 1240, pop(t, wt("sessenta", tr)))


def sc_dobro(L, d, t, t0, t1):
    put(L, txt("PRA TER UMA IDEIA", "b", 46, GREY), W / 2, 400, 1, fade(t, t0))
    td = wt("dobro", t0)
    # barras: 1963 x Maracanã de hoje (só a proporção "mais que o dobro")
    y0 = 1040
    h1 = 520 * eo(clamp((t - t0) / 0.8))
    h2 = 520 * 0.41 * eo(clamp((t - td) / 0.6)) if t >= td else 0
    d.rectangle([250, y0 - h1, 470, y0], fill=RED)
    d.rectangle([610, y0 - h2, 830, y0], fill=(90, 90, 90))
    put(L, txt("1963", "anton", 70, WHITE), 360, y0 + 60, 1, fade(t, t0))
    put(L, txt("MARACANÃ HOJE", "anton", 56, WHITE), 720, y0 + 60, 1, fade(t, td))
    put(L, txt("MAIS QUE O DOBRO", "anton", 110, GOLD), W / 2, 1240, pop(t, td))
    ts = S[8]
    if t >= ts - 0.1:
        a = fade(t, ts - 0.1)
        d.rectangle([0, 300, W, 1400], fill=(14, 14, 14, int(240 * a)))
        put(L, txt("SÓ 2 JOGOS", "anton", 170, RED), W / 2, 740, pop(t, ts))
        put(L, txt("DA SELEÇÃO BRASILEIRA", "anton", 90, WHITE), W / 2, 900, 1, fade(t, wt("Seleção", ts)))
        put(L, txt("LEVARAM MAIS GENTE", "anton", 90, GOLD), W / 2, 1020, 1, fade(t, wt("levaram", ts)))


def sc_jogo(L, d, t, t0, t1):
    placar(L, d, t, "FLAMENGO", "FLUMINENSE", 0, 0, y=320)
    put(L, txt("MUITA TENSÃO", "anton", 100, WHITE), W / 2, 800, 1, fade(t, wt("tensão", t0)))
    tm = wt("Marcial", t0)
    put(L, icon("goleiro"), W / 2 - 230, 1140, 0.42 * pop(t, wt("goleiro", t0)))
    put(L, txt("MARCIAL", "anton", 120, GOLD), W / 2 + 120, 1110, pop(t, tm))
    put(L, txt("SEGUROU TUDO", "b", 42, WHITE), W / 2 + 120, 1220, 1, fade(t, wt("segurou", t0)))


def sc_titulo(L, d, t, t0, t1):
    put(L, icon("taca_estadual"), W / 2, 620 + rise(t, t0, 100, 0.6), 0.95, fade(t, t0))
    put(L, txt("O EMPATE DEU O TÍTULO", "anton", 100, WHITE), W / 2, 930, pop(t, wt("título", t0)))
    put(L, txt("CAMPEÃO CARIOCA", "anton", 120, RED), W / 2, 1070, 1, fade(t, wt("título", t0) + 0.2))
    put(L, stamp("FIM DE 7 ANOS DE JEJUM", 62, GOLD), W / 2, 1230, pop(t, wt("jejum", t0)))


def sc_menino(L, d, t, t0, t1):
    tz = S[16]
    a1 = 1 - fade(t, tz - 0.12, 0.2)
    put(L, txt("UM DETALHE QUE POUCA GENTE CONHECE", "b", 42, GOLD), W / 2, 420, 1, fade(t, t0) * a1)
    tm = wt("meio", t0)
    put(L, icon("torcida"), W / 2, 680, 1.0 * pop(t, tm), a1)
    put(L, txt("UM MENINO DE", "anton", 100, WHITE), W / 2, 940, 1, fade(t, wt("menino", t0)) * a1)
    put(L, txt(str(counter(t, wt("dez", t0) - 0.1, 10, 0.5)) + " ANOS", "anton", 160, RED), W / 2, 1090, 1, fade(t, wt("dez", t0) - 0.1) * a1)
    put(L, txt("NA ARQUIBANCADA", "b", 44, WHITE), W / 2, 1220, 1, fade(t, wt("arquibancada", t0)) * a1)
    tn = S[15]
    if tn - 0.1 <= t < tz:
        d.rectangle([0, 300, W, 1400], fill=(14, 14, 14, int(245 * fade(t, tn - 0.1))))
        put(L, txt("O NOME DELE?", "anton", 150, WHITE), W / 2, 820, pop(t, tn))
    if t >= tz - 0.12:
        put(L, icon("camisa_10"), W / 2, 640, 1.1 * pop(t, tz - 0.12))
        sh = math.sin(t * 40) * 8 * clamp(1 - (t - tz) / 0.5)
        put(L, txt("ZICO", "anton", 300, RED), W / 2 + sh, 1050, pop(t, tz - 0.05))


def sc_artilheiro(L, d, t, t0, t1):
    put(L, txt("ANOS DEPOIS, AQUELE MENINO", "b", 44, GREY), W / 2, 440, 1, fade(t, t0))
    put(L, icon("estadio"), W / 2, 700, 1.0 * pop(t, t0 + 0.2))
    put(L, txt("VIROU O MAIOR ARTILHEIRO", "anton", 96, WHITE), W / 2, 990, pop(t, wt("maior", t0)))
    put(L, txt("DA HISTÓRIA DO MARACANÃ", "anton", 96, RED), W / 2, 1110, 1, fade(t, wt("estádio", t0) - 0.4))
    put(L, stamp("333 GOLS", 70, GOLD), W / 2, 1260, pop(t, wt("estádio", t0)))


SCENES = [(0, S[3], sc_data), (S[3], S[4], sc_publico), (S[4], S[6], sc_recorde), (S[6], S[9], sc_dobro),
          (S[9], S[12], sc_jogo), (S[12], S[13], sc_titulo), (S[13], wt("aquele", S[17]), sc_menino), (wt("aquele", S[17]), S[18], sc_artilheiro),
          (S[18], 0, sc_fim)]
base.MASCOTE[:] = [(S[3], S[4] - 0.2, 5, "d"), (S[9], S[12] - 0.2, 6, "e"), (S[12], S[13] - 0.2, 2, "d"),
                  (S[15], S[16] - 0.1, 8, "e"), (wt("aquele", S[17]), S[18] - 0.3, 5, "d")]
base.run(SCENES, sys.argv)
