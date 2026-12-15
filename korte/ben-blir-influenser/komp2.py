"""Ben blir influenser v2: fra Sequence 02_1 (Ben nøklet på svart), 1:1.
Bruk: python3 komp2.py            -> hele filmen
      python3 komp2.py 5,40.3,77  -> stillbilder i stills/
"""
import json, subprocess, sys, os, math, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont

S = 1080; FPS = 25
LB = 102.76                 # lengde på opptaket
TOUT = 102.7               # outro starter
RING = 5.05
L = TOUT + RING
N = int(round(L * FPS))
V = '/home/claude/videoer/_verktoy/'
BG = 'bg/'; FB = '../fbintro/'
TR = 0.5                    # overgangslengde

# layout for Ben: (skala, senter-x)
MIDT = (0.9, 540); INTRO = (0.8, 540); HOY = (0.74, 705); VEN = (0.74, 375); EIN = (0.72, 540); KORT = (0.64, 540)
# (start, fil, offset, layout, overgang inn)
SEG = [
    (0.0,   'STARS', 0, INTRO, None),
    (13.3,  FB + 'C.mp4', 0, MIDT, 'iris'),
    (27.3,  BG + 'D2.mp4', 0, HOY, 'zoom'),
    (38.1,  BG + 'E1.mp4', 0, HOY, 'whip'),
    (47.27, BG + 'M1.mp4', 0, HOY, 'glitch'),
    (51.32, BG + 'E2.mp4', 0, VEN, 'zoom'),
    (53.42, BG + 'F.mp4', 0, HOY, 'whip'),
    (59.12, BG + 'M2.mp4', 0, HOY, 'glitch'),
    (63.5,  BG + 'G1b.mp4', 0, KORT, 'flash'),
    (70.5,  BG + 'G2.mp4', 0, VEN, 'whip'),
    (75.5,  BG + 'EIN.mp4', 0, EIN, 'iris'),
    (82.8,  BG + 'H.mp4', 0, VEN, 'zoom'),
    (88.9,  BG + 'I.mp4', 0, HOY, 'whip'),
    (98.4,  'STARS', 98.4, MIDT, 'flash'),
]
SFX = {'whip': 0.30, 'zoom': 0.30, 'iris': 0.22}

def ease(p): p = min(1, max(0, p)); return p * p * (3 - 2 * p)

def seg_at(t):
    i = 0
    for k, s in enumerate(SEG):
        if s[0] <= t: i = k
    return i

def layout(t):
    i = seg_at(t); a = SEG[i]
    if i == 0 or a[4] is None: return a[3]
    p = ease((t - a[0]) / (TR + 0.15)); s0, x0 = SEG[i - 1][3]; s1, x1 = a[3]
    return (s0 + (s1 - s0) * p, x0 + (x1 - x0) * p)

# --- grønn flimring (mindre enn før)
GR = [(0, 2.6), (2.95, 3.08), (3.55, 3.7), (4.6, 4.68), (6.1, 6.16), (9.45, 9.52),
      (101.25, 101.33), (101.95, 102.06)]
def gronn(t): return any(a <= t < b for a, b in GR)
def glitchpunkt(t): return any(abs(t - a) < 0.045 or abs(t - b) < 0.045 for a, b in GR[1:])
BORTE = (102.42, 102.7)     # Ben flimrer bort

# --- REC-ramme
REC = [(0, 13.3), (98.4, TOUT)]
def rec_paa(t): return any(a <= t < b for a, b in REC)
MONT = V + 'Montserrat-Black.ttf'; MONTX = V + 'Montserrat-ExtraBold.ttf'; FONT = V + 'ArchitectsDaughter-Norsk.ttf'
def lag_ramme():
    im = Image.new('RGBA', (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    m, ln, w = 34, 92, 7; c = (255, 255, 255, 230)
    for (x, y, dx, dy) in [(m, m, 1, 1), (S - m, m, -1, 1), (m, S - m, 1, -1), (S - m, S - m, -1, -1)]:
        d.line([(x, y), (x + dx * ln, y)], fill=c, width=w); d.line([(x, y), (x, y + dy * ln)], fill=c, width=w)
    f = ImageFont.truetype(MONTX, 40)
    d.text((112, 62), 'REC', font=f, fill=(255, 255, 255, 240))
    return np.asarray(im)
RAMME = lag_ramme(); FTC = ImageFont.truetype(MONTX, 34)
def timecode(t):
    im = Image.new('RGBA', (300, 50), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    tt = t if t < 50 else t - 98.4 + 13.3
    s = f'00:{int(tt)//60:02d}:{int(tt)%60:02d}:{int((tt % 1) * FPS):02d}'
    d.text((300 - FTC.getlength(s), 4), s, font=FTC, fill=(255, 255, 255, 230)); return np.asarray(im)

# --- tekst og tittel
def tekstbilde(tekst, size=60, maxw=940):
    f = ImageFont.truetype(FONT, size); ord_ = tekst.split(); linjer = []; cur = ''
    for w in ord_:
        prov = (cur + ' ' + w).strip()
        if f.getlength(prov) > maxw and cur: linjer.append(cur); cur = w
        else: cur = prov
    linjer.append(cur); lh = int(size * 1.25); H = lh * len(linjer) + 20
    im = Image.new('RGBA', (S, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for i, l in enumerate(linjer):
        d.text(((S - f.getlength(l)) / 2, 10 + i * lh), l, font=f, fill=(255, 255, 255, 255), stroke_width=6, stroke_fill=(0, 0, 0, 255))
    return np.asarray(im)
def tittelbilde():
    im = Image.new('RGBA', (S, 220), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    logo = Image.open(V + 'ben/ben-neon-transparent-1920.png').convert('RGBA'); logo = logo.crop(logo.getbbox())
    h = 140; logo = logo.resize((int(logo.width * h / logo.height), h), Image.LANCZOS)
    f = ImageFont.truetype(MONT, 76); txt = 'blir influenser'; tw = f.getlength(txt); gap = 22
    x0 = (S - (logo.width + gap + tw)) / 2
    im.alpha_composite(logo, (int(x0), 30))
    d.text((x0 + logo.width + gap, 58), txt, font=f, fill=(255, 255, 255, 255), stroke_width=5, stroke_fill=(0, 0, 0, 255))
    return np.asarray(im)
TB = [(a, b, tekstbilde(s)) for a, b, s in json.load(open('tekst_s.json'))]
TITTEL = tittelbilde(); T0, T1 = 3.1, 12.9
lg = Image.open(V + 'ben/ben-ring-stjerner.png').convert('RGBA'); lg = lg.resize((150, int(lg.height * 150 / lg.width)), Image.LANCZOS)
LOGO = np.asarray(lg)

def legg(dst, rgba, x, y, alfa=1.0):
    h, w = rgba.shape[:2]; x0, y0 = max(0, x), max(0, y); x1, y1 = min(dst.shape[1], x + w), min(dst.shape[0], y + h)
    if x1 <= x0 or y1 <= y0: return
    src = rgba[y0 - y:y1 - y, x0 - x:x1 - x]; a = src[..., 3:4].astype(np.float32) / 255 * alfa
    reg = dst[y0:y1, x0:x1]; dst[y0:y1, x0:x1] = (reg * (1 - a) + src[..., :3] * a).astype(np.uint8)


# --- formler når «fysikken» sies
FST = 31.1; FSLUTT = 33.75
def formelbilde(txt, farge, size):
    f = ImageFont.truetype(FONT, size); w = int(f.getlength(txt)) + 40
    im = Image.new('RGBA', (w, int(size * 1.6)), (0, 0, 0, 0))
    ImageDraw.Draw(im).text((20, 8), txt, font=f, fill=farge, stroke_width=5, stroke_fill=(0, 0, 0, 255))
    return im
FORMLER = []
for k, (txt, x, y, farge, vinkel, size) in enumerate([
        ('F = ma', 520, 80, (236, 239, 230, 255), -6, 78),
        ('p = mv', 420, 200, (238, 228, 98, 255), 4, 70),
        ('E = mc²', 690, 195, (110, 240, 74, 255), 5, 82),
        ('F = GMm/r²', 440, 295, (86, 215, 184, 255), -3, 66)]):
    im = formelbilde(txt, farge, size).rotate(vinkel, expand=True, resample=Image.BICUBIC)
    FORMLER.append((FST + 0.2 * k, x, y, im))
def formler(ut, t):
    if not (FST <= t < FSLUTT): return
    ut_a = min(1, (FSLUTT - t) / 0.4)
    for t0, x, y, im in FORMLER:
        if t < t0: continue
        q = (t - t0) / 0.28
        s = 1.0 if q >= 1 else (0.3 + 0.95 * q if q < 0.8 else 1.06 - 0.3 * (q - 0.8))
        w, h = max(2, int(im.width * s)), max(2, int(im.height * s))
        a = np.asarray(im.resize((w, h), Image.BICUBIC))
        legg(ut, a, int(x + (im.width - w) / 2), int(y + (im.height - h) / 2), ut_a)


# --- Tenkeren og 42 (på «de store spørsmålene»), Big Bang-smell
_tk = Image.open('tenkeren.png').convert('RGBA'); _h = 330
TENK = _tk.resize((int(_tk.width * _h / _tk.height), _h), Image.LANCZOS)
TK0, TK1, T42 = 33.72, 37.7, 34.35
def _42():
    f = ImageFont.truetype(MONT, 150); im = Image.new('RGBA', (300, 210), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.text((20, 10), '42', font=f, fill=(238, 228, 98, 255), stroke_width=7, stroke_fill=(0, 0, 0, 255)); return im
TALL42 = _42()
def pop(im, t, t0, x, y, alfa, dst):
    q = (t - t0) / 0.3
    s = 1.0 if q >= 1 else (0.3 + 0.95 * q if q < 0.8 else 1.06 - 0.3 * (q - 0.8))
    w, h = max(2, int(im.width * s)), max(2, int(im.height * s))
    legg(dst, np.asarray(im.resize((w, h), Image.BICUBIC)), int(x + (im.width - w) / 2), int(y + (im.height - h) / 2), alfa)
def tenker(bg, t):
    if not (TK0 <= t < TK1): return
    al = min(1, (TK1 - t) / 0.4)
    pop(TENK, t, TK0, 480, 18, al, bg)
    if t >= T42: pop(TALL42, t, T42, 790, 190, al, bg)
TBB = 52.55; BBX, BBY = 830, 330
_rng = np.random.default_rng(7); GNIST = [(_rng.uniform(0, 2 * math.pi), _rng.uniform(250, 620), _rng.uniform(2, 5)) for _ in range(46)]
def bigbang(bg, t):
    q = t - TBB
    if not (0 <= q < 1.3): return bg
    lag = np.zeros((S, S, 3), np.float32)
    inten = min(1, q / 0.08) * math.exp(-max(0, q - 0.08) * 3.0)
    r = 40 + 380 * (1 - math.exp(-q * 5))
    yy, xx = np.ogrid[:S, :S]; d2 = ((xx - BBX) ** 2 + (yy - BBY) ** 2) / (r * 0.45) ** 2
    g = np.exp(-d2) * inten
    lag += g[..., None] * np.array([255, 235, 170], np.float32) * 1.6
    ring = np.zeros((S, S), np.uint8); cv2.circle(ring, (BBX, BBY), int(r * 1.25), 255, 10, cv2.LINE_AA)
    ring = cv2.GaussianBlur(ring, (0, 0), 6).astype(np.float32) / 255 * inten
    lag += ring[..., None] * np.array([255, 190, 90], np.float32) * 1.4
    gn = np.zeros((S, S, 3), np.uint8)
    for v, fart, b in GNIST:
        d = fart * (1 - math.exp(-q * 3)); d0 = max(0, d - 60)
        p1 = (int(BBX + d0 * math.cos(v)), int(BBY + d0 * math.sin(v))); p2 = (int(BBX + d * math.cos(v)), int(BBY + d * math.sin(v)))
        c = int(255 * max(0, 1 - q / 1.2)); cv2.line(gn, p1, p2, (c, int(c * 0.85), int(c * 0.5)), int(b), cv2.LINE_AA)
    lag += cv2.GaussianBlur(gn, (0, 0), 1.5).astype(np.float32) + gn
    return cv2.add(bg, np.clip(lag, 0, 255).astype(np.uint8))

# --- bakgrunner
STJ = cv2.cvtColor(cv2.imread(FB + 'stars.png'), cv2.COLOR_BGR2RGB)
def stjerner(t):
    z = 1.0 + 0.012 * t; M = cv2.getRotationMatrix2D((540, 540), 0.15 * t, z)
    return cv2.warpAffine(STJ, M, (S, S), borderMode=cv2.BORDER_REFLECT)
class Kilde:
    def __init__(self, f, off):
        self.f, self.off, self.cap, self.n, self.last = f, off, None, -1, None
    def frame(self, lt):
        if self.f == 'STARS': return stjerner(self.off + lt)
        k = int(round(lt * FPS))
        if self.cap is None or k < self.n or k > self.n + 50:
            self.cap = cv2.VideoCapture(self.f); self.cap.set(cv2.CAP_PROP_POS_FRAMES, k); self.n = k - 1
        while self.n < k:
            ok, fr = self.cap.read(); self.n += 1
            if ok: self.last = cv2.cvtColor(fr, cv2.COLOR_BGR2RGB)
        if self.last is None: self.last = np.zeros((S, S, 3), np.uint8)
        return self.last
KILDER = [Kilde(s[1], s[2]) for s in SEG]

GRONN = (59, 150, 5); NEON = (110, 240, 74)
def overgang(typ, A, B, p, n):
    e = ease(p)
    if typ == 'iris':
        r = int(e * 820); m = np.zeros((S, S), np.uint8); cv2.circle(m, (540, 430), r, 255, -1, cv2.LINE_AA)
        a = (m.astype(np.float32) / 255)[..., None]; o = (B * a + A * (1 - a)).astype(np.uint8)
        g = np.zeros_like(o); cv2.circle(g, (540, 430), r, NEON, 26, cv2.LINE_AA); g = cv2.GaussianBlur(g, (0, 0), 9)
        o = cv2.add(o, g); cv2.circle(o, (540, 430), r, NEON, 7, cv2.LINE_AA); return o
    if typ == 'zoom':
        z = 1 + 0.7 * e; M = cv2.getRotationMatrix2D((540, 540), 0, z); a = cv2.warpAffine(A, M, (S, S))
        a = cv2.GaussianBlur(a, (0, 0), 1 + 8 * e); a = cv2.convertScaleAbs(a, alpha=1 - 0.5 * e)
        s = 0.1 + 0.9 * e; w = max(2, int(S * s)); b = cv2.resize(B, (w, w), interpolation=cv2.INTER_AREA)
        x = (S - w) // 2; y = max(0, int((380 - w / 2) * (1 - e))); o = a.copy(); o[y:y + w, x:x + w] = b
        if s < 0.99: cv2.rectangle(o, (x, y), (x + w, y + w), NEON, 6, cv2.LINE_AA)
        return o
    if typ == 'whip':
        sh = int(e * S); o = np.empty_like(A); o[:, :S - sh] = A[:, sh:]; o[:, S - sh:] = B[:, :sh]
        k = int(1 + 140 * math.sin(math.pi * p)); return cv2.blur(o, (k, 1)) if k > 1 else o
    if typ == 'glitch':
        o = (A if p < 0.5 else B).copy(); amp = math.sin(math.pi * p)
        rng = np.random.default_rng(n)
        for _ in range(int(10 * amp) + 1):
            y = int(rng.integers(0, S - 40)); h = int(rng.integers(10, 80)); dx = int(rng.integers(-90, 90) * amp)
            o[y:y + h] = np.roll(o[y:y + h], dx, 1)
        d = int(24 * amp); o[..., 0] = np.roll(o[..., 0], d, 1); o[..., 2] = np.roll(o[..., 2], -d, 1)
        return cv2.add(o, np.full_like(o, int(50 * amp)))
    if typ == 'flash':
        o = cv2.addWeighted(A, 1 - e, B, e, 0); return cv2.add(o, np.full_like(o, int(235 * math.sin(math.pi * p))))
    return B

def bakgrunn(t, n):
    i = seg_at(t); s = SEG[i]; B = KILDER[i].frame(t - s[0])
    if s[4] and t < s[0] + TR and i > 0:
        A = KILDER[i - 1].frame(t - SEG[i - 1][0]); return overgang(s[4], A, B, (t - s[0]) / TR, n)
    return B

# --- Ben: maske fra rembg (hver 2. rute) + lysnøkkel
_rb = None
def maske(n, fr):
    p = f'mask/{n - n % 2:05d}.png'; q = f'mask/{n - n % 2 + 2:05d}.png'
    if os.path.exists(p):
        m = cv2.imread(p, 0).astype(np.float32)
        if n % 2 and os.path.exists(q): m = (m + cv2.imread(q, 0)) / 2
        return m / 255
    global _rb
    from rembg import new_session, remove
    if _rb is None: _rb = new_session('u2net_human_seg')
    return np.asarray(remove(cv2.resize(fr, (640, 360)), session=_rb, only_mask=True, post_process_mask=False)).astype(np.float32) / 255

def ben_lag(fr, m, sc):
    W, H = int(round(1920 * sc)), int(round(1080 * sc))
    f = cv2.resize(fr, (W, H), interpolation=cv2.INTER_AREA); m = cv2.resize(m, (W, H))
    l = f.max(2).astype(np.float32)
    lk = np.clip((l - 9) / 12, 0, 1); hi = np.clip((l - 55) / 25, 0, 1)
    inner = cv2.erode((m > 0.5).astype(np.uint8), np.ones((11, 11), np.uint8)).astype(np.float32)
    outer = cv2.GaussianBlur(cv2.dilate((m > 0.25).astype(np.uint8), np.ones((9, 9), np.uint8)).astype(np.float32), (0, 0), 3)
    a = np.maximum(np.maximum(inner, lk * outer), hi)
    a = cv2.GaussianBlur(a, (0, 0), 0.9)
    return f, a

def komponer(n, fr):
    t = n / FPS
    if t >= TOUT:
        ut = stjerner(98.4 + (t - 98.4))
        return ut
    bg = np.empty((S, S, 3), np.uint8); bg[:] = GRONN
    if not gronn(t): bg = bakgrunn(t, n).copy(); tenker(bg, t); bg = bigbang(bg, t)
    sc, cx = layout(t)
    f, a = ben_lag(fr, maske(n, fr), sc)
    if BORTE[0] <= t:                                 # flimrer bort
        q = (t - BORTE[0]) / (BORTE[1] - BORTE[0]); a = a * (0 if (n % 2 == 0 or q > 0.6) else 0.6)
    H, W = f.shape[:2]; x0 = int(round(cx - W / 2)); y0 = S - H
    xa, xb = max(0, x0), min(S, x0 + W)
    reg = bg[y0:S, xa:xb].astype(np.float32); aa = a[:, xa - x0:xb - x0, None]; ff = f[:, xa - x0:xb - x0]
    bg[y0:S, xa:xb] = (reg * (1 - aa) + ff * aa).astype(np.uint8)
    ut = bg
    if glitchpunkt(t) or (BORTE[0] <= t < BORTE[1]):
        ut = ut.copy(); ut[..., 0] = np.roll(ut[..., 0], 14, 1); ut[..., 2] = np.roll(ut[..., 2], -14, 1); ut = cv2.add(ut, np.full_like(ut, 35))
    if rec_paa(t):
        legg(ut, RAMME, 0, 0)
        if int(t * 2) % 2 == 0: cv2.circle(ut, (88, 86), 15, (235, 30, 30), -1, cv2.LINE_AA)
        tc = timecode(t); legg(ut, tc, S - 300 - 70, 62)
    elif not (T0 <= t < T1) and not (63.5 <= t < 70.5):
        legg(ut, LOGO, S - 150 - 24, 22)
    if T0 <= t < T1 and not gronn(t):
        legg(ut, TITTEL, 0, 120, min(1, (t - T0) / 0.3, (T1 - t) / 0.4))
    formler(ut, t)
    for a0, a1, im in TB:
        if a0 <= t < a1: legg(ut, im, 0, S - im.shape[0] - 46)
    return ut

# --- outro-ringen (gjennomsiktig webm)
def ringrammer():
    p = subprocess.run(['ffmpeg', '-v', 'error', '-c:v', 'libvpx-vp9', '-i', V + 'ben/ben-ring-intro-16x9-transparent.webm',
                        '-vf', 'crop=1080:1080:420:0,fps=25', '-f', 'rawvideo', '-pix_fmt', 'rgba', '-'], capture_output=True).stdout
    return np.frombuffer(p, np.uint8).reshape(-1, S, S, 4)
RINGF = None
def outro(n, ut):
    global RINGF
    if RINGF is None: RINGF = ringrammer()
    t = n / FPS; k = min(len(RINGF) - 1, int((t - TOUT) * FPS)); legg(ut, RINGF[k], 0, 0)
    fade = min(1, (L - t) / 0.45); return cv2.convertScaleAbs(ut, alpha=fade) if fade < 1 else ut

def les(n):
    r = subprocess.run(['ffmpeg', '-v', 'error', '-ss', f'{n / FPS:.3f}', '-i', 's.mp4', '-frames:v', '1', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True).stdout
    return np.frombuffer(r, np.uint8).reshape(1080, 1920, 3)

if len(sys.argv) > 1:
    os.makedirs('stills', exist_ok=True)
    for ts in sys.argv[1].split(','):
        n = int(round(float(ts) * FPS)); t = n / FPS
        ut = komponer(n, les(min(n, int(LB * FPS) - 1))) if t < TOUT else outro(n, stjerner(t))
        cv2.imwrite(f'stills/{float(ts):06.2f}.jpg', cv2.cvtColor(ut, cv2.COLOR_RGB2BGR), [cv2.IMWRITE_JPEG_QUALITY, 88])
    sys.exit()

# --- full film
src = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', 's.mp4', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
lyd = ['-i', 's.mp4', '-i', V + 'ben/intro-ring.wav', '-i', V + 'lyd/svisj.wav', '-i', V + 'lyd/pop.wav', '-i', 'boom.wav']
fl = [f'[1:a]atrim=0:{LB},highpass=f=80,loudnorm=I=-14:TP=-1.5,afade=t=out:st={LB - 0.25}:d=0.25,aresample=48000[v]',
      f'[2:a]adelay={int(TOUT * 1000)}|{int(TOUT * 1000)},volume=0.9,aresample=48000[r]']
mix = ['[v]', '[r]']
for k, s in enumerate(SEG):
    if s[4] in SFX:
        fl.append(f'[3:a]volume={SFX[s[4]]},adelay={int(s[0] * 1000)}|{int(s[0] * 1000)},aresample=48000[s{k}]'); mix.append(f'[s{k}]')
for k, (t0, *_r) in enumerate(FORMLER):
    fl.append(f'[4:a]volume=0.22,adelay={int(t0 * 1000)}|{int(t0 * 1000)},aresample=48000[p{k}]'); mix.append(f'[p{k}]')
for k, tt in enumerate((TK0, T42)):
    fl.append(f'[4:a]volume=0.22,adelay={int(tt * 1000)}|{int(tt * 1000)},aresample=48000[q{k}]'); mix.append(f'[q{k}]')
fl.append(f'[5:a]volume=0.4,adelay={int(TBB * 1000)}|{int(TBB * 1000)},aresample=48000[bb]'); mix.append('[bb]')
fl.append(''.join(mix) + f'amix=inputs={len(mix)}:normalize=0:duration=longest,atrim=0:{L}[a]')
for k, (t0, *_r) in enumerate(FORMLER):
    pass
enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{S}x{S}', '-r', str(FPS), '-i', '-'] + lyd +
                       ['-filter_complex', ';'.join(fl), '-map', '0:v', '-map', '[a]', '-c:v', 'libx264', '-crf', '19', '-preset', 'medium',
                        '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', '-t', f'{L}', 'ben_blir_influenser_v2.mp4'], stdin=subprocess.PIPE)
nB = int(round(LB * FPS)); fr = None
for n in range(N):
    if n < nB:
        b = src.stdout.read(1080 * 1920 * 3)
        if len(b) == 1080 * 1920 * 3: fr = np.frombuffer(b, np.uint8).reshape(1080, 1920, 3)
    t = n / FPS
    ut = komponer(n, fr) if t < TOUT else outro(n, stjerner(t))
    enc.stdin.write(np.ascontiguousarray(ut).tobytes())
    if n % 250 == 0: print(f'{t:.0f}s', flush=True)
enc.stdin.close(); enc.wait(); print('ferdig')
