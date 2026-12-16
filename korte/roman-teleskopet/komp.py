"""Roman-teleskopet – stående reel 1080x1920.
python3 komp.py            -> hele filmen (roman_reel.mp4)
python3 komp.py 3,20,40    -> stillbilder i stills/ (tid i ferdig film)
"""
import sys, os, math, subprocess, json, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS = 1080, 1920, 25
T0 = 0.6                       # start i k.mov
KL = 84.24
SLUTT = 2.8                    # sluttkort
L = KL - T0 + SLUTT
N = int(round(L * FPS))
V = '/home/claude/videoer/_verktoy/'
FONT = V + 'ArchitectsDaughter-Norsk.ttf'; MONT = V + 'Montserrat-Black.ttf'; MONTX = V + 'Montserrat-ExtraBold.ttf'
GRONN = (110, 240, 74); GUL = (238, 228, 98)

# ---------- bilder
def last(n):
    a = cv2.cvtColor(cv2.imread(n), cv2.COLOR_BGR2RGB); return a
IMG = {k: last(k + '.jpg') for k in ['melkeveien', 'orion', 'carina', 'lmc', 'fornax', 'abell3128']}
def kb(img, p, z0, z1, c0, c1, mork=1.0):
    """Ken Burns: dekker 1080x1920; c = (x,y) i brøk av bildet, z = zoom (1 = dekker akkurat)."""
    h, w = img.shape[:2]; s0 = max(W / w, H / h)
    z = z0 + (z1 - z0) * p; s = s0 * z
    cx = (c0[0] + (c1[0] - c0[0]) * p) * w; cy = (c0[1] + (c1[1] - c0[1]) * p) * h
    cx = min(max(cx, W / 2 / s), w - W / 2 / s); cy = min(max(cy, H / 2 / s), h - H / 2 / s)
    M = np.float32([[s, 0, W / 2 - s * cx], [0, s, H / 2 - s * cy]])
    o = cv2.warpAffine(img, M, (W, H), flags=cv2.INTER_AREA if s < 1 else cv2.INTER_LINEAR)
    return o if mork == 1 else cv2.convertScaleAbs(o, alpha=mork)

# ---------- teleskopet (svart bakgrunn -> nøkkel)
class Vid:
    def __init__(s, f): s.cap = cv2.VideoCapture(f); s.n = -1; s.last = None; s.f = f
    def frame(s, k):
        if k < s.n: s.cap = cv2.VideoCapture(s.f); s.n = -1
        while s.n < k:
            ok, fr = s.cap.read(); s.n += 1
            if ok: s.last = cv2.cvtColor(fr, cv2.COLOR_BGR2RGB)
        return s.last
TEL = {1: Vid('tel1.mp4'), 2: Vid('tel2.mp4')}
def tele(dst, nr, lt, cy, bredde, alfa=1.0):
    fr = TEL[nr].frame(int(lt * FPS)); h, w = fr.shape[:2]
    s = bredde / w; fr = cv2.resize(fr, (int(w * s), int(h * s)), interpolation=cv2.INTER_AREA)
    a = np.clip((fr.max(2).astype(np.float32) - 6) / 18, 0, 1)
    a = cv2.GaussianBlur(a, (0, 0), 0.8) * alfa
    legg_rgb(dst, fr, a, (W - fr.shape[1]) // 2, int(cy - fr.shape[0] / 2))

def legg_rgb(dst, rgb, a, x, y):
    h, w = rgb.shape[:2]; x0, y0 = max(0, x), max(0, y); x1, y1 = min(W, x + w), min(H, y + h)
    if x1 <= x0 or y1 <= y0: return
    s = rgb[y0 - y:y1 - y, x0 - x:x1 - x].astype(np.float32); aa = a[y0 - y:y1 - y, x0 - x:x1 - x, None]
    r = dst[y0:y1, x0:x1].astype(np.float32); dst[y0:y1, x0:x1] = (r * (1 - aa) + s * aa).astype(np.uint8)
def legg(dst, rgba, x, y, alfa=1.0):
    legg_rgb(dst, rgba[..., :3], rgba[..., 3].astype(np.float32) / 255 * alfa, x, y)

# ---------- Ben (grønnskjerm)
BSK = 1.5; BCX = 560
def ben(fr, sk=BSK):
    f = fr[:, 20:].astype(np.int16)
    g = f[..., 1] - np.maximum(f[..., 0], f[..., 2])
    a = np.clip((70 - g) / 40, 0, 1).astype(np.float32)
    a = cv2.erode(a, np.ones((3, 3), np.uint8)); a = cv2.GaussianBlur(a, (0, 0), 0.8)
    sp = f.copy(); mx = np.maximum(sp[..., 0], sp[..., 2]); sp[..., 1] = np.minimum(sp[..., 1], mx + 8)  # despill
    rgb = np.clip(sp, 0, 255).astype(np.uint8)
    w, h = int(rgb.shape[1] * sk), int(rgb.shape[0] * sk)
    rgb = cv2.resize(rgb, (w, h), interpolation=cv2.INTER_LANCZOS4); a = cv2.resize(a, (w, h))
    bl = cv2.GaussianBlur(rgb, (0, 0), 1.2); rgb = cv2.addWeighted(rgb, 1.35, bl, -0.35, 0)   # litt skarphet
    return rgb, a, int(540 - BCX * sk), H - h

# ---------- tekst
def tekst(t, size=78, farge=(255, 255, 255), font=FONT, maxw=960, strek=7):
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
def tittel(t, size=84, farge=(255, 255, 255)):
    im = Image.fromarray(tekst(t, size, farge, MONT, 980, 8))
    glod = im.split()[3].filter(ImageFilter.GaussianBlur(14)); g = Image.new('RGBA', im.size, GRONN + (0,)); g.putalpha(glod.point(lambda v: int(v * 0.55)))
    out = Image.alpha_composite(g, im); return np.asarray(out)

# ---------- teksting (ord fordelt på talebitene)
SEG = [(0.88, 3.22, 'Visste du at det finnes liv på andre planeter?'), (3.64, 4.00, 'Æ kødder.'), (4.58, 5.10, 'Kanskje ikke?'),
       (5.54, 6.30, 'Eller kanskje det gjør det?'), (6.80, 10.84, 'Det er jo et av de store spørsmålene i kosmologien for tida.'),
       (11.52, 16.26, 'Og for å finne ut av det, må vi i hvert fall finne andre planeter.'),
       (16.76, 23.06, 'Og det har vi fått bedre mulighet til enn noen gang, ved hjelp av NASA sitt nye leketøy:'),
       (23.36, 26.88, 'romteleskopet Nancy Grace Roman,'), (27.36, 31.86, 'som nå henger 1.5 millioner kilometer over oss.'),
       (32.68, 35.92, 'Og forrige uke kom de første bildene.'), (36.64, 39.74, 'Speilet er omtrent like stort som Hubble sitt,'),
       (40.14, 45.78, 'og var et av to som et spionbyrå i USA bare ga bort.'),
       (46.44, 50.24, '«Hello there, we don\'t really need our mirrors. Do you guys want them at NASA?»'),
       (50.72, 56.32, 'Men Roman ser likevel 100 ganger større del av himmelen enn Hubble.'),
       (56.54, 62.82, 'Et av de første bildene er nettopp 300 millioner stjerner i midten av Melkeveien.'),
       (63.26, 69.98, 'Og når det ser så mange stjerner på en gang, kan det finne tusener på tusener av nye planeter.'),
       (70.52, 74.80, 'Også planeter uten sol, som bare driver alene der ute i verdensrommet.'), (75.16, 75.62, 'Spennende!'),
       (76.30, 77.88, 'Så: finnes det liv der ute?'), (78.30, 79.10, 'Ingen vet ennå.'),
       (79.46, 83.90, 'Men aldri har vi hatt et større og bedre leketøy til å finne ut av det.')]
BITER = []
for a, b, s in SEG:
    ord_ = s.split(); grp = []; cur = []
    for w_ in ord_:
        cur.append(w_)
        if len(cur) == 3 or w_[-1] in ',.?!:»': grp.append(' '.join(cur)); cur = []
    if cur: grp.append(' '.join(cur))
    tot = sum(len(g) + 3 for g in grp); t = a
    for g in grp:
        d = (b - a) * (len(g) + 3) / tot; BITER.append((t, t + d, g)); t += d
BIT_IMG = {}
def teksting(dst, k):
    for i, (a, b, g) in enumerate(BITER):
        nxt = BITER[i + 1][0] if i + 1 < len(BITER) else b + 0.3
        if a <= k < min(nxt, b + 0.35):
            if g not in BIT_IMG: BIT_IMG[g] = tekst(g, 86)
            im = BIT_IMG[g]; legg(dst, im, 0, 1560 - im.shape[0] // 2); return

# ---------- planeter
def planet(r, farge, rim=False):
    S2 = r * 2 + 40; im = np.zeros((S2, S2, 4), np.float32); yy, xx = np.mgrid[:S2, :S2] - S2 / 2
    d = np.sqrt(xx ** 2 + yy ** 2) / r; inne = d <= 1
    lys = np.clip(1 - ((xx + r * 0.45) ** 2 + (yy + r * 0.45) ** 2) / (2.2 * r * r), 0.12, 1)
    if rim: lys = np.clip(((d - 0.82) / 0.18), 0, 1) ** 2 * np.clip((xx - yy) / (1.4 * r), 0, 1) * 0.9 + 0.05
    for c in range(3): im[..., c] = farge[c] * lys
    im[..., 3] = np.clip((1 - d) * r / 1.2, 0, 1) * 255
    return im.astype(np.uint8)
FARGER = [(220, 150, 90), (120, 170, 230), (200, 200, 180), (230, 110, 80), (150, 210, 160), (240, 200, 120), (170, 140, 220), (110, 200, 230)]
POS = [(170, 470), (420, 420), (720, 450), (930, 560), (290, 680), (610, 640), (880, 760), (150, 800)]
PL = [planet(22 + (i * 7) % 26, FARGER[i]) for i in range(8)]
LONE = planet(95, (200, 215, 255), rim=True)

def pop(dst, spr, cx, cy, k, k0, alfa=1.0):
    q = (k - k0) / 0.3; s = 1.0 if q >= 1 else (0.3 + 0.95 * q if q < 0.8 else 1.06 - 0.3 * (q - 0.8))
    w = max(2, int(spr.shape[1] * s)); h = max(2, int(spr.shape[0] * s))
    legg(dst, cv2.resize(spr, (w, h)), int(cx - w / 2), int(cy - h / 2), alfa)

# ---------- scener (k-tid)
SC = [(0.6, 'orion'), (6.5, 'carina'), (16.5, 'lmc'), (23.2, 'TEL1'), (32.4, 'MONT'), (36.3, 'TEL2'), (46.2, 'MORK'),
      (50.5, 'MELK'), (63.0, 'PLAN'), (76.0, 'orion2'), (KL, 'SLUTT')]
BEN_PAA = {'orion', 'carina', 'lmc', 'TEL2', 'MORK', 'PLAN', 'orion2'}
TITLER = [(0.95, 6.5, 'Finnes det liv på andre planeter?', 300), (23.36, 32.4, 'Nancy Grace Roman Space Telescope', 300),
          (32.68, 36.3, 'De første bildene', 300),
          (38.4, 42.6, 'Speil: 2.4 m – som Hubble', 270), (42.7, 46.2, 'Gave fra et spionbyrå', 270),
          (51.3, 56.5, '100 × Hubbles synsfelt', 300), (56.6, 63.0, '300 millioner stjerner', 300),
          (66.6, 70.5, 'Tusener av nye planeter', 280), (70.6, 75.1, 'Planeter uten sol', 280),
          (76.9, 83.95, 'Finnes det liv der ute?', 300)]
TIMG = {}
def sc_at(k):
    i = 0
    for j, s in enumerate(SC):
        if s[0] <= k: i = j
    return i
def scene_bg(name, k, k0, k1):
    p = (k - k0) / max(0.1, k1 - k0); lt = k - k0
    if name == 'orion': return kb(IMG['orion'], p, 1.25, 1.45, (0.55, 0.45), (0.52, 0.42))
    if name == 'orion2': return kb(IMG['orion'], p, 1.5, 1.3, (0.5, 0.4), (0.52, 0.45))
    if name == 'carina': return kb(IMG['carina'], p, 1.3, 1.5, (0.45, 0.5), (0.5, 0.45))
    if name == 'lmc': return kb(IMG['lmc'], p, 1.4, 1.6, (0.5, 0.5), (0.45, 0.5))
    if name in ('TEL1', 'TEL2', 'MORK'):
        b = kb(IMG['abell3128'], p, 1.6, 1.75, (0.45, 0.45), (0.47, 0.47), 0.75)
        if name == 'TEL1': tele(b, 1, lt * 0.95, 900, 1500)
        if name == 'TEL2': tele(b, 2, min(9.0, lt * 0.92), 600, 1100)
        return b
    if name == 'MONT':
        seq = ['carina', 'lmc', 'fornax', 'abell3128', 'orion', 'melkeveien']; i = min(5, int(lt / 0.62))
        q = (lt - i * 0.62) / 0.62; return kb(IMG[seq[i]], q, 1.45, 1.55, (0.5, 0.5), (0.5, 0.5))
    if name == 'MELK': return kb(IMG['melkeveien'], p ** 0.8, 1.0, 3.2, (0.5, 0.5), (0.47, 0.52))
    if name == 'PLAN': return kb(IMG['fornax'], p, 1.3, 1.45, (0.35, 0.5), (0.38, 0.5), 0.8)
    return np.zeros((H, W, 3), np.uint8)

FADE = 0.3
def ben_alfa(k):
    i = sc_at(k); paa = SC[i][1] in BEN_PAA
    prev = SC[i - 1][1] in BEN_PAA if i > 0 else paa
    q = min(1, (k - SC[i][0]) / FADE) if i > 0 else 1
    return (1 if paa else 0) * q + (1 if prev else 0) * (1 - q)

LOGO = None
def logo():
    global LOGO
    if LOGO is None:
        im = Image.open(V + 'ben/ben-neon-transparent-1920.png').convert('RGBA'); im = im.crop(im.getbbox())
        h = 78; LOGO = np.asarray(im.resize((int(im.width * h / im.height), h), Image.LANCZOS))
    return LOGO

def sluttkort(lt):
    b = kb(IMG['abell3128'], lt / SLUTT, 1.75, 1.85, (0.47, 0.47), (0.48, 0.48), 0.55)
    ring = RINGF[min(len(RINGF) - 1, int(lt * FPS))]; legg(b, ring, 0, 420)
    if lt > 1.0:
        a = min(1, (lt - 1.0) / 0.4)
        legg(b, TIMG.setdefault('KmB', tittel('Kosmologi med Ben', 76)), 0, 1260, a)
        legg(b, TIMG.setdefault('jan', tekst('kommer i januar', 70, GUL)), 0, 1400, a)
    legg(b, TIMG.setdefault('kred', tekst('Bilder: NASA, STScI, Caltech/IPAC', 40, (200, 200, 200), strek=4)), 0, 1720)
    f = min(1, (SLUTT - lt) / 0.4); return cv2.convertScaleAbs(b, alpha=f) if f < 1 else b
RINGF = None
def ring():
    global RINGF
    p = subprocess.run(['ffmpeg', '-v', 'error', '-c:v', 'libvpx-vp9', '-i', V + 'ben/ben-ring-intro-16x9-transparent.webm',
                        '-vf', 'crop=1080:1080:420:0,fps=25', '-f', 'rawvideo', '-pix_fmt', 'rgba', '-'], capture_output=True).stdout
    RINGF = np.frombuffer(p, np.uint8).reshape(-1, 1080, 1080, 4)

def komponer(k, fr):
    if k >= KL: return sluttkort(k - KL)
    i = sc_at(k); name, k0 = SC[i][1], SC[i][0]; k1 = SC[i + 1][0]
    out = scene_bg(name, k, k0, k1).copy()
    if i > 0 and k - k0 < 0.25 and name != 'MONT':          # kort kryssfade mellom bakgrunner
        pv = scene_bg(SC[i - 1][1], k, SC[i - 1][0], k0); q = (k - k0) / 0.25
        out = cv2.addWeighted(pv, 1 - q, out, q, 0)
    if name == 'PLAN':
        for j in range(8):
            t0 = 66.7 + j * 0.16
            if t0 <= k < 70.5: pop(out, PL[j], *POS[j], k, t0, min(1, (70.5 - k) / 0.3))
        if k >= 70.5:
            q = (k - 70.5) / 5.4; pop(out, LONE, -120 + 1320 * q, 620 + 60 * math.sin(q * 2), 99, 0, min(1, (k - 70.5) / 0.3))
    ba = ben_alfa(k)
    if ba > 0.01:
        sk = BSK * (1 + 0.12 * min(1, max(0, (k - 46.3) / 0.6))) if name == 'MORK' else BSK
        rgb, a, x, y = ben(fr, sk); legg_rgb(out, rgb, a * ba, x, y)
    for a0, a1, t, y in TITLER:
        if a0 <= k < a1:
            if t not in TIMG: TIMG[t] = tittel(t)
            im = TIMG[t]; legg(out, im, 0, y - im.shape[0] // 2, min(1, (k - a0) / 0.25, (a1 - k) / 0.25))
    teksting(out, k)
    legg(out, logo(), 44, 120)
    return out

if __name__ == '__main__':
    ring()
    if len(sys.argv) > 1:
        os.makedirs('stills', exist_ok=True)
        for ts in sys.argv[1].split(','):
            t = float(ts); k = t + T0
            r = subprocess.run(['ffmpeg', '-v', 'error', '-ss', f'{min(k, KL - 0.05):.3f}', '-i', 'opptak/k.mov', '-frames:v', '1', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True).stdout
            fr = np.frombuffer(r, np.uint8).reshape(720, 1280, 3)
            cv2.imwrite(f'stills/{t:06.2f}.jpg', cv2.cvtColor(komponer(k, fr), cv2.COLOR_RGB2BGR), [cv2.IMWRITE_JPEG_QUALITY, 90])
        sys.exit()
    src = subprocess.Popen(['ffmpeg', '-v', 'error', '-ss', str(T0), '-i', 'opptak/k.mov', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
    fl = (f'[1:a]atrim={T0}:{KL},asetpts=PTS-STARTPTS,highpass=f=80,loudnorm=I=-14:TP=-1.5,aresample=48000[v];'
          f'[2:a]adelay={int((KL - T0) * 1000)}|{int((KL - T0) * 1000)},volume=0.9,aresample=48000[r];'
          f'[3:a]volume=0.35,adelay={int((23.2 - T0) * 1000)}|{int((23.2 - T0) * 1000)}[s1];'
          f'[3:a]volume=0.35,adelay={int((50.5 - T0) * 1000)}|{int((50.5 - T0) * 1000)}[s2];'
          f'[4:a]volume=0.3,adelay={int((66.7 - T0) * 1000)}|{int((66.7 - T0) * 1000)}[p1];'
          f'[v][r][s1][s2][p1]amix=inputs=5:normalize=0:duration=longest,atrim=0:{L}[a]')
    enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                            '-i', 'opptak/k.mov', '-i', V + 'ben/intro-ring.wav', '-i', V + 'lyd/svisj.wav', '-i', V + 'lyd/pop.wav',
                            '-filter_complex', fl, '-map', '0:v', '-map', '[a]', '-c:v', 'libx264', '-crf', '16', '-preset', 'slow',
                            '-profile:v', 'high', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '256k', '-movflags', '+faststart', '-t', f'{L:.2f}',
                            'roman_reel.mp4'], stdin=subprocess.PIPE)
    fr = None
    for n in range(N):
        k = T0 + n / FPS
        if k < KL:
            b = src.stdout.read(1280 * 720 * 3)
            if len(b) == 1280 * 720 * 3: fr = np.frombuffer(b, np.uint8).reshape(720, 1280, 3)
        enc.stdin.write(np.ascontiguousarray(komponer(k, fr)).tobytes())
        if n % 250 == 0: print(f'{n / FPS:.0f}s', flush=True)
    enc.stdin.close(); enc.wait(); print('ferdig')
