"""Kit de ícones "Arquivo Rubro-Negro" — SVG + PNG transparentes (512 px)."""
import os, subprocess

R, W, G, K, D = "#D7141A", "#F4F1EA", "#D9A441", "#0E0E0E", "#2A2A2A"
OUT = "/home/claude/reels/icones"
os.makedirs(f"{OUT}/svg", exist_ok=True); os.makedirs(f"{OUT}/png", exist_ok=True)

def head(cx, cy, r=34, c=W):
    return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{c}"/>'

def limb(pts, c=W, w=34):
    p = " ".join(f"{x},{y}" for x, y in pts)
    return f'<polyline points="{p}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'

def ball(cx, cy, r):
    s = r / 100
    pent = " ".join(f"{cx+x*s},{cy+y*s}" for x, y in [(0,-38),(36,-12),(22,31),(-22,31),(-36,-12)])
    seams = "".join(
        f'<line x1="{cx+x1*s}" y1="{cy+y1*s}" x2="{cx+x2*s}" y2="{cy+y2*s}" stroke="{K}" stroke-width="{7*s}" stroke-linecap="round"/>'
        for x1,y1,x2,y2 in [(0,-38,0,-96),(36,-12,92,-30),(22,31,57,80),(-22,31,-57,80),(-36,-12,-92,-30)])
    return (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{W}"/>{seams}<polygon points="{pent}" fill="{K}"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{K}" stroke-width="{6*s}"/>')

def stripes_clip(id_, shape):
    """aplica listras rubro-negras dentro de um shape"""
    bands = "".join(f'<rect x="0" y="{y}" width="512" height="22" fill="{R if (y//22)%2==0 else K}"/>' for y in range(0, 512, 22))
    return f'<clipPath id="{id_}">{shape}</clipPath><g clip-path="url(#{id_})">{bands}</g>'

I = {}

I["jogador_correndo"] = head(300, 92) + limb([(282,150),(250,280)], R, 58) + \
    limb([(262,175),(330,215),(372,180)]) + limb([(262,175),(200,215),(170,270)]) + \
    limb([(250,280),(320,340),(300,440)]) + limb([(250,280),(190,350),(120,350)]) + \
    limb([(300,440),(334,446)], W, 26) + limb([(120,350),(110,320)], W, 26)

I["jogador_chutando"] = head(220, 95) + limb([(225,155),(240,285)], R, 58) + \
    limb([(232,180),(160,220),(120,200)]) + limb([(232,180),(300,200),(350,170)]) + \
    limb([(240,285),(225,380),(230,460)]) + limb([(240,285),(330,330),(380,300)]) + ball(430, 300, 42)

I["goleiro"] = head(256, 150) + limb([(256,205),(256,330)], G, 62) + \
    limb([(256,225),(170,170),(120,90)]) + limb([(256,225),(342,170),(392,90)]) + \
    f'<circle cx="118" cy="82" r="30" fill="{G}"/><circle cx="394" cy="82" r="30" fill="{G}"/>' + \
    limb([(256,330),(200,400),(185,470)]) + limb([(256,330),(312,400),(327,470)])

I["artilheiro_comemorando"] = head(256, 140) + limb([(256,198),(256,320)], R, 62) + \
    limb([(256,220),(185,160),(160,70)]) + limb([(256,220),(327,160),(352,70)]) + \
    limb([(256,320),(215,400),(220,470)]) + limb([(256,320),(297,400),(292,470)])

I["torcida"] = "".join(
    head(x, y, 30, c) + f'<path d="M{x-55},{y+150} Q{x-55},{y+45} {x},{y+45} Q{x+55},{y+45} {x+55},{y+150} Z" fill="{c}"/>'
    for x, y, c in [(140,250,D),(372,250,D),(256,200,W),(170,300,R),(342,300,R)]) + \
    limb([(256,240),(200,150)], W, 22) + limb([(256,240),(312,150)], W, 22) + \
    f'<rect x="60" y="440" width="392" height="20" rx="10" fill="{G}"/>'

I["tecnico"] = head(256, 120, 40) + \
    f'<path d="M166,470 L176,250 Q180,190 256,185 Q332,190 336,250 L346,470 Z" fill="{D}"/>' + \
    f'<polygon points="256,190 236,250 256,330 276,250" fill="{W}"/><polygon points="246,215 266,215 262,320 256,335 250,320" fill="{R}"/>' + \
    f'<rect x="330" y="250" width="90" height="120" rx="10" fill="{W}"/><rect x="345" y="270" width="60" height="8" fill="{K}"/><rect x="345" y="292" width="60" height="8" fill="{K}"/><rect x="345" y="314" width="40" height="8" fill="{K}"/>'

I["bola"] = ball(256, 256, 190)

I["bola_rede"] = "".join(f'<line x1="{x}" y1="60" x2="{x}" y2="452" stroke="{D}" stroke-width="6"/>' for x in range(60, 460, 40)) + \
    "".join(f'<line x1="60" y1="{y}" x2="452" y2="{y}" stroke="{D}" stroke-width="6"/>' for y in range(60, 460, 40)) + ball(256, 270, 130)

def cup(handles=True, base_c=W):
    h = (f'<path d="M150,140 Q70,140 80,220 Q90,290 180,300" fill="none" stroke="{G}" stroke-width="26"/>'
         f'<path d="M362,140 Q442,140 432,220 Q422,290 332,300" fill="none" stroke="{G}" stroke-width="26"/>') if handles else ""
    return h + f'<path d="M140,100 L372,100 L360,230 Q350,320 256,340 Q162,320 152,230 Z" fill="{G}"/>' + \
        f'<rect x="232" y="335" width="48" height="60" fill="{G}"/>' + \
        f'<rect x="170" y="390" width="172" height="34" rx="6" fill="{G}"/><rect x="150" y="424" width="212" height="44" rx="6" fill="{base_c}"/>' + \
        f'<path d="M190,120 L200,220 Q206,270 240,295" fill="none" stroke="{W}" stroke-width="12" opacity=".45" stroke-linecap="round"/>'

I["taca_mundial"] = cup() + f'<polygon points="256,150 270,190 312,190 278,214 291,254 256,230 221,254 234,214 200,190 242,190" fill="{R}"/>'
I["taca_libertadores"] = f'<path d="M180,70 L332,70 L318,210 Q308,280 256,300 Q204,280 194,210 Z" fill="{G}"/>' + \
    f'<rect x="236" y="295" width="40" height="40" fill="{G}"/><circle cx="256" cy="345" r="26" fill="{G}"/>' + \
    f'<path d="M190,360 L322,360 L352,470 L160,470 Z" fill="{W}"/><rect x="190" y="390" width="132" height="10" fill="{D}"/><rect x="183" y="420" width="146" height="10" fill="{D}"/>'
I["taca_estadual"] = cup(handles=True, base_c=R)
I["medalha"] = f'<polygon points="170,40 230,40 290,230 230,230" fill="{R}"/><polygon points="342,40 282,40 222,230 282,230" fill="{K}" stroke="{R}" stroke-width="8"/>' + \
    f'<circle cx="256" cy="330" r="130" fill="{G}"/><circle cx="256" cy="330" r="96" fill="none" stroke="{W}" stroke-width="10" opacity=".6"/>' + \
    f'<text x="256" y="372" font-family="Anton" font-size="120" text-anchor="middle" fill="{K}">1</text>'

I["campo"] = f'<rect x="96" y="40" width="320" height="432" rx="8" fill="#1F6B3A"/>' + \
    "".join(f'<rect x="96" y="{40+i*54}" width="320" height="27" fill="#23783F"/>' for i in range(8)) + \
    f'<g fill="none" stroke="{W}" stroke-width="7"><rect x="116" y="60" width="280" height="392"/><line x1="116" y1="256" x2="396" y2="256"/>' + \
    f'<circle cx="256" cy="256" r="50"/><rect x="186" y="60" width="140" height="62"/><rect x="186" y="390" width="140" height="62"/></g>' + \
    f'<circle cx="256" cy="256" r="8" fill="{W}"/>'
I["estadio"] = f'<ellipse cx="256" cy="300" rx="230" ry="130" fill="{D}"/><ellipse cx="256" cy="300" rx="190" ry="98" fill="{W}"/>' + \
    f'<ellipse cx="256" cy="300" rx="150" ry="70" fill="#1F6B3A"/><line x1="256" y1="232" x2="256" y2="368" stroke="{W}" stroke-width="5"/>' + \
    "".join(f'<rect x="{x}" y="70" width="14" height="{110}" fill="{W}"/><rect x="{x-22}" y="56" width="58" height="26" rx="4" fill="{G}"/>' for x in (70, 428)) + \
    f'<path d="M26,300 L26,330 Q26,430 256,430 Q486,430 486,330 L486,300" fill="none" stroke="{R}" stroke-width="16"/>'
I["trave_gol"] = "".join(f'<line x1="{x}" y1="150" x2="{x+(256-x)*0.15}" y2="400" stroke="{D}" stroke-width="5"/>' for x in range(80, 440, 30)) + \
    "".join(f'<line x1="80" y1="{y}" x2="432" y2="{y}" stroke="{D}" stroke-width="5"/>' for y in range(170, 400, 30)) + \
    f'<polyline points="70,420 70,140 442,140 442,420" fill="none" stroke="{W}" stroke-width="22" stroke-linejoin="round"/>' + \
    f'<line x1="30" y1="425" x2="482" y2="425" stroke="{W}" stroke-width="8"/>'

I["camisa"] = stripes_clip("cam", '<path d="M170,60 L210,60 Q256,100 302,60 L342,60 L462,130 L420,220 L370,195 L370,470 L142,470 L142,195 L92,220 L50,130 Z"/>') + \
    f'<path d="M170,60 L210,60 Q256,100 302,60 L342,60 L462,130 L420,220 L370,195 L370,470 L142,470 L142,195 L92,220 L50,130 Z" fill="none" stroke="{W}" stroke-width="8" stroke-linejoin="round"/>' + \
    f'<path d="M210,60 Q256,110 302,60" fill="none" stroke="{W}" stroke-width="14"/>'
I["camisa_10"] = I["camisa"] + f'<text x="256" y="390" font-family="Anton" font-size="190" text-anchor="middle" fill="{W}" stroke="{K}" stroke-width="6">10</text>'
I["chuteira"] = f'<path d="M60,330 Q60,250 120,240 L250,200 Q300,190 320,240 L340,280 Q420,290 452,330 Q470,380 420,385 L90,385 Q60,385 60,330 Z" fill="{W}"/>' + \
    f'<path d="M250,200 L320,240 L340,280 L240,300 Z" fill="{R}"/>' + \
    "".join(f'<line x1="{x}" y1="250" x2="{x+30}" y2="235" stroke="{K}" stroke-width="7" stroke-linecap="round"/>' for x in (150, 185, 220)) + \
    "".join(f'<rect x="{x}" y="385" width="22" height="34" rx="5" fill="{G}"/>' for x in (100, 170, 300, 360, 410)) + \
    f'<line x1="60" y1="385" x2="452" y2="385" stroke="{K}" stroke-width="10"/>'
I["apito"] = f'<path d="M110,240 L320,240 A110,110 0 1 1 210,350 L110,350 Q80,350 80,320 L80,270 Q80,240 110,240 Z" fill="{W}"/>' + \
    f'<circle cx="320" cy="350" r="45" fill="{K}"/><rect x="120" y="215" width="120" height="25" fill="{W}"/>' + \
    f'<path d="M110,240 Q30,160 120,100 Q200,60 250,120" fill="none" stroke="{R}" stroke-width="14"/>'
I["cronometro"] = f'<rect x="226" y="40" width="60" height="40" rx="8" fill="{W}"/><rect x="246" y="76" width="20" height="30" fill="{W}"/>' + \
    f'<circle cx="256" cy="290" r="180" fill="{W}"/><circle cx="256" cy="290" r="150" fill="{K}"/>' + \
    f'<path d="M256,290 L256,140 A150,150 0 0 1 406,290 Z" fill="{R}"/>' + \
    "".join(f'<line x1="256" y1="152" x2="256" y2="175" stroke="{W}" stroke-width="8" transform="rotate({a} 256 290)"/>' for a in range(0, 360, 30)) + \
    f'<line x1="256" y1="290" x2="256" y2="170" stroke="{W}" stroke-width="12" stroke-linecap="round" transform="rotate(-60 256 290)"/><circle cx="256" cy="290" r="16" fill="{W}"/>'
I["placar"] = f'<rect x="40" y="130" width="432" height="250" rx="22" fill="{D}" stroke="{W}" stroke-width="8"/>' + \
    f'<rect x="80" y="180" width="140" height="160" rx="12" fill="{K}"/><rect x="292" y="180" width="140" height="160" rx="12" fill="{K}"/>' + \
    f'<line x1="80" y1="260" x2="220" y2="260" stroke="{D}" stroke-width="5"/><line x1="292" y1="260" x2="432" y2="260" stroke="{D}" stroke-width="5"/>' + \
    f'<text x="150" y="320" font-family="Anton" font-size="140" text-anchor="middle" fill="{R}">3</text><text x="362" y="320" font-family="Anton" font-size="140" text-anchor="middle" fill="{W}">0</text>' + \
    f'<circle cx="256" cy="235" r="9" fill="{G}"/><circle cx="256" cy="285" r="9" fill="{G}"/><rect x="200" y="380" width="20" height="90" fill="{W}"/><rect x="292" y="380" width="20" height="90" fill="{W}"/>'
I["aviao"] = f'<g transform="rotate(-35 256 256)"><path d="M70,256 Q70,226 110,226 L400,226 Q460,226 470,256 Q460,286 400,286 L110,286 Q70,286 70,256 Z" fill="{W}"/>' + \
    f'<polygon points="230,226 300,226 220,90 180,90" fill="{R}"/><polygon points="230,286 300,286 220,422 180,422" fill="{R}"/>' + \
    f'<polygon points="90,226 130,226 100,160 76,160" fill="{R}"/><polygon points="90,286 130,286 100,352 76,352" fill="{R}"/>' + \
    "".join(f'<circle cx="{x}" cy="248" r="7" fill="{K}"/>' for x in range(170, 400, 30)) + '</g>'
I["globo_pin"] = f'<circle cx="256" cy="290" r="170" fill="none" stroke="{W}" stroke-width="12"/>' + \
    f'<ellipse cx="256" cy="290" rx="75" ry="170" fill="none" stroke="{W}" stroke-width="8"/><line x1="86" y1="290" x2="426" y2="290" stroke="{W}" stroke-width="8"/>' + \
    f'<path d="M110,200 Q256,230 402,200" fill="none" stroke="{W}" stroke-width="8"/><path d="M110,380 Q256,350 402,380" fill="none" stroke="{W}" stroke-width="8"/>' + \
    f'<path d="M340,40 A60,60 0 0 1 400,100 Q400,150 340,215 Q280,150 280,100 A60,60 0 0 1 340,40 Z" fill="{R}"/><circle cx="340" cy="100" r="22" fill="{W}"/>'
I["calendario"] = f'<rect x="70" y="100" width="372" height="350" rx="24" fill="{W}"/><rect x="70" y="100" width="372" height="100" rx="24" fill="{R}"/><rect x="70" y="170" width="372" height="30" fill="{R}"/>' + \
    f'<rect x="150" y="60" width="26" height="80" rx="12" fill="{D}"/><rect x="336" y="60" width="26" height="80" rx="12" fill="{D}"/>' + \
    f'<text x="256" y="385" font-family="Anton" font-size="170" text-anchor="middle" fill="{K}">13</text><text x="256" y="172" font-family="Anton" font-size="56" text-anchor="middle" fill="{W}">DEZ</text>'
I["cartao_amarelo_vermelho"] = f'<rect x="120" y="110" width="170" height="250" rx="18" fill="{G}" transform="rotate(-12 205 235)"/>' + \
    f'<rect x="230" y="150" width="170" height="250" rx="18" fill="{R}" transform="rotate(10 315 275)"/>'
I["bandeira_escanteio"] = f'<rect x="150" y="70" width="18" height="380" fill="{W}"/>' + stripes_clip("band", '<path d="M168,75 L400,140 L168,220 Z"/>') + \
    f'<path d="M80,450 Q160,400 240,450" fill="none" stroke="{W}" stroke-width="10"/>'
I["megafone"] = f'<path d="M110,210 L290,110 L290,400 L110,300 Z" fill="{W}"/><rect x="60" y="200" width="60" height="110" rx="14" fill="{R}"/>' + \
    f'<rect x="130" y="300" width="50" height="120" rx="14" fill="{D}"/>' + \
    "".join(f'<path d="M{330+i*40},{180-i*25} Q{370+i*50},255 {330+i*40},{330+i*25}" fill="none" stroke="{R}" stroke-width="16" stroke-linecap="round"/>' for i in range(3))
I["estrela_titulo"] = f'<polygon points="256,40 315,190 476,195 350,295 395,450 256,360 117,450 162,295 36,195 197,190" fill="{G}"/>' + \
    f'<polygon points="256,110 290,200 386,203 311,262 337,355 256,302 175,355 201,262 126,203 222,200" fill="{W}" opacity=".25"/>'
def wing(sign):
    # asa com "dedos" de penas, espelhada por sign
    pts=[(0,0),(60,-40),(140,-70),(200,-70),(225,-60)]
    tips=[(240,-40),(232,-20),(245,0),(232,15),(238,35),(220,45),(222,62),(200,65)]
    back=[(150,60),(80,50),(20,40)]
    allp=pts+tips+back
    return " ".join(f"{256+sign*x},{220+y}" for x,y in allp)
I["urubu_silhueta"] = f'<polygon points="{wing(1)}" fill="{W}"/><polygon points="{wing(-1)}" fill="{W}"/>' + \
    f'<ellipse cx="256" cy="260" rx="40" ry="95" fill="{W}"/><polygon points="226,330 286,330 300,400 256,385 212,400" fill="{W}"/>' + \
    f'<circle cx="256" cy="160" r="30" fill="{R}"/><polygon points="246,175 266,175 256,205" fill="{G}"/>' + \
    f'<path d="M222,200 Q256,222 290,200" fill="none" stroke="{R}" stroke-width="14" stroke-linecap="round"/>'

names = sorted(I)
for n in names:
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512" width="512" height="512">{I[n]}</svg>'
    open(f"{OUT}/svg/{n}.svg", "w").write(svg)
    subprocess.run(["rsvg-convert", "-w", "512", "-h", "512", f"{OUT}/svg/{n}.svg", "-o", f"{OUT}/png/{n}.png"], check=True)

# folha de contato
from PIL import Image, ImageDraw, ImageFont
cols, cell = 6, 300
rows = -(-len(names)//cols)
sheet = Image.new("RGB", (cols*cell, rows*(cell+50) + 140), "#0E0E0E")
d = ImageDraw.Draw(sheet)
fa = ImageFont.truetype("/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf", 64)
fm = ImageFont.truetype("/usr/share/fonts/truetype/google-fonts/ofl/montserrat/Montserrat[wght].ttf", 22)
d.text((40, 30), f"KIT DE ÍCONES • ARQUIVO RUBRO-NEGRO  ({len(names)})", font=fa, fill="#F4F1EA")
for i, n in enumerate(names):
    x, y = (i % cols)*cell, (i//cols)*(cell+50) + 140
    d.rounded_rectangle([x+12, y+8, x+cell-12, y+cell-12], 18, fill="#181818")
    ic = Image.open(f"{OUT}/png/{n}.png").resize((230, 230))
    sheet.paste(ic, (x+35, y+30), ic)
    tw = d.textlength(n, font=fm); d.text((x+(cell-tw)/2, y+cell-4), n, font=fm, fill="#D9A441")
sheet.save("/home/claude/reels/kit_icones.png")
print(len(names))
