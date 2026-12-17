"""Hvorfor er det mørkt om natta? (Olbers) – stående 1080x1920.
python3 komp.py reel|tiktok            -> olbers_<v>.mp4
python3 komp.py reel|tiktok 3,20,40    -> stillbilder i stills_<v>/
Tider under er ny tid i src_<v>.mov (allerede speedet 1.12x).
"""
import sys, os, math, subprocess, json, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter

VER = sys.argv[1]
W, H, FPS = 1080, 1920, 25
KART = json.load(open(f'kart_{VER}.json')); LEN = KART['lengde']
SRC = f'src_{VER}.mov'
V = '/home/claude/videoer/_verktoy/'
FONT = V + 'ArchitectsDaughter-Norsk.ttf'; MONT = V + 'Montserrat-Black.ttf'
GRONN = (110, 240, 74); GUL = (238, 228, 98); ORANSJ = (241, 156, 44); TURK = (86, 215, 184)
HALE = 2.6                                   # Ben flyr ut, Poe-tekst, ton til svart
L = LEN + HALE
N = int(round(L * FPS))
KV1 = json.load(open(f'kart_{VER}_v1.json'))['kart']
def _agg(kk):
    d = {}
    for k in kk:
        a, b = d.get(k['navn'], (1e9, -1e9)); d[k['navn']] = (min(a, k['start']), max(b, k['slutt']))
    return d
P = _agg(KV1)
OFF = P['svar1'][0]                          # svar-delen er lik i begge versjoner
def S(t): return OFF + t                     # tid relativt til svar1

# ---------- hendelser (ny tid)
if VER == 'reel':
    E = dict(fyll0=12.35, fyll1=19.0, hvit0=19.15, hvit1=22.6, mork=23.63, hvorfor=25.43,
             kepler=P['kepler'][0], ball=34.2, tarslutt=36.3, olbers=P['olbers1'][0], uendelig=43.59,
             stov=46.83, holder=50.07, glod0=53.0, glod1=58.6, navn=P['navn'][0])
else:
    E = dict(fyll0=6.95, fyll1=15.4, hvit0=17.39, hvit1=20.45, mork=20.91, hvorfor=20.91, navn=P['navn'][0])
E.update(tid=S(1.0), storr=S(2.3), sjekk=S(4.9), alder=P['svar2'][0] + 0.1, lys=P['svar3'][0] + 0.2, derfor=P['svar3'][0] + 4.3)
def _ny(t):
    for k in KV1:
        if k['start'] - 1e-6 <= t <= k['slutt'] + 1e-6:
            kil, s = k['kilde'], k['fra'] + (t - k['start']) * 1.12; break
    else: return t
    kand = [b for b in KART['kart'] if b['kilde'] == kil and b['navn'] == k['navn']]
    for b in kand:
        if b['fra'] - 1e-6 <= s <= b['til'] + 1e-6: return b['start'] + (s - b['fra']) / 1.12
    etter = [b for b in kand if b['fra'] > s]
    return min(etter, key=lambda b: b['fra'])['start'] if etter else max(kand, key=lambda b: b['til'])['slutt']
E = {k: _ny(v) for k, v in E.items()}
P = _agg(KART['kart']); OFF = P['svar1'][0]

# ---------- stjernehimmel
rng = np.random.default_rng(7)
def stjerner(n, seed, maxr=2.2, lys=1.0):
    r = np.random.default_rng(seed); im = np.zeros((H, W, 3), np.float32)
    xs = r.uniform(0, W, n); ys = r.uniform(0, H, n); b = r.power(3, n) * lys
    for x, y, v in zip(xs, ys, b):
        c = (1.0, 0.95 + 0.05 * r.random(), 0.85 + 0.15 * r.random())
        cv2.circle(im, (int(x * 4), int(y * 4)), max(1, int(4 * maxr * v)), tuple(255 * v * cc for cc in c), -1, cv2.LINE_AA, 2)
    im = cv2.GaussianBlur(im, (0, 0), 0.7); return im, (xs, ys, b)
BAK = np.zeros((H, W, 3), np.float32)
yy = np.linspace(0, 1, H)[:, None]
BAK[..., 0] = 6 + 10 * yy; BAK[..., 1] = 8 + 12 * yy; BAK[..., 2] = 18 + 22 * yy
S0, S0pos = stjerner(420, 1)
TETT = [stjerner(n, s, 1.6, 0.9)[0] for n, s in [(1500, 2), (5000, 3), (16000, 4)]]
HIMMEL = np.clip(BAK + S0, 0, 255)
def himmel_fylt(f):
    """f 0..1: flere og flere stjerner"""
    im = HIMMEL.copy()
    for i, T in enumerate(TETT):
        a = np.clip(f * 3 - i, 0, 1)
        if a > 0: im += T * a
    return im
HVIT = np.full((H, W, 3), (255, 246, 222), np.float32)

# ---------- støv
def lag_stov(seed):
    r = np.random.default_rng(seed); m = np.zeros((H // 4, W // 4), np.float32)
    for _ in range(46):
        cv2.circle(m, (int(r.uniform(0, W // 4)), int(r.uniform(0, H // 4 * 0.62))), int(r.uniform(12, 50)), float(r.uniform(0.4, 1.0)), -1)
    m = cv2.GaussianBlur(m, (0, 0), 12); m = cv2.resize(m, (W, H)); return np.clip(m * 1.4, 0, 1)
STOV = lag_stov(5)

# ---------- Kepler-ball
def lag_ball():
    im = np.zeros((H, W, 3), np.float32); r = np.random.default_rng(11)
    cx, cy, R = 540, 560, 330
    for _ in range(900):
        a = r.uniform(0, 2 * math.pi); d = R * math.sqrt(r.random()) ** 0.8
        x, y = cx + d * math.cos(a), cy + d * math.sin(a) * 0.9; v = r.power(2.5)
        cv2.circle(im, (int(x * 4), int(y * 4)), max(1, int(8 * v)), (255 * v, 245 * v, 225 * v), -1, cv2.LINE_AA, 2)
    im = cv2.GaussianBlur(im, (0, 0), 0.8)
    cv2.ellipse(im, (cx, cy), (R + 20, int(R * 0.9) + 20), 0, 0, 360, (90, 120, 150), 2, cv2.LINE_AA)
    return im
BALL = lag_ball()

# ---------- Ben
CX0, CX1 = 80, 1115; BCX = 580 - CX0; BSK = 1.5
def ben_lag(fr, speil=False):
    f = fr[:, CX0:CX1].astype(np.int16)
    if speil: f = f[:, ::-1]
    g = f[..., 1] - np.maximum(f[..., 0], f[..., 2])
    a = np.clip((50 - g) / 35, 0, 1).astype(np.float32); a = cv2.GaussianBlur(cv2.erode(a, np.ones((3, 3), np.uint8)), (0, 0), 0.8)
    mx = (f[..., 0] + f[..., 2]) // 2; f[..., 1] = np.minimum(f[..., 1], mx + 4)
    a = cv2.erode(a, np.ones((3, 3), np.uint8)); a = cv2.GaussianBlur(a, (0, 0), 0.7)
    return np.clip(f, 0, 255).astype(np.uint8), a
def legg_rgb(dst, rgb, a, x, y):
    h, w = rgb.shape[:2]; x0, y0 = max(0, x), max(0, y); x1, y1 = min(W, x + w), min(H, y + h)
    if x1 <= x0 or y1 <= y0: return
    s = rgb[y0 - y:y1 - y, x0 - x:x1 - x].astype(np.float32); aa = a[y0 - y:y1 - y, x0 - x:x1 - x, None]
    r = dst[y0:y1, x0:x1].astype(np.float32); dst[y0:y1, x0:x1] = (r * (1 - aa) + s * aa).astype(np.uint8)
def legg(dst, rgba, x, y, alfa=1.0): legg_rgb(dst, rgba[..., :3], rgba[..., 3].astype(np.float32) / 255 * alfa, x, y)
def ben_paa(out, rgb, a, sk, dx=0, dy=0, rot=0, speil=False):
    w, h = int(rgb.shape[1] * sk), int(rgb.shape[0] * sk)
    if w < 4: return
    r = cv2.resize(rgb, (w, h), interpolation=cv2.INTER_LANCZOS4); aa = cv2.resize(a, (w, h))
    bl = cv2.GaussianBlur(r, (0, 0), 1.2); r = cv2.addWeighted(r, 1.35, bl, -0.35, 0)
    bc = (rgb.shape[1] - BCX) if speil else BCX
    x, y = int(540 - bc * sk + dx), int(H - h + dy)
    if rot:
        Mr = cv2.getRotationMatrix2D((bc * sk, h * 0.5), rot, 1.0); r = cv2.warpAffine(r, Mr, (w, h)); aa = cv2.warpAffine(aa, Mr, (w, h))
    legg_rgb(out, r, aa, x, y)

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
        d.text(((W - f.getlength(l)) / 2, 12 + i * lh), l, font=f, fill=tuple(farge) + (255,), stroke_width=strek, stroke_fill=(0, 0, 0, 255))
    return np.asarray(im)
def tittel(t, size=84, glod=GRONN, farge=(255, 255, 255)):
    im = Image.fromarray(tekst(t, size, farge, MONT, 980, 8))
    g0 = im.split()[3].filter(ImageFilter.GaussianBlur(14)); g = Image.new('RGBA', im.size, glod + (0,)); g.putalpha(g0.point(lambda v: int(v * 0.55)))
    return np.asarray(Image.alpha_composite(g, im))
def boks(t, farge):
    f = ImageFont.truetype(MONT, 58); w = int(f.getlength(t)) + 80
    im = Image.new('RGBA', (w + 20, 140), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((10, 10, w + 10, 130), 28, fill=(10, 14, 20, 220), outline=farge + (255,), width=6)
    d.text((50, 34), t, font=f, fill=(255, 255, 255, 255)); return np.asarray(im)
TIMG = {}
def vis(out, key, lag, y, a0, a1, x=None, fade=0.25):
    t = vis.t
    if not (a0 <= t < a1): return
    if key not in TIMG: TIMG[key] = lag()
    im = TIMG[key]; xx = (W - im.shape[1]) // 2 if x is None else x
    legg(out, im, xx, int(y - im.shape[0] // 2), min(1, (t - a0) / fade, (a1 - t) / fade))
def popp(out, key, lag, cx, cy, t0, a1=1e9):
    t = vis.t
    if not (t0 <= t < a1): return
    if key not in TIMG: TIMG[key] = lag()
    q = (t - t0) / 0.3; s = 1.0 if q >= 1 else (0.3 + 0.95 * q if q < 0.8 else 1.06 - 0.3 * (q - 0.8))
    im = TIMG[key]; w = max(2, int(im.shape[1] * s)); h = max(2, int(im.shape[0] * s))
    legg(out, cv2.resize(im, (w, h)), int(cx - w / 2), int(cy - h / 2), min(1, (a1 - t) / 0.25))

# ---------- teksting: ord fordeles på talebitene (energi) innenfor hver bit
TXT = {
    'spm0': 'Hvorfor er egentlig nattehimmelen mørk?',
    'spm': '',
    'sur': 'Hva er det for et spørsmål da? Det er fordi sola ikke har stått opp om natta, vel?',
    'krok': 'Hvorfor er det egentlig mørkt om natta?',
    'krok2': 'Svaret er at universet har en begynnelse.',
    'navn': 'Dette kalles Olbers\' paradoks, og har vært et problem lenge.',
    'kepler': 'Allerede i 1610 brukte den viktige astronomen Johannes Kepler den mørke nattehimmelen som bevis på at stjernehimmelen må ta slutt et sted.',
    'olbers1': 'Olbers derimot, som paradokset er oppkalt etter, mente det motsatte. Neida, universet er uendelig stort.',
    'olbers2': 'Men noe underveis sluker lyset. Men det holder faktisk ikke som forklaring.',
    'stov': 'For i et evig univers vil støvet som sluker lyset, selv bli varmt og begynne å lyse.',
    'svar1': 'Så enten er universet begrenset i tid eller i størrelse. Og i dag vet vi at det er begrenset i tid.',
    'svar2': 'Universet vi ser, er 13.8 milliarder år gammelt,',
    'svar3': 'og lyset fra de fjerneste stjernene har derfor ikke hatt tid til å nå oss. Det er grunnen til at nattehimmelen er mørk.',
}
TXT['paradoks'] = ('Kanskje synes du det er et pussig spørsmål, men det er faktisk et viktig spørsmål som menneskeheten har lurt på. '
                   'Fordi hvis universet er fylt av stjerner, og samtidig uendelig stort og evig i tid, vel, da burde faktisk alle delene '
                   'av nattehimmelen lyse like sterkt som sola. Men det gjør den ikke. Hvorfor?') if VER == 'reel' else (
                   'Det finnes utrolig mange stjerner. Og hvis universet er uendelig stort og evig i tid, og fylt med stjerner, ja, da burde '
                   'det jo være en stjerne uansett hvor du kikker på himmelen. Og i så fall burde jo hele nattehimmelen lyse like sterkt som sola. '
                   'Hvorfor gjør den ikke det?')
def taleseg(a, b):
    x = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-ss', f'{a:.3f}', '-t', f'{b - a:.3f}', '-i', SRC, '-ac', '1', '-ar', '16000', '-f', 'f32le', '-'],
                                     capture_output=True).stdout, dtype=np.float32)
    e = np.array([20 * np.log10(np.sqrt(np.mean(x[i:i + 640] ** 2)) + 1e-9) for i in range(0, len(x) - 640, 640)])
    tale = e > max(np.percentile(e, 25), -48); seg = []; s0 = None; st = 0
    for i, v in enumerate(tale):
        if v:
            if s0 is None: s0 = i
            st = 0
        elif s0 is not None:
            st += 1
            if st >= 6: seg.append((a + s0 * 0.04, a + (i - st + 1) * 0.04)); s0 = None; st = 0
    if s0 is not None: seg.append((a + s0 * 0.04, a + len(tale) * 0.04))
    return [s for s in seg if s[1] - s[0] > 0.12]
BITER = []
if os.path.exists(f'tekst_{VER}.json'): BITER = json.load(open(f'tekst_{VER}.json'))
else:
    grupper = {}
    for k in KART['kart']: grupper.setdefault(k['navn'], []).append(k)
    for navn, kk in grupper.items():
        if not TXT[navn]: continue
        ord_ = TXT[navn].split(); grp = []; cur = []
        for w_ in ord_:
            cur.append(w_)
            if len(cur) == 3 or w_[-1] in ',.?!:': grp.append(' '.join(cur)); cur = []
        if cur: grp.append(' '.join(cur))
        seg = sum((taleseg(k['start'], k['slutt']) for k in kk), []); tot = sum(b - a for a, b in seg); vekt = sum(len(g) + 2 for g in grp)
        pos = 0.0
        for g in grp:
            d = tot * (len(g) + 2) / vekt; t0 = pos; pos += d
            def tid(p):
                acc = 0
                for a, b in seg:
                    if p <= acc + (b - a): return a + (p - acc)
                    acc += b - a
                return seg[-1][1]
            BITER.append((tid(t0 + 0.01), tid(pos - 0.01), g))
    json.dump(BITER, open(f'tekst_{VER}.json', 'w'))
BIT_IMG = {}
EMOJI_F = ImageFont.truetype('/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf', 109)
EMO = [('stjerne', '⭐'), ('sola', '☀️'), ('sol ', '☀️'), ('mørk', '🌙'), ('natta', '🌙'), ('spørsmål', '❓'), ('Kepler', '🔭'), ('Olbers', '🧐'),
       ('paradoks', '🤔'), ('uendelig', '♾️'), ('evig', '⏳'), ('støv', '🌫️'), ('varmt', '🔥'), ('ikke som forklaring', '❌'), ('milliarder', '🤯'),
       ('begynnelse', '💥'), ('tid', '⏰'), ('univers', '🌌'), ('lys', '💡'), ('menneske', '🧠'), ('1610', '📜'), ('astronom', '🔭'), ('Hvorfor', '🤔'), ('Koffer', '🤔')]
EMO_IMG = {}
def emoji(e):
    if e not in EMO_IMG:
        im = Image.new('RGBA', (160, 140), (0, 0, 0, 0)); ImageDraw.Draw(im).text((10, 5), e, font=EMOJI_F, embedded_color=True)
        im = im.crop(im.getbbox()); EMO_IMG[e] = np.asarray(im.resize((int(im.width * 120 / im.height), 120), Image.LANCZOS))
    return EMO_IMG[e]
def cap_img(g):
    f = ImageFont.truetype(V + 'Montserrat-ExtraBold.ttf', 60); w = int(f.getlength(g))
    im = Image.new('RGBA', (w + 64, 108), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((4, 8, w + 60, 104), 22, fill=(0, 0, 0, 90))
    d.rounded_rectangle((0, 0, w + 56, 96), 22, fill=(255, 255, 255, 255))
    d.text((28, 12), g, font=f, fill=(15, 15, 15, 255)); return np.asarray(im)
def teksting(dst, t):
    for i, (a, b, g) in enumerate(BITER):
        nxt = BITER[i + 1][0] if i + 1 < len(BITER) else b + 0.4
        if a - 0.05 <= t < min(nxt - 0.05, b + 0.45):
            if g not in BIT_IMG: BIT_IMG[g] = cap_img(g)
            im = BIT_IMG[g]; q = min(1, (t - a + 0.05) / 0.12); s = 0.85 + 0.15 * q
            w, h = int(im.shape[1] * s), int(im.shape[0] * s); x = (W - w) // 2; y = 1585 - h // 2
            legg(dst, cv2.resize(im, (w, h)), x, y)
            e = next((em for k, em in EMO if k.lower() in (' ' + g + ' ').lower()), None)
            if e:
                q2 = (t - a + 0.05) / 0.3; sk = 1.0 if q2 >= 1 else (0.3 + 0.95 * q2 if q2 < 0.8 else 1.06 - 0.3 * (q2 - 0.8))
                ei = emoji(e); ew, eh = max(2, int(ei.shape[1] * sk)), max(2, int(ei.shape[0] * sk))
                ex = min(W - ew - 20, x + w + 10); legg(dst, cv2.resize(ei, (ew, eh)), ex, 1585 - h // 2 - eh // 2 - 30)
            return

def ss(x): x = min(1, max(0, x)); return x * x * (3 - 2 * x)

# ---------- bakgrunn per tid
def bakgrunn(t):
    sky = None
    if t < E['hvorfor'] + 2 or VER == 'tiktok' and t < E['navn']:
        f = ss((t - E['fyll0']) / (E['fyll1'] - E['fyll0'])) * (t < E['mork'])
        sky = himmel_fylt(f)
        h = ss((t - E['hvit0']) / (E['hvit1'] - E['hvit0'])) * (t < E['mork'])
        if h > 0: sky = sky * (1 - h) + HVIT * h
        if E['mork'] <= t < E['mork'] + 0.35:                   # glimt når det blir mørkt igjen
            q = (t - E['mork']) / 0.35; sky = sky * q + HVIT * (1 - q) * (1 - q)
    elif VER == 'reel' and E['kepler'] <= t < E['olbers']:
        b = ss((t - E['ball']) / 0.8); sky = HIMMEL * (1 - b * 0.85) + BALL * b
    elif VER == 'reel' and E['olbers'] <= t < OFF:
        f = ss((t - E['uendelig']) / 1.2) * 0.75
        sky = himmel_fylt(f)
        d = ss((t - E['stov']) / 1.2)
        if d > 0:
            m = STOV[..., None] * d; sky = sky * (1 - 0.92 * m) + np.array([40, 28, 20], np.float32) * m
        gl = ss((t - E['glod0']) / (E['glod1'] - E['glod0']))
        if gl > 0:
            m = STOV[..., None] * gl; varm = np.array([255, 160, 70], np.float32) * (0.6 + 0.4 * gl)
            sky = sky * (1 - m) + varm * m
            sky = sky * (1 - gl * 0.6) + HVIT * 0.85 * gl * 0.6
    else:
        sky = HIMMEL.copy()
        if t >= E['lys'] - 0.2:                                 # lyshorisont: bare stjerner innenfor er synlige
            if not hasattr(bakgrunn, 'mask'):
                yy, xx = np.mgrid[:H, :W]; bakgrunn.d = np.sqrt((xx - 540) ** 2 + (yy - 560) ** 2).astype(np.float32); bakgrunn.mask = True
            R = 120 + 330 * ss((t - E['lys']) / 2.5)
            m = np.clip((R - bakgrunn.d) / 30, 0, 1)[..., None]
            sky = BAK + S0 * (0.15 + 0.85 * m) + TETT[0] * m * 0.8
            cv2.circle(sky, (540, 560), int(R), (80, 140, 190), 2, cv2.LINE_AA)
            cv2.circle(sky, (540, 560), 16, (90, 170, 255), -1, cv2.LINE_AA)
    return np.clip(sky, 0, 255).astype(np.uint8)

# ---------- Ben: speilet (skeptisk) i «sur»; flyr ut på slutten
def ben_bev(t):
    sp = 'sur' in P and P['spm'][0] <= t < P['sur'][1]
    rot = 0; dx = 0; dy = 0; sk = 1.0
    if 'sur' in P:                                               # lite hopp ved hvert bytte
        for t0 in (P['spm'][0], P['sur'][1]):
            q = (t - t0) / 0.3
            if 0 <= q < 1: sk *= 1 + 0.07 * math.sin(q * math.pi); dy -= 40 * math.sin(q * math.pi)
    if t >= LEN:
        q = min(1, (t - LEN) / 0.5); e = q * q
        if q >= 1: return None
        return (1 - 0.92 * e, 620 * e, -1350 * e, -35 * e, sp)
    return (sk, dx, dy, rot, sp)

LOGO = None
def logo():
    global LOGO
    if LOGO is None:
        im = Image.open(V + 'ben/ben-neon-transparent-1920.png').convert('RGBA'); im = im.crop(im.getbbox())
        h = 78; LOGO = np.asarray(im.resize((int(im.width * h / im.height), h), Image.LANCZOS))
    return LOGO

def komponer(t, fr):
    vis.t = t
    out = bakgrunn(t).copy()
    # grafikk bak Ben
    if VER == 'reel':
        vis(out, 'tit_spm', lambda: tittel('Hvorfor er nattehimmelen mørk?', 80), 330, 0.0, P['sur'][1])
        vis(out, 'skeptisk', lambda: tittel('Trønder-Ben', 70, ORANSJ, GUL), 760, P['spm'][0] + 0.1, P['sur'][1])
    else:
        vis(out, 'tit_krok', lambda: tittel('Hvorfor er det mørkt om natta?', 80), 330, 0.0, P['krok2'][1])
        vis(out, 'svaret', lambda: tittel('Universet har en begynnelse', 70, ORANSJ), 560, P['krok2'][0] + 1.3, P['krok2'][1])
    vis(out, 'sterkt', lambda: tittel('Like lys som sola!', 84, ORANSJ), 420, E['hvit0'] + 1.2, E['mork'])
    popp(out, 'hvorfor', lambda: tittel('Hvorfor?', 120), 540, 420, E['hvorfor'], P['navn'][0] + 0.1)
    vis(out, 'navn', lambda: tittel("Olbers' paradoks", 104), 420, P['navn'][0] + 0.1, P['navn'][1])
    if VER == 'reel':
        vis(out, 'kep', lambda: tittel('Kepler · 1610', 90), 230, P['kepler'][0] + 0.1, P['kepler'][1])
        popp(out, 'tarslutt', lambda: tekst('Stjernene tar slutt et sted', 72, GUL), 540, 1000, E['tarslutt'], P['kepler'][1])
        vis(out, 'olb', lambda: tittel('Olbers · 1823', 90), 230, P['olbers1'][0] + 0.1, P['stov'][1])
        popp(out, 'uendelig', lambda: tekst('Universet er uendelig', 72, GUL), 540, 420, E['uendelig'], P['olbers2'][0] + 0.6)
        popp(out, 'sluker', lambda: tekst('…men støv sluker lyset', 72, GUL), 540, 420, P['olbers2'][0] + 0.7, E['holder'])
        popp(out, 'holder', lambda: tittel('Holder ikke!', 100, (240, 60, 60)), 540, 600, E['holder'], P['stov'][0])
        vis(out, 'gloder', lambda: tekst('Støvet blir varmt og lyser selv', 66, (255, 255, 255)), 420, E['glod0'] + 1.5, P['stov'][1])
    # svar-delen
    popp(out, 'b_tid', lambda: boks('Begrenset i tid', TURK), 540, 420, E['tid'], P['svar1'][1])
    popp(out, 'b_storr', lambda: boks('Begrenset i størrelse', GUL), 540, 590, E['storr'], P['svar1'][1])
    if E['sjekk'] <= vis.t < P['svar1'][1]:
        q = min(1, (vis.t - E['sjekk']) / 0.25)
        p1, p2, p3 = (850, 420), (885, 455), (950, 370)
        cv2.line(out, p1, p2, GRONN, 14, cv2.LINE_AA)
        if q > 0.4: cv2.line(out, p2, (int(p2[0] + (p3[0] - p2[0]) * min(1, (q - 0.4) / 0.6)), int(p2[1] + (p3[1] - p2[1]) * min(1, (q - 0.4) / 0.6))), GRONN, 14, cv2.LINE_AA)
    vis(out, 'alder', lambda: tittel('13.8 milliarder år', 96, ORANSJ), 460, E['alder'], P['svar2'][1] + 0.2)
    vis(out, 'lys', lambda: tekst('Lyset har ikke rukket fram ennå', 66, (220, 235, 255)), 140 + 120, E['lys'] + 0.6, E['derfor'])
    vis(out, 'oss', lambda: tekst('oss', 44, (150, 200, 255), strek=3), 615, E['lys'], LEN + 0.3)
    vis(out, 'derfor', lambda: tittel('Derfor er natta mørk', 90), 260, E['derfor'], LEN + 0.3)
    vis(out, 'poe', lambda: tekst('Den første som antydet svaret: forfatteren Edgar Allan Poe, i 1848', 76, GUL, maxw=900), 1250, LEN + 0.45, L + 1)
    # Ben
    bev = ben_bev(t)
    if bev is not None and fr is not None:
        sk, dx, dy, rot, sp = bev; rgb, a = ben_lag(fr, sp); ben_paa(out, rgb, a, BSK * sk, dx, dy, rot, sp)
    if t < LEN: teksting(out, t)
    legg(out, logo(), 44, 120)
    if VER == 'reel' and t > L - 0.5: out = cv2.convertScaleAbs(out, alpha=max(0, (L - t) / 0.5))
    if VER == 'tiktok' and t > L - 0.3: out = cv2.convertScaleAbs(out, alpha=max(0, (L - t) / 0.3))
    return out

LYD = [(LEN, 'svisj.wav', 0.5), (E['hvorfor'], 'pop.wav', 0.35), (E['mork'], 'svisj.wav', 0.35), (P['navn'][0], 'pling.wav', 0.3),
       (E['tid'], 'pop.wav', 0.3), (E['storr'], 'pop.wav', 0.3), (E['sjekk'], 'pling.wav', 0.3), (E['alder'], 'tromme.wav', 0.3)]
if VER == 'reel':
    LYD += [(P['spm'][0], 'boing.wav', 0.3), (P['sur'][1], 'boing.wav', 0.3), (E['holder'], 'knake.wav', 0.35),
            (E['uendelig'], 'pop.wav', 0.3), (E['tarslutt'], 'pop.wav', 0.3), (P['kepler'][0], 'svisj.wav', 0.3), (P['olbers1'][0], 'svisj.wav', 0.3)]
else:
    LYD += [(P['krok2'][0] + 1.3, 'pop.wav', 0.3)]

if __name__ == '__main__':
    if len(sys.argv) > 2:
        os.makedirs(f'stills_{VER}', exist_ok=True)
        for ts in sys.argv[2].split(','):
            t = float(ts); k = min(t, LEN - 0.05)
            r = subprocess.run(['ffmpeg', '-v', 'error', '-ss', f'{k + 0.08:.3f}', '-i', SRC, '-frames:v', '1', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True).stdout
            fr = np.frombuffer(r, np.uint8).reshape(720, 1280, 3)
            cv2.imwrite(f'stills_{VER}/{t:06.2f}.jpg', cv2.cvtColor(komponer(t, fr), cv2.COLOR_RGB2BGR), [cv2.IMWRITE_JPEG_QUALITY, 88])
        sys.exit()
    src = subprocess.Popen(['ffmpeg', '-v', 'error', '-ss', '0.08', '-i', SRC, '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
    inn = ['-i', SRC]; fl = ['[1:a]highpass=f=80,loudnorm=I=-14:TP=-1.5,aresample=48000,apad[v]']; mix = ['[v]']
    for j, (tt, fil, vol) in enumerate(LYD):
        inn += ['-i', V + 'lyd/' + fil]
        fl.append(f'[{j + 2}:a]aresample=48000,volume={vol},adelay={int(tt * 1000)}|{int(tt * 1000)}[e{j}]'); mix.append(f'[e{j}]')
    fl.append(''.join(mix) + f'amix=inputs={len(mix)}:normalize=0:duration=first,atrim=0:{L:.3f},afade=t=out:st={L - 0.5:.2f}:d=0.5[a]')
    ut = f'olbers_{VER}.mp4'
    enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-'] + inn +
                           ['-filter_complex', ';'.join(fl), '-map', '0:v', '-map', '[a]', '-c:v', 'libx264', '-crf', '18', '-maxrate', '16M', '-bufsize', '32M',
                            '-preset', 'veryfast', '-profile:v', 'high', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '256k', '-movflags', '+faststart', '-t', f'{L:.2f}', ut],
                           stdin=subprocess.PIPE)
    fr = None; nmax = int(LEN * FPS)
    for n in range(N):
        if n < nmax:
            b = src.stdout.read(1280 * 720 * 3)
            if len(b) == 1280 * 720 * 3: fr = np.frombuffer(b, np.uint8).reshape(720, 1280, 3)
        enc.stdin.write(np.ascontiguousarray(komponer(n / FPS, fr)).tobytes())
        if n % 250 == 0: print(f'{n / FPS:.0f}s', flush=True)
    enc.stdin.close(); enc.wait(); print('ferdig', ut)
