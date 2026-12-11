"""Reel 05 — Zico em números (Arquivo Rubro-Negro)."""
import sys, math
import base; base.setup("align05.json")
from base import *


def sc_magrinho(L, d, t, t0, t1):
    fig = icon("jogador_correndo")
    fino = fig.resize((int(fig.width * 0.55), fig.height))
    put(L, fino, W / 2, 620, 0.8 * pop(t, t0))
    put(L, txt("MAGRINHO.", "anton", 130, WHITE), W / 2, 920, 1, fade(t, wt("magrinho")))
    put(L, txt("QUASE FRÁGIL.", "anton", 110, GREY), W / 2, 1060, 1, fade(t, wt("quase")))
    put(L, stamp("MUITA GENTE DUVIDOU", 70, RED), W / 2, 1220, pop(t, wt("duvidou")))


def sc_maior(L, d, t, t0, t1):
    estrela(d, W / 2, 640, 230 * pop(t, t0), GOLD, rot=(t - t0) * 8)
    put(L, txt("VIROU O MAIOR JOGADOR", "anton", 96, WHITE), W / 2, 960, 1, fade(t, wt("maior", t0)))
    put(L, txt("DA HISTÓRIA DO FLAMENGO", "anton", 96, RED), W / 2, 1080, pop(t, wt("Flamengo", t0)))


def sc_titulo(L, d, t, t0, t1):
    put(L, icon("camisa_10"), W / 2, 640, 1.05 * pop(t, t0))
    put(L, txt("ZICO", "anton", 230, WHITE), W / 2, 1010, pop(t, t0 + 0.1))
    put(L, txt("EM NÚMEROS", "anton", 110, GOLD), W / 2, 1190, 1, fade(t, wt("números", t0)))


def sc_gols(L, d, t, t0, t1):
    t508 = wt("508", t0)
    n = 500 if t < t508 else 500 + counter(t, t508, 8, 0.6)
    n = counter(t, t0, 500, 1.2) if t < t508 else n
    put(L, txt(("+ DE " if t < t508 else "") + str(n), "anton", 300, RED), W / 2, 560, 1, fade(t, t0))
    put(L, txt("GOLS PELO FLAMENGO", "anton", 90, WHITE), W / 2, 800, pop(t, wt("gols", t0)))
    put(L, txt("NA CONTAGEM MAIS USADA", "b", 40, GREY), W / 2, 900, 1, fade(t, wt("contagem", t0)))
    tj = wt("setecentos", t0)
    put(L, txt(f"EM CERCA DE {counter(t, tj, 730, 1.0)} JOGOS", "anton", 80, GOLD), W / 2, 1020, 1, fade(t, tj))
    put(L, stamp("NINGUÉM FEZ MAIS", 80, RED), W / 2, 1200, pop(t, wt("Ninguém", t0)))


def sc_maraca(L, d, t, t0, t1):
    put(L, icon("estadio"), W / 2, 540, 1.0 * pop(t, t0))
    tn = wt("333", t0)
    put(L, txt(str(counter(t, tn - 0.3, 333, 1.0)), "anton", 260, GOLD), W / 2, 870, 1, fade(t, tn - 0.3))
    put(L, txt("GOLS NO MARACANÃ", "anton", 90, WHITE), W / 2, 1060, pop(t, wt("gols", tn)))
    put(L, stamp("MAIOR ARTILHEIRO DO ESTÁDIO", 58, RED), W / 2, 1220, pop(t, wt("artilheiro", t0)))


def sc_flaflu(L, d, t, t0, t1):
    put(L, txt("FLA-FLU", "anton", 170, WHITE), W / 2, 520 + rise(t, t0), 1, fade(t, t0))
    tn = wt("19", t0)
    put(L, txt(str(counter(t, tn - 0.2, 19, 0.6)), "anton", 320, RED), W / 2, 820, 1, fade(t, tn - 0.2))
    put(L, txt("GOLS", "anton", 90, WHITE), W / 2, 1010, pop(t, tn + 0.2))
    put(L, stamp("MAIOR ARTILHEIRO DO CLÁSSICO", 58, GOLD), W / 2, 1180, pop(t, wt("artilheiro", t0)))


def sc_1979(L, d, t, t0, t1):
    put(L, txt("1979", "anton", 240, GOLD), W / 2, 560, pop(t, t0))
    to = wt("oitenta", t0)
    put(L, txt("+ DE " + str(counter(t, to - 0.2, 80, 0.8)) + " GOLS", "anton", 150, RED), W / 2, 860, 1, fade(t, to - 0.2))
    put(L, txt("NUMA ÚNICA TEMPORADA", "anton", 80, WHITE), W / 2, 1030, 1, fade(t, wt("única", t0)))
    for k in range(5):
        put(L, icon("bola"), W / 2 - 300 + k * 150, 1200, 0.2 * pop(t, to + k * 0.12))


def sc_titulos(L, d, t, t0, t1):
    put(L, txt("OS TÍTULOS QUE MUDARAM A HISTÓRIA", "anton", 74, WHITE), W / 2, 420, 1, fade(t, t0))
    tb = wt("Brasileiro", t0)
    itens = [("taca_estadual", "BRASILEIRO", "1980", tb), ("taca_libertadores", "LIBERTADORES", "1981", wt("Libertadores", tb)),
             ("taca_mundial", "MUNDIAL", "1981", wt("Mundial", tb))]
    for k, (ic, nome, ano, tt) in enumerate(itens):
        x = 200 + k * 340
        put(L, icon(ic), x, 760 + rise(t, tt, 60), 0.55, fade(t, tt))
        put(L, txt(nome, "anton", 56, WHITE, 0, 320), x, 1000, pop(t, tt + 0.1))
        put(L, txt(ano, "anton", 80, GOLD), x, 1090, pop(t, tt + 0.2))


def sc_liverpool(L, d, t, t0, t1):
    put(L, icon("taca_mundial"), W / 2, 540, 0.75 * pop(t, t0))
    put(L, txt("MUNDIAL × LIVERPOOL", "anton", 90, WHITE), W / 2, 790, 1, fade(t, wt("Liverpool", t0)))
    tm = wt("marcou", t0)
    tp = wt("participou", t0)
    put(L, txt("0 GOLS", "anton", 90, GREY), W / 2, 920, 1, fade(t, tm) * (1 - fade(t, tp)))
    for k in range(3):
        put(L, icon("bola"), W / 2 - 170 + k * 170, 920, 0.22 * pop(t, wt("três", tp) + k * 0.15))
    put(L, txt("PARTICIPOU DOS 3 GOLS", "anton", 76, WHITE), W / 2, 1050, 1, fade(t, wt("gols", tp)))
    te = wt("melhor", tp)
    put(L, icon("medalha"), W / 2 - 330, 1200, 0.28 * pop(t, te))
    put(L, txt("MELHOR EM CAMPO", "anton", 80, GOLD), W / 2 + 80, 1200, pop(t, te + 0.1))


def sc_galinho(L, d, t, t0, t1):
    put(L, txt("O GALINHO DE QUINTINO", "anton", 100, GOLD), W / 2, 440, 1, fade(t, t0))
    put(L, icon("camisa_10"), W / 2, 760, 1.0 * pop(t, t0 + 0.1))
    tc = wt("craque", t0)
    put(L, txt("NÃO FOI SÓ UM CRAQUE", "anton", 86, GREY), W / 2, 1070, 1, fade(t, wt("não", t0)) * (1 - fade(t, S[17] - 0.2)))
    tf = S[17]
    put(L, txt("FOI O FLAMENGO", "anton", 120, WHITE), W / 2, 1070, pop(t, tf))
    put(L, txt("EM FORMA DE JOGADOR", "anton", 100, RED), W / 2, 1200, pop(t, wt("forma", tf)))


def sc_voce(L, d, t, t0, t1):
    sh = math.sin(t * 30) * 8 * clamp(1 - (t - t0) / 0.6)
    put(L, icon("megafone"), W / 2 + sh, 560, 0.7 * pop(t, t0))
    put(L, txt("E VOCÊ?", "anton", 200, WHITE), W / 2, 870, pop(t, t0 + 0.1))
    tq = wt("Qual", t0)
    put(L, txt("QUAL GOL DO ZICO", "anton", 100, GOLD), W / 2, 1060, 1, fade(t, tq))
    put(L, txt("FICOU NA SUA MEMÓRIA?", "anton", 100, RED), W / 2, 1180, 1, fade(t, wt("ficou", tq)))
    put(L, stamp("COMENTA AÍ", 54, WHITE), W / 2, 1320, pop(t, wt("memória", tq, end=True)))


SCENES = [(0, S[2], sc_magrinho), (S[2], S[3], sc_maior), (S[3], S[4], sc_titulo), (S[4], S[7], sc_gols),
          (S[7], S[9], sc_maraca), (S[9], S[11], sc_flaflu), (S[11], S[12], sc_1979), (S[12], S[14], sc_titulos),
          (S[14], S[16], sc_liverpool), (S[16], S[18], sc_galinho), (S[18], S[20], sc_voce), (S[20], 0, sc_fim)]
base.MASCOTE[:] = [(wt("duvidou"), S[2] - 0.2, 6, "d"), (S[4], S[7] - 0.2, 5, "e"), (S[9], S[11] - 0.2, 8, "d"),
                  (S[12], S[14] - 0.2, 2, "e"), (S[18], S[20] - 0.2, 8, "d")]
base.run(SCENES, sys.argv)
