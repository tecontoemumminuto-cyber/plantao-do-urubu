"""Monta uma foto inteira a partir de capturas de tela do navegador do app Claude.

Como funciona (sem clicar em "Salvar"):
1. Abre a URL da foto no navegador e mostra a imagem no tamanho original:
   img.style = 'display:block;margin:0;width:<natW>px;height:<natH>px;max-width:none'
2. Lê innerWidth (iw) e o tamanho visível (clientWidth/clientHeight = cw/ch).
3. Rola a página em grade (passos de cw na horizontal e ch na vertical; a última
   posição de cada eixo é natW-cw / natH-ch) e tira um screenshot (scale 1) em cada posição.
4. Roda este script com os screenshots e as posições de rolagem.

Uso:
    python3 costurar_foto.py saida.jpg NAT_W NAT_H IW CW CH  shot1.jpg:X:Y  shot2.jpg:X:Y ...
"""
import sys
from PIL import Image

saida, nat_w, nat_h, iw, cw, ch = sys.argv[1], *map(int, sys.argv[2:7])
out = Image.new("RGB", (nat_w, nat_h))
for item in sys.argv[7:]:
    caminho, x, y = item.rsplit(":", 2)
    x, y = int(x), int(y)
    s = Image.open(caminho).convert("RGB")
    r = iw / s.width  # screenshot vem levemente reduzido (ex.: 809 -> 800 px)
    s = s.resize((round(s.width * r), round(s.height * r)), Image.LANCZOS)
    s = s.crop((0, 0, min(cw, nat_w - x), min(ch, nat_h - y)))
    out.paste(s, (x, y))
out.save(saida, quality=93)
print(saida, out.size)
