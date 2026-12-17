"""Jorda er nærmere sola nå (solsnu) – stående 1080x1920.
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
def _agg(kk):
    d = {}
    for k in kk:
        a, b = d.get(k['navn'], (1e9, -1e9)); d[k['navn']] = (min(a, k['start']), max(b, k['slutt']))
    return d
P = _agg(KART['kart'])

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
    t = ''.join(c for c in t if ord(c) < 0x2190 or c in '–').replace('  ', ' ').strip()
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
    'krok': 'Visste du at jorda er nærmest sola nå, midt på vinteren, og ikke om sommeren?',
    'tall': '3. januar er vi aller nærmest. Da er vi 147 millioner kilometer unna sola, mens på sommeren er vi tilsvarende 152 millioner kilometer unna. Altså 5 millioner kilometer mer.',
    'ikke': 'Det er nemlig ikke avstanden som gir oss årstidene, hvis du tenkte det. Nei, det er helningen til jorda. La meg vise deg. Jorda:',
    'appelsin': 'Sørpol, Nordpol, Norge i blått. Ja, vi elsker!',
    'forklaring': 'På vinteren er aksehelningen vekk fra sola for oss her i nord. Da blir dagene korte, og det sollyset som faktisk kommer, må gå gjennom mer atmosfære. På sommeren derimot er aksehelningen inn mot sola. Sollyset står mer rett på, og dagene blir lengre.',
    'vo': 'Og det viktigste av alt: Når sola står lavt, så kommer lyset skrått inn. Da sprer det samme lyset seg utover et mye større område, akkurat sånn som når du lyser skrått med en lommelykt.',
    'vo2': 'Her i Trondheim, for eksempel, så står sola nå bare 3 grader over horisonten midt på dagen. Om sommeren, derimot, står den nesten 50 grader opp.',
    'mandag': 'Og mandag kveld, 21.12, klokka ti på ti på kvelden, så snur det.',
    'solverv': 'Da er det vintersolverv.',
    'kaldest': 'Men hvorfor er det kaldest i januar og februar, hvis sola allerede har snudd i desember?',
    'havet': 'Utrolig godt spørsmål. Og grunnen til det er at det er veldig mye energi som lagres i havet. Havet bruker ganske mye tid på å tømme den energien. Og i januar, februar begynner det å bli tomt.',
    'slutt': 'Så: lyset kommer tilbake først, varmen senere.',
}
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
EMO = [('Norge', '🇳🇴'), ('elsker', '🎶'), ('147', '📏'), ('152', '📏'), ('5 millioner', '😮'), ('vinteren', '❄️'), ('sommeren', '☀️'), ('havet', '🌊'), ('kaldest', '🥶'),
       ('snur', '🔄'), ('atmosfære', '🌫️'), ('helning', '📐'), ('Jorda', '🍊'), ('jorda', '🌍'), ('avstand', '📏'), ('vintersolverv', '🌞'), ('januar', '📅'),
       ('Visste', '🤔'), ('lyset', '💡'), ('varmen', '🔥'), ('dagene', '⏰'), ('energi', '⚡'), ('sola', '☀️')]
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
def CAP_Y(t):
    if not TT and 'havet' in P:
        b0 = P['havet'][0] + 4.68; z = min(ss((t - b0 + 0.1) / 0.2), ss((b0 + 1.45 - t) / 0.2))
        return int(1585 + 240 * z)
    return 1585
def teksting(dst, t):
    for i, (a, b, g) in enumerate(BITER):
        nxt = BITER[i + 1][0] if i + 1 < len(BITER) else b + 0.4
        if a - 0.05 <= t < min(nxt - 0.05, b + 0.45):
            if g not in BIT_IMG: BIT_IMG[g] = cap_img(g)
            im = BIT_IMG[g]; q = min(1, (t - a + 0.05) / 0.12); s = 0.85 + 0.15 * q
            w, h = int(im.shape[1] * s), int(im.shape[0] * s); x = (W - w) // 2; cy_ = CAP_Y(t); y = cy_ - h // 2
            legg(dst, cv2.resize(im, (w, h)), x, y)
            e = next((em for k, em in EMO if k.lower() in (' ' + g + ' ').lower()), None)
            if e:
                q2 = (t - a + 0.05) / 0.3; sk = 1.0 if q2 >= 1 else (0.3 + 0.95 * q2 if q2 < 0.8 else 1.06 - 0.3 * (q2 - 0.8))
                ei = emoji(e); ew, eh = max(2, int(ei.shape[1] * sk)), max(2, int(ei.shape[0] * sk))
                ex = min(W - ew - 20, x + w + 10); legg(dst, cv2.resize(ei, (ew, eh)), ex, cy_ - h // 2 - eh // 2 - 30)
            return

def ss(x): x = min(1, max(0, x)); return x * x * (3 - 2 * x)


def ss(x): x = min(1, max(0, x)); return x * x * (3 - 2 * x)
SUB = {}
for k in KART['kart']: SUB.setdefault(k['navn'], []).append(k['start'])
HALE = 1.6; L = LEN + HALE; N = int(round(L * FPS))
TT = (VER == 'tiktok')

# bane: nesten sirkel, sola litt ute av sentrum
def bane(out, t, t0):
    cx, cy, R = 540, 560, 300; e = 0.12      # eksentrisitet overdrevet litt, men nesten sirkel
    a = ss((t - t0) / 0.6)
    ov = out.copy()
    cv2.ellipse(ov, (cx, cy), (R, int(R * 0.985)), 0, 0, 360, (120, 160, 200), 3, cv2.LINE_AA)
    sx = int(cx - R * e)
    for r, al in [(70, 0.15), (55, 0.3), (42, 1.0)]:
        o2 = ov.copy(); cv2.circle(o2, (sx, cy), r, (255, 200, 60), -1, cv2.LINE_AA); ov = cv2.addWeighted(o2, al, ov, 1 - al, 0)
    # jorda går rundt (januar nærmest = venstre side)
    ang = math.pi - math.pi * ss((t - t0 - 4.5) / 5.0)        # mot klokka sett ovenfra
    ex, ey = int(cx + R * math.cos(ang)), int(cy + R * 0.985 * math.sin(ang))
    cv2.circle(ov, (ex, ey), 20, (70, 140, 255), -1, cv2.LINE_AA)
    out[:] = cv2.addWeighted(ov, a, out, 1 - a, 0)
def flagg(img, x, y, s=1.0, speil=False):
    """lite norsk flagg på stang, foten i (x, y)"""
    x, y = int(x), int(y); w, h = int(36 * s), int(26 * s); d = -1 if speil else 1
    cv2.line(img, (x, y), (x, y - int(48 * s)), (230, 230, 230), max(2, int(3 * s)), cv2.LINE_AA)
    x0 = x if not speil else x - w; y0 = y - int(48 * s)
    cv2.rectangle(img, (x0, y0), (x0 + w, y0 + h), (200, 20, 40), -1)
    kx = x0 + (int(w * 0.36) if not speil else w - int(w * 0.36))
    cv2.rectangle(img, (kx - int(4 * s), y0), (kx + int(4 * s), y0 + h), (255, 255, 255), -1)
    cv2.rectangle(img, (x0, y0 + h // 2 - int(4 * s)), (x0 + w, y0 + h // 2 + int(4 * s)), (255, 255, 255), -1)
    cv2.rectangle(img, (kx - int(2 * s), y0), (kx + int(2 * s), y0 + h), (0, 40, 120), -1)
    cv2.rectangle(img, (x0, y0 + h // 2 - int(2 * s)), (x0 + w, y0 + h // 2 + int(2 * s)), (0, 40, 120), -1)
def jordakse(out, cx, cy, vinter, a, flip=True):
    """jorda med 23.4° helning, sollys fra venstre, Norge markert"""
    ov = out.copy(); r = 120
    cv2.circle(ov, (cx, cy), r, (60, 120, 230), -1, cv2.LINE_AA)
    cv2.ellipse(ov, (cx, cy), (r, r), 0, -90, 90, (20, 40, 90), -1, cv2.LINE_AA)   # nattside til høyre
    tilt = math.radians(23.4) * (1 if vinter else -1)
    dx, dy = math.sin(tilt) * (r + 50), -math.cos(tilt) * (r + 50)
    cv2.line(ov, (int(cx - dx), int(cy - dy)), (int(cx + dx), int(cy + dy)), (240, 240, 240), 4, cv2.LINE_AA)
    # Norge snurrer rundt aksen langs breddesirkelen sin (62° nord)
    us = np.array([math.sin(tilt), -math.cos(tilt)]); vs = np.array([math.cos(tilt), math.sin(tilt)])
    phi = math.radians(62); sc = np.array([cx, cy]) + us * r * math.sin(phi); rr = r * math.cos(phi)
    cv2.ellipse(ov, (int(sc[0]), int(sc[1])), (int(rr), int(rr * 0.25)), math.degrees(tilt), 0, 180, (200, 220, 255), 2, cv2.LINE_AA)
    ph = ((-1 if flip else 1) * vis.t * 2.2) % (2 * math.pi)             # (speiles etterpå: framsida går mot høyre = mot klokka sett fra nord)
    p = sc + vs * rr * math.sin(ph) + us * 0 + np.array([-math.sin(tilt), math.cos(tilt)]) * rr * 0.25 * math.cos(ph)
    if math.cos(ph) > 0: flagg(ov, p[0], p[1], 0.9, speil=True)
    else: cv2.circle(ov, (int(p[0]), int(p[1])), 9, (150, 70, 90), 2, cv2.LINE_AA)
    # rotasjonspil rundt aksen over nordpolen
    pc = np.array([cx, cy]) + us * (r + 28)
    a0, a1_, a2 = (20, 300, 330) if flip else (340, 60, 30)
    cv2.ellipse(ov, (int(pc[0]), int(pc[1])), (42, 11), math.degrees(tilt), min(a0, a1_) if flip else 60, max(a0, a1_) if flip else 340, (255, 255, 255), 3, cv2.LINE_AA)
    endv = pc + vs * 42 * math.cos(math.radians(a1_)) + np.array([-math.sin(tilt), math.cos(tilt)]) * 11 * math.sin(math.radians(a1_))
    endv2 = pc + vs * 42 * math.cos(math.radians(a2)) + np.array([-math.sin(tilt), math.cos(tilt)]) * 11 * math.sin(math.radians(a2))
    cv2.arrowedLine(ov, (int(endv[0]), int(endv[1])), (int(endv2[0]), int(endv2[1])), (255, 255, 255), 3, cv2.LINE_AA, tipLength=1.2)
    for k in range(5):                                           # solstråler fra venstre
        y = cy - 140 + k * 70; cv2.arrowedLine(ov, (cx - 330, y), (cx - r - 20, y), (255, 210, 80), 4, cv2.LINE_AA, tipLength=0.12)
    out[:] = cv2.addWeighted(ov, a, out, 1 - a, 0)
LOGO = None
def logo():
    global LOGO
    if LOGO is None:
        im = Image.open(V + 'ben/ben-neon-transparent-1920.png').convert('RGBA'); im = im.crop(im.getbbox())
        h = 78; LOGO = np.asarray(im.resize((int(im.width * h / im.height), h), Image.LANCZOS))
    return LOGO

def lommelykt(out, t, t0):
    a = ss((t - t0) / 0.4)
    ov = out.copy(); gy = 900
    for i, (cx, vinkel, navn) in enumerate([(290, 0, 'Sola høyt'), (790, 62, 'Sola lavt')]):
        tt = t - t0 - 1.2 - 2.0 * i
        if tt < 0: continue
        b = ss(tt / 0.5)
        cv2.line(ov, (cx - 220, gy), (cx + 220, gy), (180, 180, 180), 3, cv2.LINE_AA)
        th = math.radians(vinkel); L0 = 330
        lx, ly = cx - L0 * math.sin(th), gy - L0 * math.cos(th)
        # lyskjegle
        half = math.radians(14)
        p1 = (lx, ly)
        def treff(ang):
            dx, dy = math.sin(ang), math.cos(ang)
            k = (gy - ly) / dy; return (lx + k * dx, gy)
        q1, q2 = treff(th - half), treff(th + half)
        bredde = abs(q2[0] - q1[0]); styrke = 120 / bredde
        o2 = ov.copy()
        cv2.fillPoly(o2, [np.int32([p1, q1, q2])], (90, 200, 255))
        ov = cv2.addWeighted(o2, 0.25 * b, ov, 1 - 0.25 * b, 0)
        o3 = ov.copy()
        cv2.ellipse(o3, (int((q1[0] + q2[0]) / 2), gy), (int(bredde / 2), 14), 0, 0, 360, (255, 245, 170), -1, cv2.LINE_AA)
        ov = cv2.addWeighted(o3, min(1, 0.35 + 1.4 * styrke) * b, ov, 1 - min(1, 0.35 + 1.4 * styrke) * b, 0)
        Mr = cv2.getRotationMatrix2D((lx, ly), -vinkel, 1)
        kropp = cv2.transform(np.array([[[lx - 22, ly - 110], [lx + 22, ly - 110], [lx + 22, ly], [lx - 22, ly]]], np.float32), Mr)
        cv2.fillPoly(ov, [np.int32(kropp)], (70, 70, 80)); cv2.polylines(ov, [np.int32(kropp)], True, (200, 200, 210), 2, cv2.LINE_AA)
    out[:] = cv2.addWeighted(ov, a, out, 1 - a, 0)
    vis(out, 'hoy', lambda: tekst('Sola høyt: konsentrert', 54, (255, 245, 170), maxw=480), 980, t0 + 1.4, P['vo'][1] + 0.2, x=-250)
    vis(out, 'lav', lambda: tekst('Sola lavt: spredt utover', 54, (120, 200, 255), maxw=480), 980, t0 + 3.4, P['vo'][1] + 0.2, x=250)
def solhoyde(out, t, t0):
    a = ss((t - t0) / 0.4); ov = out.copy(); cx, gy, R = 540, 820, 380
    cv2.line(ov, (80, gy), (1000, gy), (150, 190, 150), 4, cv2.LINE_AA)
    cv2.ellipse(ov, (cx, gy), (R, R), 0, 180, 360, (90, 110, 140), 2, cv2.LINE_AA)
    for grad, t1, farge in [(3, 0.3, (120, 200, 255)), (50, 4.5, (255, 200, 60))]:
        if t - t0 < t1: continue
        b = ss((t - t0 - t1) / 0.6); g = grad * b
        sx, sy = cx - R * math.cos(math.radians(g)), gy - R * math.sin(math.radians(g))
        cv2.circle(ov, (int(sx), int(sy)), 34, (255, 210, 70), -1, cv2.LINE_AA)
        cv2.line(ov, (cx, gy), (int(sx), int(sy)), farge, 3, cv2.LINE_AA)
    out[:] = cv2.addWeighted(ov, a, out, 1 - a, 0)
    vis(out, 'tre', lambda: tittel('Trondheim nå: 3°', 74, (120, 200, 255)), 300, t0 + 0.5, P['vo2'][1] + 0.2)
    vis(out, 'femti', lambda: tittel('Om sommeren: ca. 50°', 74, ORANSJ), 420, t0 + 4.7, P['vo2'][1] + 0.2)

FRYS = {}
def frys_bilde():
    if 'img' not in FRYS:
        tf = P['forklaring'][1] - 0.06
        r = subprocess.run(['ffmpeg', '-v', 'error', '-ss', f'{tf + 0.08:.3f}', '-i', SRC, '-frames:v', '1', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True).stdout
        fr = np.frombuffer(r, np.uint8).reshape(720, 1280, 3)
        o = np.clip(HIMMEL, 0, 255).astype(np.uint8).copy()
        sk, dx, dy, rot, sp = ben_bev(tf); rgb, a = ben_lag(fr, False); ben_paa(o, rgb, a, BSK * sk, dx, dy, rot, False)
        skt = BSK * sk; x0 = 540 - BCX * skt + dx
        FRYS['img'] = o; FRYS['pt'] = (x0 + (192 - CX0) * skt, H - 720 * skt + 322 * skt); FRYS['hode'] = (x0 + (590 - CX0) * skt, H - 720 * skt + 175 * skt)
    return FRYS['img'], FRYS['pt']
JC, JR = np.array([560.0, 760.0]), 250.0
def ease(a, b, q): return a + (b - a) * q
def kamera(t):
    """-> (S, theta, fokus, mål) for VO-delen"""
    v0, v1 = P['vo'][0], P['vo'][1]
    _, (px, py) = frys_bilde(); orange = np.array([px, py])
    tau = tau_at(t); n, N = norge(tau)
    th_lok = math.atan2(-1, 0) - math.atan2(n[1], -n[0])         # roter speilet n til (0,-1)
    th_lok = (th_lok + math.pi) % (2 * math.pi) - math.pi
    q1 = ss((t - v0 - 0.5) / 1.2); q2 = ss((t - v0 - 4.2) / 2.0)
    S = math.exp(ease(math.log(0.17), 0.0, q1)); S = math.exp(ease(math.log(S), math.log(5.5), q2))
    th = ease(0.0, th_lok, q2)
    fok = ease(JC, N, q2); mal = ease(ease(orange, JC, q1), np.array([540.0, 1080.0]), q2)
    return S, th, fok, mal
def tau_at(t):
    return 23.4 - 46.8 * ss((t - P['vo'][1] - 4.3) / 1.4)
def norge(tau_deg):
    tau = math.radians(tau_deg); u = np.array([math.sin(tau), -math.cos(tau)]); e = np.array([-math.cos(tau), -math.sin(tau)])
    phi = math.radians(63.4); n = math.cos(phi) * e + math.sin(phi) * u; return n, JC + JR * n
def scene(out, t, alfa, sol_fra=None, qsol=1.0):
    S, th, fok, mal = kamera(t); c, sn = math.cos(th), math.sin(th)
    def w2s(p):
        d = (np.asarray(p, float) - fok) * S; d[0] = -d[0]
        return (int(mal[0] + c * d[0] - sn * d[1]), int(mal[1] + sn * d[0] + c * d[1]))
    tau = tau_at(t); taur = math.radians(tau); u = np.array([math.sin(taur), -math.cos(taur)]); n, N = norge(tau)
    ov = out.copy(); Cs = w2s(JC); Rs = int(JR * S)
    cv2.circle(ov, Cs, Rs, (60, 120, 230), -1, cv2.LINE_AA)
    cv2.ellipse(ov, Cs, (Rs, Rs), math.degrees(th), 90, 270, (20, 40, 90), -1, cv2.LINE_AA)
    cv2.line(ov, w2s(JC - u * (JR + 70)), w2s(JC + u * (JR + 70)), (240, 240, 240), max(2, int(4 * min(S, 1.5))), cv2.LINE_AA)
    # strålebunt (fast bredde) fra sola mot Norge
    tg = np.array([-n[1], n[0]]); sinalt = max(0.03, -n[0]); w = 9.0; Lf = w / sinalt
    a_ = N - tg * Lf; b_ = N + tg * Lf
    Ns = np.array(w2s(N), float); dvec = np.array(w2s((N[0] - 1000, N[1])), float) - Ns; dvec /= np.linalg.norm(dvec) + 1e-9
    sol = Ns + dvec * 560; sol[0] = min(max(sol[0], 80), W - 80); sol[1] = min(max(sol[1], 320), H - 80)
    if sol_fra is not None:
        off0 = np.array(sol_fra[0], float) - np.array(sol_fra[1], float)      # hodet relativt til mandarinen
        sol = Ns + off0 + ((sol - Ns) - off0) * qsol
    perp = np.array([-dvec[1], dvec[0]]); hw = max(3.0, w * S * 0.5)
    o2 = ov.copy(); cv2.fillPoly(o2, [np.int32([sol + perp * hw, sol - perp * hw, w2s(b_), w2s(a_)])], (255, 225, 110))
    ov = cv2.addWeighted(o2, 0.55, ov, 0.45, 0)
    SCN['sol'] = sol; SCN['dvec'] = dvec
    cv2.line(ov, w2s(a_), w2s(b_), (255, 245, 160), max(3, int(3 * S)), cv2.LINE_AA)
    flagg(ov, *w2s(N), s=min(2.2, 0.6 + 0.3 * S))
    out[:] = cv2.addWeighted(ov, alfa, out, 1 - alfa, 0)
    return S, w2s(N), w2s(a_), w2s((N[0] - 3000, N[1])), math.degrees(math.asin(min(1, sinalt)))
SCN = {}
def sol_ikon(out, x, y, a=1.0):
    ov = out.copy()
    for r, al in [(80, 0.15), (60, 0.3), (44, 1.0)]:
        o2 = ov.copy(); cv2.circle(o2, (int(x), int(y)), r, (255, 200, 60), -1, cv2.LINE_AA); ov = cv2.addWeighted(o2, al, ov, 1 - al, 0)
    out[:] = cv2.addWeighted(ov, a, out, 1 - a, 0)
def komponer(t, fr):
    vis.t = t
    out = np.clip(HIMMEL, 0, 255).astype(np.uint8).copy()
    S0_ = lambda n, i=0: SUB[n][min(i, len(SUB[n]) - 1)]
    vis(out, 'krok', lambda: tittel('Jorda er nærmere sola NÅ enn om sommeren?!', 78), 380, 0.0, P['krok'][1] + 0.2)
    if P['tall'][0] <= t < P['tall'][1] + 0.3: bane(out, t, P['tall'][0])
    popp(out, 'jan', lambda: tekst('3. januar: 147 mill. km', 66, (120, 200, 255)), 540, 210, S0_('tall') + 0.8, P['tall'][1] + 0.3)
    popp(out, 'jul', lambda: tekst('juli: 152 mill. km', 66, (255, 200, 90)), 540, 940, S0_('tall', 1) + 1.2, P['tall'][1] + 0.3)
    popp(out, 'ikke', lambda: tittel('Ikke avstanden!', 100, (240, 60, 60)), 540, 380, P['ikke'][0], S0_('ikke', 1))
    popp(out, 'helning', lambda: tittel('Det er HELNINGEN 📐', 90), 540, 380, S0_('ikke', 1) + 0.5, P['ikke'][1] + 0.4)
    if not TT or True:
        popp(out, 'sor', lambda: tekst('Sørpol ⬇️  Nordpol ⬆️', 70, GUL), 540, 300, S0_('appelsin'), P['appelsin'][1])
        popp(out, 'norge', lambda: tittel('Norge 🇳🇴', 96), 540, 470, S0_('appelsin', 1), P['appelsin'][1])
    if P['forklaring'][0] <= t < P['forklaring'][1] - 1.4:
        vint = t < S0_('forklaring', 2)
        a = ss((t - P['forklaring'][0]) / 0.5) * min(1, (P['forklaring'][1] - 1.4 - t) / 0.3)
        jordakse(out, 600, 560, vint, a, flip=not vint)
        if not vint: out[330:800, 150:1050] = out[330:800, 150:1050][:, ::-1]
        vis(out, 'vin', lambda: tittel('Vinter ❄️', 90, (120, 200, 255)), 230, P['forklaring'][0], S0_('forklaring', 2))
        popp(out, 'skraa', lambda: tekst('Lyset kommer skrått inn og spres over en større flate', 62, GUL, maxw=900), 540, 830, S0_('forklaring', 1), S0_('forklaring', 2))
        vis(out, 'som', lambda: tittel('Sommer ☀️', 90, ORANSJ), 230, S0_('forklaring', 2), P['forklaring'][1] - 1.4)
    v0, v1, v2 = P['vo'][0], P['vo'][1], P['vo2'][1]
    a1f = P['forklaring'][1]
    if a1f - 1.4 <= t < v0:                                # stråle fra sola mot mandarinen før frysen
        _, (px, py) = frys_bilde(); q = ss((t - a1f + 1.4) / 0.5)
        hx, hy = FRYS['hode']
        sol_ikon(out, hx, hy, q * 0.8)
        e = min(1, (t - a1f + 1.0) / 0.6) if t > a1f - 1.0 else 0; ex, ey = hx + (px - hx) * e, hy + (py - hy) * e
        if e > 0: cv2.line(out, (int(hx), int(hy)), (int(ex), int(ey)), (255, 225, 110), 8, cv2.LINE_AA)
    if v0 <= t < v2 + 0.3:
        fade = min(1, (v2 + 0.3 - t) / 0.3)
        if t < v0 + 1.2:                                   # frosset Ben toner ut, bare mandarin/jord og stråle igjen
            img, (px, py) = frys_bilde(); b = 1 - ss((t - v0) / 0.6)
            out[:] = cv2.addWeighted(img, b, out, 1 - b, 0)
        hx, hy = FRYS['hode']
        S, Ns, as_, bs_, alt = scene(out, t, ss((t - v0 - 0.2) / 0.5) * fade, sol_fra=((hx, hy), frys_bilde()[1]), qsol=ss((t - v0 - 0.8) / 1.4))
        if t < v0 + 0.8:
            _, (px, py) = frys_bilde(); lo = out.copy(); cv2.line(lo, (int(hx), int(hy)), (int(px), int(py)), (255, 225, 110), 8, cv2.LINE_AA)
            bb = 1 - ss((t - v0 - 0.3) / 0.5); out[:] = cv2.addWeighted(lo, bb, out, 1 - bb, 0)
        sol_ikon(out, SCN['sol'][0], SCN['sol'][1], fade)
        if t >= v0 + 4.5:
            d = SCN['dvec']
            # vinkelbue og gradtall
            ang = math.degrees(math.atan2(-d[1], -d[0])) if d[0] > 0 else math.degrees(math.atan2(-d[1], d[0]))
            cv2.ellipse(out, Ns, (150, 150), 0, -alt, 0, (255, 255, 255), 3, cv2.LINE_AA)
            fa = ss((t - v0 - 6.0) / 0.4) * fade
            if fa > 0:
                lbl = f'{alt:.0f}°'
                if lbl not in TIMG: TIMG[lbl] = tekst(lbl, 96, (255, 255, 255))
                im = TIMG[lbl]; legg(out, im, int(Ns[0] + 230 - W / 2), int(Ns[1] - 120 - im.shape[0] / 2), fa)
        vis(out, 'skr', lambda: tittel('Lyset kommer skrått inn – og spres', 70), 230, v0 + 1.6, v1)
        if t >= v0 + 6.0:
            navn = 'VINTER' if tau_at(t) > 0 else 'SOMMER'
            vis(out, 'lbl_' + navn, lambda: tittel(navn, 110, (120, 200, 255) if navn == 'VINTER' else ORANSJ), 1260, v0 + 6.0 if navn == 'VINTER' else v1 + 5.0, (v1 + 5.0) if navn == 'VINTER' else v2 + 0.3)
        vis(out, 'g3', lambda: tittel('Trondheim nå: sola 3° opp', 70, (120, 200, 255)), 230, v1, v1 + 5.0)
        vis(out, 'g50', lambda: tittel('Om sommeren: ca. 50°', 70, ORANSJ), 230, v1 + 5.0, v2 + 0.3)
    vis(out, 'snu', lambda: tittel('Vintersolverv: mandag 21. des. kl. 21.50', 70, ORANSJ), 400, P['mandag'][0] + 0.3, (P['solverv'][0] + 0.2) if TT else (P['solverv'][1] + 0.3))
    if not TT:
        vis(out, 'kald', lambda: tittel('Hvorfor kaldest i januar–februar? 🥶', 76, (120, 200, 255)), 400, P['kaldest'][0], P['kaldest'][1])
        popp(out, 'hav', lambda: tittel('Havet lagrer varme 🌊', 84), 540, 400, S0_('havet') + 2.5, P['havet'][1])
        vis(out, 'slutt', lambda: tittel('Lyset først – varmen senere ☀️', 80, ORANSJ), 400, P['slutt'][0], L + 1)
    else:
        vis(out, 'slutt2', lambda: tittel('Lyset kommer tilbake! ☀️', 84, ORANSJ), 400, P['solverv'][0] + 0.2, L + 1)
    bev = ben_bev(t)
    if bev is not None and fr is not None:
        sk, dx, dy, rot, sp = bev; rgb, a = ben_lag(fr, False); ben_paa(out, rgb, a, BSK * sk, dx, dy, rot, False)
    if t < LEN: teksting(out, t)
    legg(out, logo(), 44, 120)
    if t > L - 0.45: out = cv2.convertScaleAbs(out, alpha=max(0, (L - t) / 0.45))
    return out

def ben_bev(t):
    v0, v1 = P['vo'][0], P['vo2'][1]
    if v0 <= t < v1: return None
    if v1 <= t < v1 + 0.5:
        q = (t - v1) / 0.5; e = 1 - (1 - q) ** 3
        return (1 + math.sin(q * math.pi) * 0.06, 0, (1 - e) * 1300, 0, False)
    if t >= LEN:
        q = min(1, (t - LEN) / 0.5); e = q * q
        if q >= 1: return None
        return (1 - 0.92 * e, 620 * e, -1350 * e, -35 * e, False)
    # under forklaringen holder Ben appelsinen langt ut: vis hele bredden
    a0, a1 = P['forklaring']
    q = ss((t - a0 + 0.2) / 0.5) if t < a1 else 0
    if q > 0:
        f = 1 - 0.32 * q; skt = BSK * f
        mal = (W - 1035 * skt) / 2 - 540 + BCX * skt
        return (f, mal * q, 0, 0, False)
    if not TT:                                    # kraftig innzoom på munnen når Ben biter i mandarinen
        b0 = P['havet'][0] + 4.68; z = min(ss((t - b0) / 0.2), ss((b0 + 1.35 - t) / 0.2))
        if z > 0:
            k = 1 + 1.6 * z; mx, my = 595 - CX0, 250
            dx = (540 - 540 + BCX * BSK * k - mx * BSK * k) * 1.0
            dy = 1000 - (H - 720 * BSK * k + my * BSK * k)
            return (k, dx * z, dy * z, 0, False)
    return (1.0, 0, 0, 0, False)

LYD = [(LEN, 'svisj.wav', 0.5), (P['vo'][0] + 0.2, 'svisj.wav', 0.4), (P['vo'][1] + 4.3, 'svisj.wav', 0.3), (P['vo2'][1] + 0.25, 'boing.wav', 0.3), (SUB['tall'][0] + 0.8, 'pop.wav', 0.3), (SUB['tall'][-1] + 1.2, 'pop.wav', 0.3), (P['ikke'][0], 'knake.wav', 0.35),
       (SUB['ikke'][1] + 0.5, 'pling.wav', 0.3), (SUB['appelsin'][0], 'pop.wav', 0.3), (SUB['appelsin'][-1], 'tromme.wav', 0.3), (P['mandag'][0] + 0.3, 'svisj.wav', 0.3)]
if not TT: LYD += [(P['kaldest'][0], 'boing.wav', 0.3), (SUB['havet'][0] + 2.5, 'pop.wav', 0.3)]
if __name__ == '__main__':
    if len(sys.argv) > 2:
        os.makedirs(f'stills_{VER}', exist_ok=True)
        for ts in sys.argv[2].split(','):
            t = float(ts); k = min(t, LEN - 0.2)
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
    ut = f'solsnu_{VER}.mp4'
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
