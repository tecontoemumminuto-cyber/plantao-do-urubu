"""Alinhamento texto x áudio sem ASR.
Divide o texto em trechos (na pontuação) e o áudio em blocos de fala (entre pausas)
e casa os dois por programação dinâmica, usando a contagem de sílabas como duração esperada.
Dentro de cada bloco, as palavras são distribuídas por sílaba."""
import re, json, subprocess, sys

AUDIO, TXT, OUT = sys.argv[1:4]
TEXT = open(TXT, encoding="utf-8").read()
SPOKEN = {"13": "treze", "1981": "mil novecentos e oitenta e um"}
try:
    from num2words import num2words
except ImportError:
    num2words = None

def falado(w):
    k = re.sub(r"[^\w]", "", w)
    if k in SPOKEN: return SPOKEN[k]
    if k.isdigit() and num2words: return num2words(int(k), lang="pt_BR")
    return w

def syl(w):
    w = falado(w).lower()
    return max(1, len(re.findall(r"[aeiouáéíóúâêôãõày]+", w)))

dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", AUDIO],
                           capture_output=True, text=True).stdout)
log = subprocess.run(["ffmpeg", "-hide_banner", "-i", AUDIO, "-af", "silencedetect=noise=-35dB:d=0.18", "-f", "null", "-"],
                     capture_output=True, text=True).stderr
sil, pend = [], 0.0
for kind, v in re.findall(r"silence_(start|end): ([\d.]+)", log):
    if kind == "start": pend = float(v)
    else: sil.append((pend, float(v))); pend = None
if pend is not None: sil.append((pend, dur))
# blocos de fala
segs, t = [], 0.0
for s, e in sil:
    if s - t > 0.08: segs.append((t, s))
    t = e
if dur - t > 0.08: segs.append((t, dur))

words = TEXT.split()
chunks, cur = [], []
for i, w in enumerate(words):
    cur.append(i)
    if re.search(r"[,.:;!?]$", w): chunks.append(cur); cur = []
if cur: chunks.append(cur)
csyl = [sum(syl(words[i]) for i in c) for c in chunks]
strong = [bool(re.search(r"[.:!?]$", words[c[-1]])) for c in chunks]

rate = sum(e - s for s, e in segs) / sum(csyl)
N, M = len(chunks), len(segs)
INF = float("inf")
dp = [[INF] * (M + 1) for _ in range(N + 1)]; bk = {}
dp[0][0] = 0
for i in range(N + 1):
    for j in range(M + 1):
        if dp[i][j] == INF: continue
        for a in range(1, 6):
            if i + a > N: break
            exp = sum(csyl[i:i + a]) * rate
            # pausa forte do texto sem pausa no áudio é penalizada
            pen = sum(0.35 for k in range(i, i + a - 1) if strong[k])
            for b in range(1, 6):
                if j + b > M: break
                real = segs[j + b - 1][1] - segs[j][0]
                gaps_inside = sum(segs[k + 1][0] - segs[k][1] for k in range(j, j + b - 1))
                c = ((real - gaps_inside - exp) / max(exp, 0.6)) ** 2 + pen + 0.15 * (b - 1)
                if dp[i][j] + c < dp[i + a][j + b]:
                    dp[i + a][j + b] = dp[i][j] + c; bk[(i + a, j + b)] = (i, j)
i, j = N, M; groups = []
while (i, j) != (0, 0):
    pi, pj = bk[(i, j)]; groups.append((pi, i, pj, j)); i, j = pi, pj
groups.reverse()

res = {}
for ci0, ci1, sj0, sj1 in groups:
    idxs = [w for c in chunks[ci0:ci1] for w in c]
    ss = segs[sj0:sj1]
    total = sum(e - s for s, e in ss)
    sy = [syl(words[k]) for k in idxs]; S = sum(sy)
    def real(x):
        for s, e in ss:
            if x <= e - s + 1e-9: return s + x
            x -= e - s
        return ss[-1][1]
    acc = 0
    for k, n in zip(idxs, sy):
        res[k] = (round(real(acc / S * total), 3), round(real((acc + n) / S * total), 3)); acc += n

sents, cur = [], []
for i, w in enumerate(words):
    cur.append(i)
    if re.search(r"[.:!?]$", w): sents.append(cur); cur = []
if cur: sents.append(cur)
data = {"duration": dur,
        "words": [{"w": w, "s": res[i][0], "e": res[i][1]} for i, w in enumerate(words)],
        "sentences": [{"text": " ".join(words[i] for i in s), "s": res[s[0]][0], "e": res[s[-1]][1],
                       "first": s[0], "last": s[-1]} for s in sents]}
json.dump(data, open(OUT, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(f"blocos de fala: {M}  trechos: {N}  ritmo: {1/rate:.2f} síl/s")
for k, s in enumerate(data["sentences"]):
    print(f'{k:2d} {s["s"]:6.2f}-{s["e"]:6.2f}  {s["text"]}')
