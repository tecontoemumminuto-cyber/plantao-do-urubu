"""Modelo oficial do post do Plantão do Urubu (1080x1350).

Uso:
    from template import gerar_post
    gerar_post({
        "foto": "foto.jpg",
        "credito": "Foto: Marcelo Cortes / CRF",
        "titulo": "Boto fala sobre [volta de Gabigol] ao Flamengo",   # [entre colchetes] = vermelho
        "linha_fina": "O diretor de futebol José Boto comentou ...",
        "fonte": "ESPN Brasil",
        "tag": "PLANTÃO",
        "mascote": "../mascotes/01_reporter_noticias.png",
    }, "saida.png")
"""
import re
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps

W, H = 1080, 1350
RED = (226, 30, 40)
BLACK = (10, 10, 10)
WHITE = (255, 255, 255)
YELLOW = (255, 210, 0)
GRAY = (200, 200, 200)

ANTON = "/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf"
INTER = "/usr/share/fonts/opentype/inter/Inter-Regular.otf"
INTER_SB = "/usr/share/fonts/opentype/inter/Inter-SemiBold.otf"
INTER_B = "/usr/share/fonts/opentype/inter/Inter-Bold.otf"
INTER_BL = "/usr/share/fonts/opentype/inter/Inter-Black.otf"
EMOJI = "/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf"

HEADER_H = 112          # faixa preta do topo
FOTO_TOPO = 124         # onde começa a foto
FOTO_FIM = 790          # onde a foto termina (com degradê para o preto)
MARGEM = 64


def F(path, size):
    return ImageFont.truetype(path, size)


def emoji(char, size):
    """Renderiza um emoji colorido (Noto só desenha em 109px) e redimensiona."""
    fnt = ImageFont.truetype(EMOJI, 109)
    im = Image.new("RGBA", (136, 128), (0, 0, 0, 0))
    ImageDraw.Draw(im).text((0, 0), char, font=fnt, embedded_color=True)
    im = im.crop(im.getbbox())
    r = size / im.height
    return im.resize((int(im.width * r), size), Image.LANCZOS)


def fundo():
    """Preto com brilho vermelho no canto inferior direito."""
    img = Image.new("RGB", (W, H), BLACK)
    glow = Image.new("L", (W, H), 0)
    ImageDraw.Draw(glow).ellipse([W * 0.35, H * 0.55, W * 1.45, H * 1.35], fill=255)
    glow = glow.filter(ImageFilter.GaussianBlur(170))
    vermelho = Image.new("RGB", (W, H), (110, 8, 14))
    img.paste(vermelho, (0, 0), glow.point(lambda v: int(v * 0.85)))
    return img


def colar_foto(img, caminho):
    area_h = FOTO_FIM - FOTO_TOPO
    foto = ImageOps.fit(Image.open(caminho).convert("RGB"), (W, area_h), Image.LANCZOS, centering=(0.5, 0.3))
    mask = Image.new("L", (W, area_h), 255)
    md = ImageDraw.Draw(mask)
    inicio = int(area_h * 0.62)
    for y in range(inicio, area_h):
        md.line([(0, y), (W, y)], fill=int(255 * (1 - (y - inicio) / (area_h - inicio)) ** 1.4))
    img.paste(foto, (0, FOTO_TOPO), mask)


def cabecalho(d):
    d.rectangle([0, 0, W, HEADER_H], fill=BLACK)
    x, base = MARGEM, 80
    f1, f2 = F(ANTON, 34), F(ANTON, 62)
    d.text((x, base), "PLANTÃO DO", font=f1, fill=(225, 225, 225), anchor="ls")
    x += d.textlength("PLANTÃO DO ", font=f1) + 4
    d.text((x, base + 2), "URUBU", font=f2, fill=WHITE, anchor="ls")
    x += d.textlength("URUBU", font=f2) + 3
    d.rectangle([x, base - 9, x + 9, base + 1], fill=RED)
    fh = F(INTER_SB, 30)
    d.text((W - MARGEM, 60), "@plantaodourubu", font=fh, fill=GRAY, anchor="rm")
    d.rectangle([0, HEADER_H, W, HEADER_H + 5], fill=RED)


def selo(img, texto):
    d = ImageDraw.Draw(img)
    x, y, h = 66, 196, 70
    ft = F(INTER_BL, 40)
    em = emoji("🚨", 46)
    w = 30 + em.width + 16 + int(d.textlength(texto, font=ft)) + 34
    d.rectangle([x + 8, y + 8, x + w + 8, y + h + 8], fill=BLACK)   # sombra
    d.rectangle([x, y, x + w, y + h], fill=YELLOW)
    img.paste(em, (x + 30, y + (h - em.height) // 2), em)
    d.text((x + 30 + em.width + 16, y + h // 2 + 2), texto, font=ft, fill=BLACK, anchor="lm")


def palavras_com_cor(titulo):
    """'Boto fala sobre [volta de Gabigol] ao Flamengo' -> [(palavra, cor), ...]"""
    out = []
    for parte in re.split(r"(\[[^\]]+\])", titulo):
        if not parte:
            continue
        cor = RED if parte.startswith("[") else WHITE
        for p in parte.strip("[]").split():
            out.append((p.upper(), cor))
    return out


def titulo(d, texto, y, larg_max=W - 2 * MARGEM, max_linhas=3):
    palavras = palavras_com_cor(texto)
    tam = 88
    while tam > 54:
        fnt = F(ANTON, tam)
        esp = d.textlength(" ", font=fnt)
        linhas, linha, lw = [], [], 0
        for p, c in palavras:
            pw = d.textlength(p, font=fnt)
            if linha and lw + esp + pw > larg_max:
                linhas.append(linha)
                linha, lw = [], 0
            linha.append((p, c, pw))
            lw += (esp if len(linha) > 1 else 0) + pw
        linhas.append(linha)
        if len(linhas) <= max_linhas:
            break
        tam -= 4
    alt = int(tam * 1.16)
    for ln in linhas:
        x = MARGEM
        for p, c, pw in ln:
            d.text((x, y + int(tam * 0.92)), p, font=fnt, fill=c, anchor="ls")
            x += pw + esp
        y += alt
    return y


def texto_corrido(d, texto, x, y, larg, fnt, cor, entre=1.38):
    linha = ""
    for p in texto.split():
        t = (linha + " " + p).strip()
        if d.textlength(t, font=fnt) > larg and linha:
            d.text((x, y), linha, font=fnt, fill=cor)
            y += int(fnt.size * entre)
            linha = p
        else:
            linha = t
    d.text((x, y), linha, font=fnt, fill=cor)
    return y + int(fnt.size * entre)


def rodape(d, fonte):
    f1, f2 = F(INTER, 24), F(INTER_B, 24)
    y = H - 72
    d.text((MARGEM, y), "Fonte: ", font=f1, fill=(170, 170, 170))
    d.text((MARGEM + d.textlength("Fonte: ", font=f1), y), fonte, font=f2, fill=WHITE)
    seg = 60
    for i in range(0, W, seg):
        d.rectangle([i, H - 16, i + seg, H], fill=RED if (i // seg) % 2 == 0 else BLACK)


def gerar_post(n, saida):
    img = fundo()
    colar_foto(img, n["foto"])
    d = ImageDraw.Draw(img)
    cabecalho(d)
    selo(img, n.get("tag", "PLANTÃO"))
    if n.get("credito"):
        d.text((W - 26, 668), n["credito"], font=F(INTER_SB, 22), fill=(235, 235, 235), anchor="rs",
               stroke_width=2, stroke_fill=(0, 0, 0))
    y = titulo(d, n["titulo"], 706, larg_max=W - 2 * MARGEM - 60)
    d.rectangle([MARGEM, y + 18, MARGEM + 90, y + 25], fill=RED)
    texto_corrido(d, n["linha_fina"], MARGEM, y + 58, 560, F(INTER, 32), (238, 238, 238))
    m = Image.open(n.get("mascote", "../mascotes/01_reporter_noticias.png")).convert("RGBA")
    alvo_h = 450
    m = m.resize((int(m.width * alvo_h / m.height), alvo_h), Image.LANCZOS)
    img.paste(m, (W - m.width + 6, H - 16 - m.height), m)
    rodape(d, n["fonte"])
    img.save(saida)
    return saida


if __name__ == "__main__":
    gerar_post({
        "foto": "assets/foto_exemplo.png",
        "credito": "Foto: Marcelo Cortes / CRF",
        "titulo": "Boto fala sobre [volta de Gabigol] ao Flamengo",
        "linha_fina": "O diretor de futebol José Boto comentou a chance de retorno do atacante, que está emprestado ao Santos.",
        "fonte": "ESPN Brasil",
    }, "out/post_modelo.png")
