"""Roman-teleskopet v2 – stående 1080x1920, to versjoner.
python3 komp2.py reel|tiktok            -> roman_<v>.mp4
python3 komp2.py reel|tiktok 3,20,40    -> stillbilder (ny tid) i stills_<v>/
Alle tider i lista under er «gammel k-tid» og oversettes med kart_<v>.json (klipp + fart).
"""
import sys, os, math, subprocess, json, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter

VER = sys.argv[1]
W, H, FPS = 1080, 1920, 25
KART = json.load(open(f'opptak/kart_{VER}.json')); FART = KART['fart']; LEN = KART['lengde']
SRC = f'opptak/src_{VER}.mov'
V = '/home/claude/videoer/_verktoy/'
FONT = V + 'ArchitectsDaughter-Norsk.ttf'; MONT = V + 'Montserrat-Black.ttf'
GRONN = (110, 240, 74); GUL = (238, 228, 98)

def M(k, inn=False):
    """gammel k-tid -> ny tid. Ligger k i et kuttet hull: neste bits start (inn=True: None)."""
    for a, b, n in KART['kart']:
        if a - 1e-6 <= k <= b + 1e-6: return n + (k - a) / FART
        if k < a: return None if inn else n
    return None if inn else LEN
L = LEN + (0.15 if VER == 'tiktok' else 0.5)
N = int(round(L * FPS))

# ---------- bilder
IMG = {k: cv2.cvtColor(cv2.imread(k + '.jpg'), cv2.COLOR_BGR2RGB) for k in ['melkeveien', 'orion', 'carina', 'lmc', 'fornax', 'abell3128']}
def kb(img, p, z0, z1, c0, c1, mork=1.0):
    h, w = img.shape[:2]; s0 = max(W / w, H / h); z = z0 + (z1 - z0) * p; s = s0 * z
    cx = (c0[0] + (c1[0] - c0[0]) * p) * w; cy = (c0[1] + (c1[1] - c0[1]) * p) * h
    cx = min(max(cx, W / 2 / s), w - W / 2 / s); cy = min(max(cy, H / 2 / s), h - H / 2 / s)
    Mx = np.float32([[s, 0, W / 2 - s * cx], [0, s, H / 2 - s * cy]])
    o = cv2.warpAffine(img, Mx, (W, H), flags=cv2.INTER_AREA if s < 1 else cv2.INTER_LINEAR)
    return o if mork == 1 else cv2.convertScaleAbs(o, alpha=mork)

class Vid:
    def __init__(s, f): s.f = f; s.cap = cv2.VideoCapture(f); s.n = -1; s.last = None
    def frame(s, k):
        if k < s.n: s.cap = cv2.VideoCapture(s.f); s.n = -1
        while s.n < k:
            ok, fr = s.cap.read(); s.n += 1
            if ok: s.last = cv2.cvtColor(fr, cv2.COLOR_BGR2RGB)
        return s.last
TEL = {1: Vid('tel1.mp4'), 2: Vid('tel2.mp4')}
def legg_rgb(dst, rgb, a, x, y):
    h, w = rgb.shape[:2]; x0, y0 = max(0, x), max(0, y); x1, y1 = min(W, x + w), min(H, y + h)
    if x1 <= x0 or y1 <= y0: return
    s = rgb[y0 - y:y1 - y, x0 - x:x1 - x].astype(np.float32); aa = a[y0 - y:y1 - y, x0 - x:x1 - x, None]
    r = dst[y0:y1, x0:x1].astype(np.float32); dst[y0:y1, x0:x1] = (r * (1 - aa) + s * aa).astype(np.uint8)
def legg(dst, rgba, x, y, alfa=1.0): legg_rgb(dst, rgba[..., :3], rgba[..., 3].astype(np.float32) / 255 * alfa, x, y)
def tele(dst, nr, lt, cy, bredde):
    fr = TEL[nr].frame(int(lt * FPS)); h, w = fr.shape[:2]; s = bredde / w
    fr = cv2.resize(fr, (int(w * s), int(h * s)), interpolation=cv2.INTER_AREA)
    a = cv2.GaussianBlur(np.clip((fr.max(2).astype(np.float32) - 6) / 18, 0, 1), (0, 0), 0.8)
    legg_rgb(dst, fr, a, (W - fr.shape[1]) // 2, int(cy - fr.shape[0] / 2))

# ---------- Ben
BSK = 1.5; BCX = 560
def ben_lag(fr):
    f = fr[:, 20:].astype(np.int16); g = f[..., 1] - np.maximum(f[..., 0], f[..., 2])
    a = np.clip((70 - g) / 40, 0, 1).astype(np.float32); a = cv2.GaussianBlur(cv2.erode(a, np.ones((3, 3), np.uint8)), (0, 0), 0.8)
    mx = np.maximum(f[..., 0], f[..., 2]); f[..., 1] = np.minimum(f[..., 1], mx + 8)
    return np.clip(f, 0, 255).astype(np.uint8), a
def ben_paa(out, rgb, a, sk, dx=0, dy=0, rot=0, alfa=1.0):
    w, h = int(rgb.shape[1] * sk), int(rgb.shape[0] * sk)
    if w < 4: return
    r = cv2.resize(rgb, (w, h), interpolation=cv2.INTER_LANCZOS4 if sk > 1 else cv2.INTER_AREA); aa = cv2.resize(a, (w, h))
    if sk > 1: bl = cv2.GaussianBlur(r, (0, 0), 1.2); r = cv2.addWeighted(r, 1.35, bl, -0.35, 0)
    x, y = int(540 - BCX * sk + dx), int(H - h + dy)
    if rot:
        Mr = cv2.getRotationMatrix2D((BCX * sk, h * 0.5), rot, 1.0)
        r = cv2.warpAffine(r, Mr, (w, h)); aa = cv2.warpAffine(aa, Mr, (w, h))
    legg_rgb(out, r, aa * alfa, x, y)

# ---------- solbriller (YuNet finner øynene)
DET = cv2.FaceDetectorYN.create('yunet.onnx', '', (1280, 720), 0.6)
def lag_briller():
    S2 = 1000; im = Image.new('RGBA', (S2, 300), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for cx in (270, 730):
        d.rounded_rectangle((cx - 210, 40, cx + 210, 250), radius=90, fill=(12, 12, 16, 255), outline=(30, 30, 34, 255), width=10)
        d.polygon([(cx - 150, 70), (cx - 90, 70), (cx - 170, 190), (cx - 190, 150)], fill=(255, 255, 255, 70))
    d.rectangle((470, 80, 530, 110), fill=(20, 20, 24, 255))
    d.line([(60, 90), (0, 70)], fill=(20, 20, 24, 255), width=18); d.line([(940, 90), (1000, 70)], fill=(20, 20, 24, 255), width=18)
    return np.asarray(im)
BRILLER = lag_briller(); _oy = None
def briller(fr, k_rel):
    global _oy
    _, f = DET.detect(cv2.cvtColor(fr, cv2.COLOR_RGB2BGR))
    if f is not None:
        e = np.array(f[0][4:8], np.float32)
        _oy = e if _oy is None else 0.6 * _oy + 0.4 * e
    if _oy is None: return fr
    (x1, y1, x2, y2) = _oy; d = math.hypot(x2 - x1, y2 - y1); ang = math.degrees(math.atan2(y2 - y1, x2 - x1))
    s = d * 2.25 / BRILLER.shape[1]; g = cv2.resize(BRILLER, (int(BRILLER.shape[1] * s), int(BRILLER.shape[0] * s)))
    Mr = cv2.getRotationMatrix2D((g.shape[1] / 2, g.shape[0] / 2), -ang, 1.0); g = cv2.warpAffine(g, Mr, (g.shape[1], g.shape[0]))
    fall = max(0.0, 1 - k_rel / 0.35) ** 2 * 260                       # faller ned på plass
    cx, cy = (x1 + x2) / 2, (y1 + y2) / 2 + d * 0.05 - fall
    o = fr.copy(); a = g[..., 3].astype(np.float32) / 255; x0, y0 = int(cx - g.shape[1] / 2), int(cy - g.shape[0] / 2)
    hh, ww = g.shape[:2]; X0, Y0 = max(0, x0), max(0, y0); X1, Y1 = min(1280, x0 + ww), min(720, y0 + hh)
    if X1 > X0 and Y1 > Y0:
        aa = a[Y0 - y0:Y1 - y0, X0 - x0:X1 - x0, None]; src = g[Y0 - y0:Y1 - y0, X0 - x0:X1 - x0, :3]
        o[Y0:Y1, X0:X1] = (o[Y0:Y1, X0:X1] * (1 - aa) + src * aa).astype(np.uint8)
    return o

# ---------- tekst
def tekst(t, size=86, farge=(255, 255, 255), font=FONT, maxw=960, strek=7):
    f = ImageFont.truetype(font, size); linjer = []; cur = ''
    for w_ in t.split():
        p = (cur + ' ' + w_).strip()
        if f.getlength(p) > maxw and cur: linjer.append(cur); cur = w_
        else: cur = p
    linjer.append(cur); lh = int(size * 1.22)
    im = Image.new('RGBA', (W, lh * len(linjer) + 30), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for i, l in enumerate(linjer):
        d.text(((W - f.getlength(l)) / 2, 12 + i * lh), l, font=f, fill=farge + (255,), stroke_width=strek, stroke_fill=(0, 0, 0, 255))
    return np.asarray(im)
def tittel(t, size=84):
    im = Image.fromarray(tekst(t, size, (255, 255, 255), MONT, 980, 8))
    glod = im.split()[3].filter(ImageFilter.GaussianBlur(14)); g = Image.new('RGBA', im.size, GRONN + (0,)); g.putalpha(glod.point(lambda v: int(v * 0.55)))
    return np.asarray(Image.alpha_composite(g, im))

SEG = [(0.88, 3.22, 'Visste du at det finnes liv på andre planeter?'), (3.64, 4.00, 'Nei, ikke jeg heller.'), (4.58, 5.10, 'Kanskje ikke?'),
       (5.54, 6.30, 'Eller kanskje det gjør det?'), (6.80, 10.84, 'Det er jo et av de store spørsmålene i kosmologien for tida.'),
       (11.52, 16.26, 'Og for å finne ut av det, må vi i hvert fall finne andre planeter.'),
       (16.76, 23.06, 'Og det har vi fått bedre mulighet til enn noen gang, ved hjelp av NASA sitt nye leketøy:'),
       (23.36, 26.88, 'romteleskopet Nancy Grace Roman,'), (27.36, 31.86, 'som nå henger 1.5 millioner kilometer over oss.'),
       (32.68, 35.92, 'Og forrige uke kom de første bildene.'), (36.64, 39.74, 'Speilet er omtrent like stort som Hubble sitt,'),
       (40.14, 41.56, 'og var et av to som'), (42.62, 45.78, 'spionbyrået i USA bare ga bort.'),
       (46.44, 50.24, '«Hello there, we don\'t really need our mirrors. Do you guys want them at NASA?»'),
       (50.72, 56.32, 'Men Roman ser likevel 100 ganger større del av himmelen enn Hubble.'),
       (56.54, 62.82, 'Et av de første bildene er nettopp 300 millioner stjerner i midten av Melkeveien.'),
       (63.26, 69.98, 'Og når det ser så mange stjerner på en gang, kan det finne tusener på tusener av nye planeter.'),
       (70.52, 74.80, 'Også planeter uten sol, som bare driver alene der ute i verdensrommet.'), (75.16, 75.62, 'Spennende!'),
       (76.30, 77.88, 'Så: finnes det liv der ute?'), (78.30, 79.10, 'Ingen vet ennå.'),
       (79.46, 83.90, 'Men aldri har vi hatt et bedre leketøy til å finne ut av det.')]
BITER = []
for a, b, s in SEG:
    na, nb = M(a, True), M(b, True)
    if na is None: continue
    if nb is None: nb = M(b)
    grp = []; cur = []
    for w_ in s.split():
        cur.append(w_)
        if len(cur) == 3 or w_[-1] in ',.?!:»': grp.append(' '.join(cur)); cur = []
    if cur: grp.append(' '.join(cur))
    tot = sum(len(g) + 3 for g in grp); t = na
    for g in grp:
        d = (nb - na) * (len(g) + 3) / tot; BITER.append((t, t + d, g)); t += d
BIT_IMG = {}
def teksting(dst, t):
    for i, (a, b, g) in enumerate(BITER):
        nxt = BITER[i + 1][0] if i + 1 < len(BITER) else b + 0.3
        if a <= t < min(nxt, b + 0.35):
            if g not in BIT_IMG: BIT_IMG[g] = tekst(g)
            im = BIT_IMG[g]; legg(dst, im, 0, 1560 - im.shape[0] // 2); return

# ---------- planeter
def planet(r, farge, rim=False):
    S2 = r * 2 + 40; im = np.zeros((S2, S2, 4), np.float32); yy, xx = np.mgrid[:S2, :S2] - S2 / 2
    d = np.sqrt(xx ** 2 + yy ** 2) / r
    lys = np.clip(1 - ((xx + r * 0.45) ** 2 + (yy + r * 0.45) ** 2) / (2.2 * r * r), 0.12, 1)
    if rim: lys = np.clip(((d - 0.82) / 0.18), 0, 1) ** 2 * np.clip((xx - yy) / (1.4 * r), 0, 1) * 0.9 + 0.05
    for c in range(3): im[..., c] = farge[c] * lys
    im[..., 3] = np.clip((1 - d) * r / 1.2, 0, 1) * 255; return im.astype(np.uint8)
FARGER = [(220, 150, 90), (120, 170, 230), (200, 200, 180), (230, 110, 80), (150, 210, 160), (240, 200, 120), (170, 140, 220), (110, 200, 230)]
POS = [(170, 470), (420, 420), (720, 450), (930, 560), (290, 680), (610, 640), (880, 760), (150, 800)]
PL = [planet(22 + (i * 7) % 26, FARGER[i]) for i in range(8)]
LONE = planet(80, (120, 170, 235))
_g = cv2.GaussianBlur(LONE[..., 3].astype(np.float32), (0, 0), 9); LONE = LONE.copy(); LONE[..., 3] = np.maximum(LONE[..., 3], (_g * 0.55).astype(np.uint8))
def pop(dst, spr, cx, cy, t, t0, alfa=1.0, skala=1.0):
    q = (t - t0) / 0.3; s = 1.0 if q >= 1 else (0.3 + 0.95 * q if q < 0.8 else 1.06 - 0.3 * (q - 0.8)); s *= skala
    w = max(2, int(spr.shape[1] * s)); h = max(2, int(spr.shape[0] * s))
    legg(dst, cv2.resize(spr, (w, h)), int(cx - w / 2), int(cy - h / 2), alfa)

# ---------- scener (gammel k-tid -> ny tid)
SC0 = [(0.6, 'orion'), (6.5, 'carina'), (16.5, 'lmc'), (23.2, 'TEL1'), (32.4, 'MONT'), (36.3, 'TEL2'), (45.96, 'MORK'),
       (50.62, 'MELK'), (63.04, 'PLAN'), (76.0, 'orion2')]
SC = []
for k, n in SC0:
    t = M(k)
    if SC and abs(SC[-1][0] - t) < 0.05: SC[-1] = (t, n)
    else: SC.append((t, n))
SC = [s for i, s in enumerate(SC) if i + 1 == len(SC) or SC[i + 1][0] - s[0] > 0.05]
BEN_PAA = {'orion', 'carina', 'lmc', 'TEL2', 'MORK', 'PLAN', 'orion2'}
TIT0 = [(0.95, 6.5, 'Finnes det liv på andre planeter?', 300), (23.36, 32.4, 'Nancy Grace Roman Space Telescope', 300),
        (32.68, 36.3, 'De første bildene', 300), (38.4, 41.56, 'Speil: 2.4 m – som Hubble', 270), (42.7, 45.96, 'Gave fra et spionbyrå', 270),
        (51.3, 56.5, '100 × Hubbles synsfelt', 300), (56.6, 63.0, '300 millioner stjerner', 300),
        (66.6, 70.2, 'Tusener av nye planeter', 280), (70.6, 75.1, 'Planeter uten sol', 280), (76.9, 84.3, 'Finnes det liv der ute?', 300)]
if VER == 'tiktok': TIT0[0] = (0.6, 16.4, 'Finnes det liv på andre planeter?', 300)
TITLER = []
for a, b, t, y in TIT0:
    na = M(a, True)
    if na is None: na = M(a)
    nb = M(b) if M(b, True) is None else M(b, True)
    if nb - na > 0.4: TITLER.append((na, nb, t, y))
TIMG = {}
def sc_at(t):
    i = 0
    for j, s in enumerate(SC):
        if s[0] <= t: i = j
    return i
def scene_bg(name, t, t0, t1):
    p = (t - t0) / max(0.1, t1 - t0); lt = t - t0
    if name == 'orion': return kb(IMG['orion'], p, 1.25, 1.45, (0.55, 0.45), (0.52, 0.42))
    if name == 'orion2': return kb(IMG['orion'], p, 1.5, 1.3, (0.5, 0.4), (0.52, 0.45))
    if name == 'carina': return kb(IMG['carina'], p, 1.3, 1.5, (0.45, 0.5), (0.5, 0.45))
    if name == 'lmc': return kb(IMG['lmc'], p, 1.4, 1.6, (0.5, 0.5), (0.45, 0.5))
    if name in ('TEL1', 'TEL2', 'MORK'):
        b = kb(IMG['abell3128'], p, 1.6, 1.75, (0.45, 0.45), (0.47, 0.47), 0.75)
        if name == 'TEL1': tele(b, 1, lt * 1.05, 900, 1500)
        if name == 'TEL2': tele(b, 2, min(9.0, lt * 1.05), 600, 1100)
        return b
    if name == 'MONT':
        seq = ['carina', 'lmc', 'fornax', 'abell3128', 'orion', 'melkeveien']; i = min(5, int(lt / 0.55))
        q = (lt - i * 0.55) / 0.55; return kb(IMG[seq[i]], q, 1.45, 1.55, (0.5, 0.5), (0.5, 0.5))
    if name == 'MELK': return kb(IMG['melkeveien'], p ** 0.8, 1.0, 3.2, (0.5, 0.5), (0.47, 0.52))
    if name == 'PLAN': return kb(IMG['fornax'], p, 1.3, 1.45, (0.35, 0.5), (0.38, 0.5), 0.8)
    return np.zeros((H, W, 3), np.uint8)

# Bens bevegelser ved sceneskift: ut = flyr opp og bort mens han snurrer; inn = spretter opp nedenfra
UT, INN = 0.45, 0.5
LYD = []          # (ny tid, fil, volum)
for i in range(1, len(SC)):
    a, b = SC[i - 1][1] in BEN_PAA, SC[i][1] in BEN_PAA
    if a and not b: LYD.append((SC[i][0], 'svisj.wav', 0.5))
    if b and not a: LYD.append((SC[i][0] + 0.25, 'boing.wav', 0.35))
def ben_bev(t):
    """-> (skala-faktor, dx, dy, rot, alfa) eller None"""
    i = sc_at(t); t0 = SC[i][0]; paa = SC[i][1] in BEN_PAA
    prev = SC[i - 1][1] in BEN_PAA if i > 0 else paa
    if paa and (i == 0 or prev): return (1, 0, 0, 0, 1)
    if paa and not prev:
        q = (t - t0) / INN
        if q >= 1: return (1, 0, 0, 0, 1)
        e = 1 - (1 - q) ** 3; over = math.sin(q * math.pi) * 0.06
        return (1 + over, 0, (1 - e) * 1300, 0, 1)
    if not paa and prev:
        q = (t - t0) / UT
        if q >= 1: return None
        e = q * q
        return (1 - 0.92 * e, 620 * e, -1350 * e, -35 * e, 1)
    return None

LOGO = None
def logo():
    global LOGO
    if LOGO is None:
        im = Image.open(V + 'ben/ben-neon-transparent-1920.png').convert('RGBA'); im = im.crop(im.getbbox())
        h = 78; LOGO = np.asarray(im.resize((int(im.width * h / im.height), h), Image.LANCZOS))
    return LOGO
KRED = None


def K(t):
    """ny tid -> gammel k-tid (None i et kutt)"""
    for a, b, n in KART['kart']:
        if n - 1e-6 <= t <= n + (b - a) / FART + 1e-6: return a + (t - n) * FART
    return None
# fingertuppen (src-piksler) målt i opptaket -> ut-piksler: x' = 1.5x - 330, y' = 840 + 1.5y; planeten litt over tuppen
def _u(x, y, s): return (1.5 * x - 330, 840 + 1.5 * y - 75 * s, s)
PBANE = [(70.6, 1180, 600, 1.0), (71.4, 760, 560, 1.0), (72.2, 260, 860, 0.9), (72.9, *_u(310, 420, 0.55)[:2], 0.55),
         (73.2, *_u(380, 430, 0.55)[:2], 0.55), (73.5, *_u(496, 430, 0.55)[:2], 0.55), (73.8, *_u(596, 440, 0.55)[:2], 0.55),
         (74.1, *_u(690, 410, 0.55)[:2], 0.55), (74.5, 840, 1250, 0.75), (75.5, 1250, 900, 1.0)]
def bane(k):
    P = PBANE
    for i in range(len(P) - 1):
        if P[i][0] <= k <= P[i + 1][0]: break
    u = (k - P[i][0]) / (P[i + 1][0] - P[i][0])
    p0 = P[max(0, i - 1)]; p1 = P[i]; p2 = P[i + 1]; p3 = P[min(len(P) - 1, i + 2)]
    def cr(a, b, c, d): return 0.5 * (2 * b + (-a + c) * u + (2 * a - 5 * b + 4 * c - d) * u * u + (-a + 3 * b - 3 * c + d) * u ** 3)
    return tuple(cr(p0[j], p1[j], p2[j], p3[j]) for j in (1, 2, 3))

T_HOPP = M(81.28); T_PL = M(66.7); T_LONE = M(70.6); T_MORK = M(45.96); T_SLUTT = LEN
def komponer(t, fr):
    global KRED
    i = sc_at(t); name, t0 = SC[i][1], SC[i][0]; t1 = SC[i + 1][0] if i + 1 < len(SC) else L
    out = scene_bg(name, t, t0, t1).copy()
    if i > 0 and t - t0 < 0.25 and name != 'MONT':
        pv = scene_bg(SC[i - 1][1], t, SC[i - 1][0], t0); q = (t - t0) / 0.25; out = cv2.addWeighted(pv, 1 - q, out, q, 0)
    if name == 'PLAN':
        for j in range(8):
            tj = T_PL + j * 0.14
            if tj <= t < T_LONE: pop(out, PL[j], *POS[j], t, tj, min(1, (T_LONE - t) / 0.3))
    bev = ben_bev(t)
    if bev is not None and fr is not None:
        f = fr
        if name == 'MORK': f = briller(fr, t - T_MORK)
        rgb, a = ben_lag(f); sk, dx, dy, rot, al = bev
        if name == 'MORK': sk *= 1 + 0.12 * min(1, max(0, (t - T_MORK) / 0.5))
        if name == 'orion2' and t >= T_HOPP: sk *= 1.07          # hoppkutt skjules med litt innzoom
        ben_paa(out, rgb, a, BSK * sk, dx, dy, rot, al)
    if name == 'PLAN':                          # planeten suser inn, lander på fingeren, følger den og driver bort
        k = K(t)
        if k is not None and PBANE[0][0] <= k <= PBANE[-1][0]:
            x, y, s = bane(k)
            pop(out, LONE, x, y, 99, 0, min(1, (k - PBANE[0][0]) / 0.3, (PBANE[-1][0] - k) / 0.3), s)
    for a0, a1, tx, y in TITLER:
        if a0 <= t < a1:
            if tx not in TIMG: TIMG[tx] = tittel(tx)
            im = TIMG[tx]; legg(out, im, 0, y - im.shape[0] // 2, min(1, (t - a0) / 0.25, (a1 - t) / 0.25))
    teksting(out, t)
    legg(out, logo(), 44, 120)
    if VER == 'reel' and t > T_SLUTT - 3.0:
        if KRED is None: KRED = tekst('Bilder: NASA, STScI, Caltech/IPAC', 40, (210, 210, 210), strek=4)
        legg(out, KRED, 0, 1760, min(1, (t - T_SLUTT + 3.0) / 0.3))
    if VER == 'reel' and t > L - 0.45: out = cv2.convertScaleAbs(out, alpha=max(0, (L - t) / 0.45))
    return out

if __name__ == '__main__':
    if len(sys.argv) > 2:
        os.makedirs(f'stills_{VER}', exist_ok=True)
        for ts in sys.argv[2].split(','):
            t = float(ts); k = min(t, LEN - 0.05)
            # for briller trengs glatting: kjør detektoren noen bilder før
            r = subprocess.run(['ffmpeg', '-v', 'error', '-ss', f'{k:.3f}', '-i', SRC, '-frames:v', '1', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True).stdout
            fr = np.frombuffer(r, np.uint8).reshape(720, 1280, 3)
            cv2.imwrite(f'stills_{VER}/{t:06.2f}.jpg', cv2.cvtColor(komponer(t, fr), cv2.COLOR_RGB2BGR), [cv2.IMWRITE_JPEG_QUALITY, 90])
        sys.exit()
    src = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', SRC, '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
    inn = ['-i', SRC]; fl = [f'[1:a]highpass=f=80,loudnorm=I=-14:TP=-1.5,aresample=48000[v]']; mix = ['[v]']
    alle = LYD + [(T_PL, 'pop.wav', 0.3), (T_MORK + 0.3, 'smokk.wav', 0.45)]
    for j, (tt, fil, vol) in enumerate(alle):
        inn += ['-i', V + 'lyd/' + fil]
        fl.append(f'[{j + 2}:a]aresample=48000,volume={vol},adelay={int(tt * 1000)}|{int(tt * 1000)}[e{j}]'); mix.append(f'[e{j}]')
    fl.append(''.join(mix) + f'amix=inputs={len(mix)}:normalize=0:duration=longest,atrim=0:{L:.3f}[a]')
    ut = f'roman_{VER}.mp4'
    enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-'] + inn +
                           ['-filter_complex', ';'.join(fl), '-map', '0:v', '-map', '[a]', '-c:v', 'libx264', '-crf', '17', '-maxrate', '16M', '-bufsize', '32M',
                            '-preset', 'slow', '-profile:v', 'high', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '256k', '-movflags', '+faststart', '-t', f'{L:.2f}', ut],
                           stdin=subprocess.PIPE)
    fr = None; nmax = int(LEN * FPS)
    for n in range(N):
        if n < nmax:
            b = src.stdout.read(1280 * 720 * 3)
            if len(b) == 1280 * 720 * 3: fr = np.frombuffer(b, np.uint8).reshape(720, 1280, 3)
        enc.stdin.write(np.ascontiguousarray(komponer(n / FPS, fr)).tobytes())
        if n % 250 == 0: print(f'{n / FPS:.0f}s', flush=True)
    enc.stdin.close(); enc.wait(); print('ferdig', ut)
