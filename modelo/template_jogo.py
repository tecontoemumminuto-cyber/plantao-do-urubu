"""Modelos de JOGO do Plantão do Urubu (1080x1350), no mesmo visual do template.py.

Tipos:
    escalacao(d, saida)  -> "ESCALAÇÃO PROVÁVEL" (véspera) ou "ESCALAÇÃO CONFIRMADA" (d["confirmada"]=True)
    guerra(d, saida)     -> "PRONTO PRA GUERRA" (manhã do dia de jogo)
    apito(d, saida)      -> "APITO FINAL" (placar; mascote muda com o resultado)

Exemplos no fim do arquivo. Os mascotes vêm de ../mascotes (numerados como no LEIA-ME).
"""
import os
from PIL import Image, ImageDraw
from template import (W, H, RED, BLACK, WHITE, YELLOW, GRAY, ANTON, INTER, INTER_SB, INTER_B, INTER_BL,
                      MARGEM, F, emoji, fundo, cabecalho, rodape, texto_corrido, palavras_com_cor)

AQUI = os.path.dirname(os.path.abspath(__file__))
MASC = os.path.join(AQUI, "..", "mascotes")


def mascote(img, arquivo, alvo_h, x=None, centro=False):
    m = Image.open(os.path.join(MASC, arquivo)).convert("RGBA")
    m = m.resize((int(m.width * alvo_h / m.height), alvo_h), Image.LANCZOS)
    if centro:
        x = (W - m.width) // 2
    elif x is None:
        x = W - m.width + 6
    img.paste(m, (x, H - 16 - m.height), m)


def selo(img, texto, em="🚨", bg=YELLOW, fg=BLACK, x=66, y=196, centro=False, tam=40):
    d = ImageDraw.Draw(img)
    h = int(tam * 1.75)
    ft = F(INTER_BL, tam)
    e = emoji(em, int(tam * 1.15)) if em else None
    w = 30 + ((e.width + 16) if e else 0) + int(d.textlength(texto, font=ft)) + 34
    if centro:
        x = (W - w) // 2
    d.rectangle([x + 8, y + 8, x + w + 8, y + h + 8], fill=BLACK)
    d.rectangle([x, y, x + w, y + h], fill=bg)
    tx = x + 30
    if e:
        img.paste(e, (tx, y + (h - e.height) // 2), e)
        tx += e.width + 16
    d.text((tx, y + h // 2 + 2), texto, font=ft, fill=fg, anchor="lm")
    return x, w


def texto_ajustado(d, texto, cx, y, larg_max, tam, fonte=ANTON, cor=WHITE, anchor="mt"):
    while tam > 20 and d.textlength(texto, font=F(fonte, tam)) > larg_max:
        tam -= 2
    base = {"mt": "ms", "lt": "ls", "rt": "rs"}.get(anchor, anchor)
    d.text((cx, y + int(tam * 0.92)), texto, font=F(fonte, tam), fill=cor, anchor=base)
    return tam


# ---------------------------------------------------------------- ESCALAÇÃO
FORMACOES = {  # linhas de baixo (goleiro) para cima (ataque)
    "4-3-3": [1, 4, 3, 3],
    "4-2-3-1": [1, 4, 2, 3, 1],
    "4-4-2": [1, 4, 4, 2],
    "3-5-2": [1, 3, 5, 2],
    "4-1-4-1": [1, 4, 1, 4, 1],
}


def campo(img, x0, y0, x1, y1):
    d = ImageDraw.Draw(img, "RGBA")
    d.rounded_rectangle([x0, y0, x1, y1], radius=26, fill=(20, 60, 34, 235))
    faixa = (y1 - y0) / 8
    for i in range(8):
        if i % 2 == 0:
            d.rectangle([x0 + 2, y0 + i * faixa, x1 - 2, y0 + (i + 1) * faixa], fill=(24, 70, 40, 235))
    d.rounded_rectangle([x0, y0, x1, y1], radius=26, outline=(255, 255, 255, 90), width=4)
    lc = (255, 255, 255, 80)
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    d.line([x0, cy, x1, cy], fill=lc, width=3)
    d.ellipse([cx - 80, cy - 80, cx + 80, cy + 80], outline=lc, width=3)
    for (ya, yb) in ((y0, y0 + 110), (y1 - 110, y1)):
        d.rectangle([cx - 190, ya, cx + 190, yb], outline=lc, width=3)
    for (ya, yb) in ((y0, y0 + 45), (y1 - 45, y1)):
        d.rectangle([cx - 85, ya, cx + 85, yb], outline=lc, width=3)


def jogador(img, cx, cy, nome, numero=None):
    d = ImageDraw.Draw(img)
    r = 30
    d.ellipse([cx - r + 4, cy - r + 6, cx + r + 4, cy + r + 6], fill=(0, 0, 0))
    bola = Image.new("RGBA", (2 * r, 2 * r), (0, 0, 0, 0))
    listras = Image.new("RGB", (2 * r, 2 * r), BLACK)
    dl = ImageDraw.Draw(listras)
    for k in range(0, 2 * r, 12):
        dl.rectangle([0, k, 2 * r, k + 6], fill=RED)
    m = Image.new("L", (2 * r, 2 * r), 0)
    ImageDraw.Draw(m).ellipse([0, 0, 2 * r - 1, 2 * r - 1], fill=255)
    bola.paste(listras, (0, 0), m)
    img.paste(bola, (int(cx - r), int(cy - r)), bola)
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=WHITE, width=4)
    if numero:
        d.text((cx, cy + 1), str(numero), font=F(ANTON, 30), fill=WHITE, anchor="mm", stroke_width=3, stroke_fill=BLACK)
    nome = nome.upper()
    tam = 34
    while tam > 22 and d.textlength(nome, font=F(ANTON, tam)) > 200:
        tam -= 2
    fn = F(ANTON, tam)
    tw = d.textlength(nome, font=fn)
    d.rectangle([cx - tw / 2 - 10, cy + r + 8, cx + tw / 2 + 10, cy + r + 8 + tam + 10], fill=(0, 0, 0))
    d.text((cx, cy + r + 13 + int(tam * 0.92)), nome, font=fn, fill=WHITE, anchor="ms")


def escalacao(d, saida):
    img = fundo()
    dr = ImageDraw.Draw(img)
    cabecalho(dr)
    conf = d.get("confirmada")
    selo(img, "ESCALAÇÃO CONFIRMADA" if conf else "ESCALAÇÃO PROVÁVEL",
         em="✅" if conf else "📋", bg=RED if conf else YELLOW, fg=WHITE if conf else BLACK, tam=36)
    jogo = f'{d["mandante"]}  x  {d["visitante"]}'.upper()
    texto_ajustado(dr, jogo, MARGEM, 300, W - 2 * MARGEM, 56, anchor="lt")
    dr.text((MARGEM, 372), d.get("info", "").upper(), font=F(INTER_B, 26), fill=GRAY)

    x0, y0, x1, y1 = MARGEM, 424, W - MARGEM, 1000
    campo(img, x0, y0, x1, y1)
    linhas = FORMACOES[d.get("formacao", "4-3-3")]
    nomes = d["jogadores"]           # ordem: goleiro, defesa (dir->esq), meio, ataque
    nums = d.get("numeros") or [None] * len(nomes)
    assert len(nomes) == sum(linhas) == 11, "precisa de 11 jogadores"
    n = len(linhas)
    i = 0
    for k, qtd in enumerate(linhas):
        cy = y1 - 82 - k * ((y1 - y0 - 150) / (n - 1))
        for j in range(qtd):
            cx = x0 + (x1 - x0) * (j + 1) / (qtd + 1)
            jogador(img, cx, cy, nomes[i], nums[i])
            i += 1
    dr.text((x1 - 22, y0 + 20), d.get("formacao", "4-3-3"), font=F(ANTON, 34), fill=(255, 255, 255), anchor="rt")

    y = 1030
    dr.text((MARGEM, y), "TÉCNICO: ", font=F(INTER_BL, 28), fill=YELLOW)
    dr.text((MARGEM + dr.textlength("TÉCNICO: ", font=F(INTER_BL, 28)), y), d.get("tecnico", "").upper(),
            font=F(INTER_BL, 28), fill=WHITE)
    if d.get("obs"):
        texto_corrido(dr, d["obs"], MARGEM, y + 52, 560, F(INTER, 28), (230, 230, 230), entre=1.32)
    mascote(img, d.get("mascote", "04_determinado_pre_jogo.png"), 330)
    rodape(dr, d.get("fonte", ""))
    img.save(saida)
    return saida


# ---------------------------------------------------------------- PRONTO PRA GUERRA
def slogan(img, texto, x, y, ang, alinhar="l"):
    f = F(ANTON, 66)
    linhas = texto.split("\n")
    larg = max(int(ImageDraw.Draw(img).textlength(l, font=f)) for l in linhas) + 20
    alt = len(linhas) * 66 + 30
    camada = Image.new("RGBA", (larg + 20, alt + 20), (0, 0, 0, 0))
    dc = ImageDraw.Draw(camada)
    for k, l in enumerate(linhas):
        lx = 6 if alinhar == "l" else larg - 6 - dc.textlength(l, font=f)
        dc.text((lx + 6, 6 + k * 64 + 6), l, font=f, fill=BLACK)
        dc.text((lx, 6 + k * 64), l, font=f, fill=YELLOW)
    camada = camada.rotate(ang, expand=True, resample=Image.BICUBIC)
    if alinhar == "r":
        x = x - camada.width
    img.paste(camada, (int(x), int(y)), camada)


def guerra(d, saida):
    img = fundo()
    dr = ImageDraw.Draw(img)
    cabecalho(dr)
    selo(img, "PRONTO PRA GUERRA", em="⚔️", bg=RED, fg=WHITE, centro=True, tam=38)
    adv = d["adversario"].upper()
    dr.text((W / 2, 300), "FLAMENGO", font=F(ANTON, 132), fill=WHITE, anchor="mt")
    xc, yc, t = W / 2, 488, 26
    dr.line([xc - t, yc - t, xc + t, yc + t], fill=RED, width=12)
    dr.line([xc - t, yc + t, xc + t, yc - t], fill=RED, width=12)
    texto_ajustado(dr, adv, W / 2, 530, W - 2 * MARGEM, 132)
    q = d.get("quando", "").upper()
    fq = F(ANTON, 48)
    qw = dr.textlength(q, font=fq)
    dr.rectangle([W / 2 - qw / 2 - 30, 700, W / 2 + qw / 2 + 30, 784], fill=WHITE)
    dr.text((W / 2, 742), q, font=fq, fill=BLACK, anchor="mm")
    linha = f'{d.get("competicao", "")}  •  {d.get("local", "")}'.upper()
    texto_ajustado(dr, linha, W / 2, 812, W - 2 * MARGEM, 30, fonte=INTER_B, cor=(205, 205, 205))
    if d.get("tv"):
        texto_ajustado(dr, "📺 " + d["tv"].upper() if False else d["tv"].upper(), W / 2, 856, W - 2 * MARGEM, 26,
                       fonte=INTER_B, cor=YELLOW)
    mascote(img, d.get("mascote", "03_guerreiro_dia_de_jogo.png"), 440, centro=True)
    slogan(img, "É DIA\nDE JOGO", 30, H - 290, 6)
    slogan(img, "VAMOS,\nNAÇÃO!", W - 30, H - 290, -6, alinhar="r")
    d2 = ImageDraw.Draw(img)
    seg = 60
    for i in range(0, W, seg):
        d2.rectangle([i, H - 16, i + seg, H], fill=RED if (i // seg) % 2 == 0 else BLACK)
    img.save(saida)
    return saida


# ---------------------------------------------------------------- APITO FINAL
def apito(d, saida):
    img = fundo()
    dr = ImageDraw.Draw(img)
    cabecalho(dr)
    gf, ga = int(d["gols_fla"]), int(d["gols_adv"])
    res = "VITÓRIA" if gf > ga else ("EMPATE" if gf == ga else "DERROTA")
    selo(img, "APITO FINAL", em="🏁", bg=RED, fg=WHITE, tam=38)
    fr = F(INTER_BL, 38)
    rw = dr.textlength(res, font=fr) + 64
    bg = {"VITÓRIA": YELLOW, "EMPATE": WHITE, "DERROTA": WHITE}[res]
    x = W - MARGEM - rw
    dr.rectangle([x + 8, 204, x + rw + 8, 196 + 66 + 8], fill=BLACK)
    dr.rectangle([x, 196, x + rw, 196 + 66], fill=bg)
    dr.text((x + rw / 2, 196 + 35), res, font=fr, fill=BLACK, anchor="mm")

    times = [("FLAMENGO", gf), (d["adversario"].upper(), ga)]
    if d.get("fla_visitante"):
        times.reverse()
    y = 300
    for k, (t, g) in enumerate(times):
        venc = (t == "FLAMENGO" and gf > ga) or (t != "FLAMENGO" and ga > gf)
        texto_ajustado(dr, t, MARGEM, y + 20, 700, 84, anchor="lt")
        dr.text((W - MARGEM - 70, y + 4), str(g), font=F(ANTON, 140), fill=RED if venc else WHITE, anchor="mt")
        if k == 0:
            dr.rectangle([MARGEM, y + 160, W - MARGEM, y + 164], fill=(42, 42, 46))
        y += 170
    dr.text((MARGEM, 650), d.get("competicao", "").upper(), font=F(INTER_B, 28), fill=(170, 170, 170))
    yy = 712
    if d.get("gols"):
        texto_corrido(dr, "⚽ " if False else d["gols"], MARGEM, yy, W - 2 * MARGEM - 40, F(INTER_SB, 28), (225, 225, 225))
        yy += 60
    if d.get("melhor"):
        dr.text((MARGEM, yy), "★ MELHOR EM CAMPO", font=F(INTER_BL, 28), fill=YELLOW)
        texto_ajustado(dr, d["melhor"].upper(), MARGEM, yy + 40, 560, 84, anchor="lt")
    if d.get("resumo"):
        texto_corrido(dr, d["resumo"], MARGEM, 1060, 540, F(INTER, 32), (225, 225, 225))
    masc = {"VITÓRIA": "02_comemorando_vitoria.png", "EMPATE": "06_pensativo_rumores.png",
            "DERROTA": "07_desespero_derrota_lesao.png"}[res]
    mascote(img, d.get("mascote", masc), 450)
    rodape(dr, d.get("fonte", "Plantão do Urubu"))
    img.save(saida)
    return saida
