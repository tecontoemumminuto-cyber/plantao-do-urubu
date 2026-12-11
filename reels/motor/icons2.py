"""Kit de ícones v2 "Arquivo Rubro-Negro": vetores com volume (degradê), contorno, brilho e sombra.
Gera icones2/svg e icones2/png (512 px, fundo transparente), com os mesmos nomes do kit v1."""
import os, subprocess, math

AQUI = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(AQUI, "icones2")
os.makedirs(f"{OUT}/svg", exist_ok=True); os.makedirs(f"{OUT}/png", exist_ok=True)

INK = "#0E0E0E"
DEFS = """
<defs>
 <filter id="sh" x="-30%" y="-30%" width="160%" height="160%"><feDropShadow dx="0" dy="14" stdDeviation="12" flood-color="#000" flood-opacity="0.55"/></filter>
 <linearGradient id="red" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FF4A4F"/><stop offset="0.55" stop-color="#D7141A"/><stop offset="1" stop-color="#8E0A0E"/></linearGradient>
 <linearGradient id="gold" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFE7A3"/><stop offset="0.35" stop-color="#E9B54E"/><stop offset="0.7" stop-color="#B98222"/><stop offset="1" stop-color="#7C5312"/></linearGradient>
 <linearGradient id="goldv" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFE7A3"/><stop offset="0.5" stop-color="#D9A441"/><stop offset="1" stop-color="#8A5C15"/></linearGradient>
 <linearGradient id="white" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFFFFF"/><stop offset="1" stop-color="#CFCAC0"/></linearGradient>
 <linearGradient id="dark" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4A4A4A"/><stop offset="1" stop-color="#151515"/></linearGradient>
 <linearGradient id="skin" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#E2A77E"/><stop offset="1" stop-color="#A8684A"/></linearGradient>
 <linearGradient id="grass" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3FA65E"/><stop offset="1" stop-color="#1B6232"/></linearGradient>
 <linearGradient id="steel" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#9A9A9A"/><stop offset="0.45" stop-color="#F4F4F4"/><stop offset="1" stop-color="#7A7A7A"/></linearGradient>
 <linearGradient id="yellow" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFE45C"/><stop offset="1" stop-color="#E0A800"/></linearGradient>
 <radialGradient id="ballg" cx="0.35" cy="0.3" r="0.8"><stop offset="0" stop-color="#FFFFFF"/><stop offset="0.7" stop-color="#E6E2DA"/><stop offset="1" stop-color="#9C978E"/></radialGradient>
 <radialGradient id="globe" cx="0.35" cy="0.3" r="0.85"><stop offset="0" stop-color="#3B3B3B"/><stop offset="1" stop-color="#121212"/></radialGradient>
 <pattern id="stripes" width="40" height="40" patternUnits="userSpaceOnUse"><rect width="40" height="40" fill="#141414"/><rect width="40" height="20" fill="#D7141A"/></pattern>
 <linearGradient id="fold" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#000" stop-opacity="0.35"/><stop offset="0.25" stop-color="#000" stop-opacity="0"/><stop offset="0.75" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity="0.35"/></linearGradient>
</defs>"""

def svg(body):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512" width="512" height="512">{DEFS}<g filter="url(#sh)">{body}</g></svg>'

def shine(d, op=0.35):
    return f'<path d="{d}" fill="#FFFFFF" opacity="{op}"/>'

# ---------- peças ----------
def ball(cx, cy, r):
    s = r / 100
    pent = lambda ox, oy, k: " ".join(f"{cx+(ox+math.cos(math.radians(-90+72*i))*k)*s},{cy+(oy+math.sin(math.radians(-90+72*i))*k)*s}" for i in range(5))
    p = [pent(0, 0, 34)] + [pent(math.cos(math.radians(-90 + 72 * i)) * 80, math.sin(math.radians(-90 + 72 * i)) * 80, 26) for i in range(5)]
    clip = f'<clipPath id="bc{cx}{cy}"><circle cx="{cx}" cy="{cy}" r="{r}"/></clipPath>'
    seams = "".join(f'<line x1="{cx+math.cos(math.radians(-90+72*i))*34*s}" y1="{cy+math.sin(math.radians(-90+72*i))*34*s}" '
                    f'x2="{cx+math.cos(math.radians(-90+72*i))*58*s}" y2="{cy+math.sin(math.radians(-90+72*i))*58*s}" stroke="{INK}" stroke-width="{5*s}"/>' for i in range(5))
    return (clip + f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="url(#ballg)"/>'
            f'<g clip-path="url(#bc{cx}{cy})">' + "".join(f'<polygon points="{q}" fill="#1A1A1A"/>' for q in p) + seams + '</g>'
            f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{INK}" stroke-width="{7*s}"/>'
            f'<ellipse cx="{cx-35*s}" cy="{cy-45*s}" rx="{28*s}" ry="{16*s}" fill="#fff" opacity="0.6" transform="rotate(-30 {cx-35*s} {cy-45*s})"/>')

def limb(pts, color="url(#skin)", w=30, outline=True):
    p = " ".join(f"{x},{y}" for x, y in pts)
    o = f'<polyline points="{p}" fill="none" stroke="{INK}" stroke-width="{w+12}" stroke-linecap="round" stroke-linejoin="round"/>' if outline else ""
    return o + f'<polyline points="{p}" fill="none" stroke="{color}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'

def head(cx, cy, r=36, hair="#1A1A1A"):
    return (f'<circle cx="{cx}" cy="{cy}" r="{r+6}" fill="{INK}"/><circle cx="{cx}" cy="{cy}" r="{r}" fill="url(#skin)"/>'
            f'<path d="M{cx-r},{cy-4} A{r},{r} 0 0 1 {cx+r},{cy-4} Q{cx},{cy-r*0.55} {cx-r},{cy-4} Z" fill="{hair}"/>'
            f'<ellipse cx="{cx-r*0.35}" cy="{cy+r*0.1}" rx="{r*0.18}" ry="{r*0.12}" fill="#fff" opacity="0.25"/>')

def torso(x1, y1, x2, y2, w=70, fill="url(#stripes)"):
    """tronco como cápsula entre ombro (x1,y1) e quadril (x2,y2), com listras e volume"""
    ang = math.degrees(math.atan2(y2 - y1, x2 - x1)) - 90
    L = math.hypot(x2 - x1, y2 - y1)
    return (f'<g transform="translate({x1},{y1}) rotate({ang})">'
            f'<rect x="{-w/2-6}" y="-14" width="{w+12}" height="{L+20}" rx="{w/2}" fill="{INK}"/>'
            f'<rect x="{-w/2}" y="-8" width="{w}" height="{L+8}" rx="{w/2-6}" fill="{fill}"/>'
            f'<rect x="{-w/2}" y="-8" width="{w}" height="{L+8}" rx="{w/2-6}" fill="url(#fold)"/>'
            f'<rect x="{-w/2+10}" y="0" width="{w*0.22}" height="{L*0.7}" rx="8" fill="#fff" opacity="0.18"/></g>')

def player(hd, sh, hip, arms, legs, shirt="url(#stripes)", boots="#141414"):
    """jogador: head=(x,y); sh/hip = ombro/quadril; arms/legs = listas de pontos a partir do ombro/quadril"""
    out = ""
    for lg in legs:  # pernas: coxa com calção branco, meia vermelha e chuteira
        out += limb(lg, "url(#skin)", 30)
        out += limb(lg[:2], "url(#white)", 40, outline=False)
        out += limb(lg[-2:], "url(#red)", 30, outline=False)
        fx, fy = lg[-1]
        out += f'<ellipse cx="{fx+10}" cy="{fy+6}" rx="30" ry="16" fill="{boots}" stroke="{INK}" stroke-width="5"/>'
    for ar in arms:
        out += limb(ar, "url(#skin)", 26)
        out += limb(ar[:2], shirt if shirt != "url(#stripes)" else "url(#red)", 32, outline=False)
    out += torso(*sh, *hip, 82, shirt)
    out += f'<path d="M{hip[0]-44},{hip[1]-6} h88 v26 q-44,14 -88,0 z" fill="url(#white)" stroke="{INK}" stroke-width="6"/>'
    out += head(*hd)
    return out

def cup(base="url(#red)", star=False):
    b = (f'<path d="M150,64 L362,64 L350,190 Q340,290 256,312 Q172,290 162,190 Z" fill="url(#gold)" stroke="{INK}" stroke-width="10"/>'
         f'<path d="M150,96 Q70,96 76,170 Q84,236 170,250" fill="none" stroke="{INK}" stroke-width="34" stroke-linecap="round"/>'
         f'<path d="M362,96 Q442,96 436,170 Q428,236 342,250" fill="none" stroke="{INK}" stroke-width="34" stroke-linecap="round"/>'
         f'<path d="M150,96 Q70,96 76,170 Q84,236 170,250" fill="none" stroke="url(#goldv)" stroke-width="20" stroke-linecap="round"/>'
         f'<path d="M362,96 Q442,96 436,170 Q428,236 342,250" fill="none" stroke="url(#goldv)" stroke-width="20" stroke-linecap="round"/>'
         f'<rect x="230" y="306" width="52" height="64" fill="url(#goldv)" stroke="{INK}" stroke-width="8"/>'
         f'<path d="M176,370 h160 l16,40 h-192 z" fill="url(#gold)" stroke="{INK}" stroke-width="8"/>'
         f'<rect x="150" y="408" width="212" height="54" rx="8" fill="{base}" stroke="{INK}" stroke-width="8"/>'
         f'<rect x="176" y="424" width="160" height="8" rx="4" fill="#fff" opacity="0.35"/>'
         + shine("M186,82 L214,82 L206,230 Q196,250 186,236 Z", 0.45))
    if star:
        b += f'<polygon points="256,128 274,178 326,180 284,210 300,260 256,230 212,260 228,210 186,180 238,178" fill="url(#red)" stroke="{INK}" stroke-width="6"/>'
    return b

I = {}
# jogadores
I["jogador_correndo"] = player((300, 96), (282, 160), (250, 282), arms=[[(270, 176), (336, 214), (382, 178)], [(270, 176), (204, 214), (172, 268)]],
                               legs=[[(250, 290), (318, 348), (298, 440)], [(250, 290), (190, 352), (120, 350)]])
I["jogador_chutando"] = player((214, 96), (222, 160), (236, 284), arms=[[(228, 176), (156, 216), (112, 196)], [(228, 176), (300, 200), (350, 168)]],
                               legs=[[(236, 292), (222, 382), (228, 456)], [(236, 292), (326, 336), (380, 300)]]) + ball(436, 296, 44)
I["artilheiro_comemorando"] = player((256, 120), (256, 184), (256, 308), arms=[[(256, 198), (186, 140), (160, 62)], [(256, 198), (326, 140), (352, 62)]],
                                     legs=[[(240, 316), (212, 392), (196, 462)], [(272, 316), (300, 392), (316, 462)]])
I["goleiro"] = player((256, 142), (256, 204), (256, 322), arms=[[(256, 214), (170, 170), (118, 92)], [(256, 214), (342, 170), (394, 92)]],
                      legs=[[(240, 330), (196, 400), (176, 466)], [(272, 330), (316, 400), (336, 466)]], shirt="url(#yellow)") + \
    "".join(f'<circle cx="{x}" cy="88" r="26" fill="url(#white)" stroke="{INK}" stroke-width="7"/>' for x in (114, 398))

# bolas e gol
I["bola"] = ball(256, 256, 196)
net = "".join(f'<line x1="{x}" y1="110" x2="{x+(256-x)*0.12}" y2="420" stroke="#9A968E" stroke-width="4"/>' for x in range(70, 450, 28)) + \
      "".join(f'<line x1="70" y1="{y}" x2="442" y2="{y}" stroke="#9A968E" stroke-width="4"/>' for y in range(110, 430, 28))
I["bola_rede"] = net + f'<path d="M50,100 H462 V440" fill="none" stroke="{INK}" stroke-width="30"/><path d="M50,100 H462 V440 M50,100 V440" fill="none" stroke="url(#white)" stroke-width="18"/>' + ball(256, 300, 110)
I["trave_gol"] = net + f'<path d="M50,440 V100 H462 V440" fill="none" stroke="{INK}" stroke-width="32"/><path d="M50,440 V100 H462 V440" fill="none" stroke="url(#steel)" stroke-width="20"/>'

# taças e medalha
I["taca_estadual"] = cup()
I["taca_mundial"] = cup(star=True)
I["taca_libertadores"] = (f'<path d="M178,52 L334,52 L322,200 Q312,282 256,302 Q200,282 190,200 Z" fill="url(#steel)" stroke="{INK}" stroke-width="10"/>'
                          f'<ellipse cx="256" cy="52" rx="78" ry="18" fill="#DADADA" stroke="{INK}" stroke-width="8"/>'
                          f'<rect x="236" y="300" width="40" height="40" fill="url(#steel)" stroke="{INK}" stroke-width="8"/>'
                          f'<path d="M186,340 h140 l30,110 h-200 z" fill="url(#dark)" stroke="{INK}" stroke-width="8"/>'
                          + "".join(f'<rect x="{196-k*6}" y="{360+k*26}" width="{120+k*12}" height="10" rx="3" fill="url(#gold)"/>' for k in range(3))
                          + shine("M200,70 L224,70 L216,220 Q206,236 198,222 Z", 0.5))
I["medalha"] = (f'<path d="M160,30 L224,30 L292,214 L228,214 Z" fill="url(#red)" stroke="{INK}" stroke-width="8"/>'
                f'<path d="M352,30 L288,30 L220,214 L284,214 Z" fill="#1A1A1A" stroke="{INK}" stroke-width="8"/>'
                f'<circle cx="256" cy="320" r="132" fill="{INK}"/><circle cx="256" cy="320" r="122" fill="url(#gold)"/>'
                f'<circle cx="256" cy="320" r="92" fill="none" stroke="#FFE7A3" stroke-width="8" opacity="0.8"/>'
                f'<text x="256" y="372" font-family="Anton" font-size="150" text-anchor="middle" fill="#7C5312">1</text>'
                + shine("M170,280 A92,92 0 0 1 240,214 L246,236 A72,72 0 0 0 192,288 Z", 0.4))
I["estrela_titulo"] = (f'<polygon points="256,30 318,186 486,192 354,296 400,462 256,368 112,462 158,296 26,192 194,186" fill="url(#gold)" stroke="{INK}" stroke-width="12" stroke-linejoin="round"/>'
                       f'<polygon points="256,30 256,368 112,462 158,296 26,192 194,186" fill="#fff" opacity="0.18"/>')

# camisas
shirt_path = "M170,52 L212,52 Q256,96 300,52 L342,52 L470,128 L424,232 L372,204 L372,470 L140,470 L140,204 L88,232 L42,128 Z"
I["camisa"] = (f'<path d="{shirt_path}" fill="url(#stripes)" stroke="{INK}" stroke-width="12" stroke-linejoin="round"/>'
               f'<path d="{shirt_path}" fill="url(#fold)"/>'
               f'<path d="M212,52 Q256,96 300,52 Q256,120 212,52 Z" fill="url(#white)" stroke="{INK}" stroke-width="6"/>'
               + shine("M150,214 L176,214 L176,450 L150,450 Z", 0.12))
I["camisa_10"] = I["camisa"] + f'<text x="256" y="400" font-family="Anton" font-size="200" text-anchor="middle" fill="url(#white)" stroke="{INK}" stroke-width="8">10</text>'

# campo, estádio, torcida
I["campo"] = (f'<rect x="90" y="30" width="332" height="452" rx="16" fill="url(#grass)" stroke="{INK}" stroke-width="10"/>'
              + "".join(f'<rect x="96" y="{36+k*56}" width="320" height="28" fill="#fff" opacity="0.06"/>' for k in range(8))
              + f'<g fill="none" stroke="#F4F1EA" stroke-width="6"><rect x="112" y="52" width="288" height="408"/><line x1="112" y1="256" x2="400" y2="256"/>'
              f'<circle cx="256" cy="256" r="52"/><rect x="186" y="52" width="140" height="70"/><rect x="186" y="390" width="140" height="70"/></g>'
              f'<circle cx="256" cy="256" r="7" fill="#F4F1EA"/>')
I["estadio"] = (f'<ellipse cx="256" cy="300" rx="236" ry="136" fill="url(#dark)" stroke="{INK}" stroke-width="10"/>'
                + "".join(f'<ellipse cx="256" cy="300" rx="{226-k*14}" ry="{128-k*8}" fill="none" stroke="{c}" stroke-width="5" opacity="0.9"/>'
                          for k, c in enumerate(["#D7141A", "#1A1A1A", "#D7141A", "#1A1A1A"]))
                + f'<ellipse cx="256" cy="304" rx="160" ry="80" fill="url(#grass)" stroke="#F4F1EA" stroke-width="6"/>'
                f'<line x1="256" y1="226" x2="256" y2="382" stroke="#F4F1EA" stroke-width="5"/><ellipse cx="256" cy="304" rx="30" ry="16" fill="none" stroke="#F4F1EA" stroke-width="4"/>'
                f'<path d="M20,300 Q20,450 256,450 Q492,450 492,300 L492,330 Q492,480 256,480 Q20,480 20,330 Z" fill="url(#red)" stroke="{INK}" stroke-width="6"/>'
                + "".join(f'<rect x="{x-7}" y="70" width="14" height="120" fill="url(#steel)" stroke="{INK}" stroke-width="4"/>'
                          f'<rect x="{x-34}" y="48" width="68" height="34" rx="6" fill="#FFF3C4" stroke="{INK}" stroke-width="6"/>'
                          f'<path d="M{x-34},82 L{x-90},200 L{x+90},200 L{x+34},82 Z" fill="#FFF3C4" opacity="0.12"/>' for x in (110, 402)))
def fan(x, y, s, shirt="url(#stripes)", up=True):
    arms = (limb([(x - 22 * s, y - 10 * s), (x - 46 * s, y - 70 * s)], "url(#skin)", 16 * s) + limb([(x + 22 * s, y - 10 * s), (x + 46 * s, y - 70 * s)], "url(#skin)", 16 * s)) if up else ""
    return (arms + f'<path d="M{x-44*s},{y+80*s} Q{x-44*s},{y-24*s} {x},{y-24*s} Q{x+44*s},{y-24*s} {x+44*s},{y+80*s} Z" fill="{shirt}" stroke="{INK}" stroke-width="{6*s}"/>'
            + head(x, y - 52 * s, 26 * s))
I["torcida"] = (fan(120, 330, 1.2, up=False) + fan(392, 330, 1.2, up=False) + fan(190, 300, 1.35) + fan(322, 300, 1.35) + fan(256, 270, 1.6)
                + f'<rect x="40" y="420" width="432" height="40" rx="10" fill="url(#gold)" stroke="{INK}" stroke-width="8"/>'
                + f'<path d="M330,120 L330,30 L470,60 L330,92" fill="url(#stripes)" stroke="{INK}" stroke-width="6"/><line x1="330" y1="30" x2="330" y2="250" stroke="{INK}" stroke-width="10"/>')

# objetos
I["apito"] = (f'<path d="M150,150 Q90,80 150,40" fill="none" stroke="url(#red)" stroke-width="16" stroke-linecap="round"/>'
              f'<path d="M110,220 L330,220 A120,120 0 1 1 214,340 L110,340 Q76,340 76,306 L76,254 Q76,220 110,220 Z" fill="url(#steel)" stroke="{INK}" stroke-width="12"/>'
              f'<circle cx="330" cy="330" r="46" fill="#1A1A1A"/><circle cx="318" cy="318" r="12" fill="#fff" opacity="0.5"/>'
              f'<circle cx="160" cy="170" r="24" fill="none" stroke="{INK}" stroke-width="10"/>' + shine("M100,236 L320,236 L320,252 L100,252 Z", 0.5))
I["cronometro"] = (f'<rect x="222" y="30" width="68" height="44" rx="10" fill="url(#steel)" stroke="{INK}" stroke-width="8"/>'
                   f'<rect x="242" y="70" width="28" height="32" fill="url(#steel)" stroke="{INK}" stroke-width="6"/>'
                   f'<circle cx="256" cy="290" r="196" fill="{INK}"/><circle cx="256" cy="290" r="184" fill="url(#steel)"/>'
                   f'<circle cx="256" cy="290" r="156" fill="#F7F5EF"/>'
                   f'<path d="M256,290 L256,134 A156,156 0 0 1 405,240 Z" fill="url(#red)" opacity="0.85"/>'
                   + "".join(f'<line x1="{256+math.sin(math.radians(k*30))*140}" y1="{290-math.cos(math.radians(k*30))*140}" x2="{256+math.sin(math.radians(k*30))*120}" y2="{290-math.cos(math.radians(k*30))*120}" stroke="{INK}" stroke-width="8"/>' for k in range(12))
                   + f'<line x1="256" y1="290" x2="160" y2="226" stroke="{INK}" stroke-width="12" stroke-linecap="round"/><circle cx="256" cy="290" r="16" fill="{INK}"/>'
                   + shine("M110,230 A156,156 0 0 1 200,150 L210,166 A136,136 0 0 0 130,238 Z", 0.5))
I["megafone"] = (f'<path d="M120,200 L320,90 L320,410 L120,300 Z" fill="url(#white)" stroke="{INK}" stroke-width="12" stroke-linejoin="round"/>'
                 f'<ellipse cx="320" cy="250" rx="34" ry="160" fill="url(#red)" stroke="{INK}" stroke-width="10"/>'
                 f'<rect x="60" y="196" width="70" height="108" rx="16" fill="url(#red)" stroke="{INK}" stroke-width="10"/>'
                 f'<path d="M150,296 L170,380 L210,380 L196,316" fill="url(#dark)" stroke="{INK}" stroke-width="8"/>'
                 + "".join(f'<path d="M{380+k*34},{170-k*20} Q{420+k*40},250 {380+k*34},{330+k*20}" fill="none" stroke="url(#red)" stroke-width="14" stroke-linecap="round"/>' for k in range(3))
                 + shine("M140,214 L310,120 L310,140 L140,232 Z", 0.5))
I["bandeira_escanteio"] = (f'<rect x="150" y="60" width="22" height="400" rx="8" fill="url(#steel)" stroke="{INK}" stroke-width="6"/>'
                           f'<path d="M172,66 Q280,60 410,120 Q300,170 172,206 Z" fill="url(#stripes)" stroke="{INK}" stroke-width="8"/>'
                           f'<path d="M172,66 Q280,60 410,120 Q300,170 172,206 Z" fill="url(#fold)"/>'
                           f'<ellipse cx="161" cy="462" rx="110" ry="22" fill="url(#grass)" stroke="{INK}" stroke-width="6"/>'
                           f'<path d="M60,462 A101,40 0 0 1 262,462" fill="none" stroke="#F4F1EA" stroke-width="6"/>')
I["cartao_amarelo_vermelho"] = (f'<rect x="110" y="110" width="180" height="262" rx="20" fill="url(#yellow)" stroke="{INK}" stroke-width="10" transform="rotate(-12 200 240)"/>'
                                f'<rect x="232" y="140" width="180" height="262" rx="20" fill="url(#red)" stroke="{INK}" stroke-width="10" transform="rotate(10 322 270)"/>'
                                + shine("M250,160 L280,160 L270,380 L244,376 Z", 0.25))
I["globo_pin"] = (f'<circle cx="256" cy="300" r="180" fill="url(#globe)" stroke="{INK}" stroke-width="10"/>'
                  + "".join(f'<ellipse cx="256" cy="300" rx="{180*k/4}" ry="180" fill="none" stroke="#F4F1EA" stroke-width="5" opacity="0.6"/>' for k in (1, 2, 3))
                  + "".join(f'<line x1="{256-math.sqrt(max(0,180**2-(y-300)**2))}" y1="{y}" x2="{256+math.sqrt(max(0,180**2-(y-300)**2))}" y2="{y}" stroke="#F4F1EA" stroke-width="5" opacity="0.6"/>' for y in (210, 300, 390))
                  + f'<path d="M340,40 A62,62 0 0 1 402,102 Q402,150 340,220 Q278,150 278,102 A62,62 0 0 1 340,40 Z" fill="url(#red)" stroke="{INK}" stroke-width="10"/>'
                  f'<circle cx="340" cy="102" r="24" fill="#F4F1EA"/>')
I["aviao"] = (f'<g transform="rotate(-35 256 256)">'
              f'<path d="M232,236 L160,96 L200,90 L300,236 Z" fill="url(#red)" stroke="{INK}" stroke-width="8"/>'
              f'<path d="M232,276 L160,416 L200,422 L300,276 Z" fill="url(#red)" stroke="{INK}" stroke-width="8"/>'
              f'<path d="M70,256 Q70,222 112,222 L404,222 Q466,222 478,256 Q466,290 404,290 L112,290 Q70,290 70,256 Z" fill="url(#white)" stroke="{INK}" stroke-width="10"/>'
              f'<path d="M100,222 L70,170 L110,170 L150,222 Z" fill="url(#red)" stroke="{INK}" stroke-width="8"/>'
              + "".join(f'<circle cx="{x}" cy="248" r="9" fill="#2A2A2A"/>' for x in range(180, 400, 34))
              + f'<path d="M430,232 Q458,240 466,256 L430,256 Z" fill="#2A2A2A"/></g>')
I["placar"] = (f'<rect x="36" y="120" width="440" height="260" rx="26" fill="url(#dark)" stroke="{INK}" stroke-width="12"/>'
               f'<rect x="70" y="160" width="150" height="180" rx="14" fill="#101010" stroke="#555" stroke-width="4"/><rect x="292" y="160" width="150" height="180" rx="14" fill="#101010" stroke="#555" stroke-width="4"/>'
               f'<text x="145" y="314" font-family="Anton" font-size="150" text-anchor="middle" fill="url(#red)">3</text><text x="367" y="314" font-family="Anton" font-size="150" text-anchor="middle" fill="#F4F1EA">0</text>'
               f'<circle cx="256" cy="226" r="9" fill="url(#gold)"/><circle cx="256" cy="276" r="9" fill="url(#gold)"/>'
               f'<rect x="120" y="378" width="18" height="90" fill="url(#steel)"/><rect x="374" y="378" width="18" height="90" fill="url(#steel)"/>')
I["chuteira"] = (f'<path d="M60,330 Q60,246 124,236 L250,196 Q304,186 324,240 L342,280 Q426,290 456,332 Q474,384 420,388 L92,388 Q60,388 60,330 Z" fill="url(#white)" stroke="{INK}" stroke-width="12"/>'
                 f'<path d="M250,196 Q304,186 324,240 L250,262 Z" fill="url(#red)"/>'
                 + "".join(f'<rect x="{x}" y="388" width="22" height="34" rx="6" fill="url(#gold)" stroke="{INK}" stroke-width="5"/>' for x in (100, 170, 300, 370, 420))
                 + "".join(f'<line x1="{150+k*30}" y1="{246-k*8}" x2="{170+k*30}" y2="{276-k*8}" stroke="{INK}" stroke-width="7"/>' for k in range(4)))
I["tecnico"] = (f'<path d="M150,470 L150,250 Q150,190 256,190 Q362,190 362,250 L362,470 Z" fill="url(#dark)" stroke="{INK}" stroke-width="10"/>'
                f'<path d="M226,192 L256,300 L286,192 Z" fill="url(#white)"/><path d="M248,206 L264,206 L270,320 L256,340 L242,320 Z" fill="url(#red)"/>'
                + head(256, 130, 50) + f'<rect x="352" y="250" width="110" height="140" rx="10" fill="url(#white)" stroke="{INK}" stroke-width="8"/>'
                + "".join(f'<line x1="372" y1="{y}" x2="442" y2="{y}" stroke="#555" stroke-width="6"/>' for y in (284, 312, 340)))

for n, body in I.items():
    open(f"{OUT}/svg/{n}.svg", "w").write(svg(body))
    subprocess.run(["rsvg-convert", "-w", "512", "-h", "512", f"{OUT}/svg/{n}.svg", "-o", f"{OUT}/png/{n}.png"], check=True)
print(len(I), "ícones")
