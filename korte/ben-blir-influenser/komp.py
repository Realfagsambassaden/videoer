"""Ben blir influenser: grønnskjerm 1:1 med bakgrunnsklipp, flimmer, tittel, logo og teksting."""
import json, subprocess, numpy as np, cv2, random
from PIL import Image, ImageDraw, ImageFont

S = 1080; FPS = 25; L = 104.45; N = int(L * FPS)
V = '/home/claude/videoer/_verktoy/'
SKALA = 0.9

# --- bakgrunnsplan (start, slutt, fil, offset i fila)
BG = [(0, 13.4, 'stars_a.mp4', 0), (13.4, 27.4, 'C.mp4', 0), (27.4, 38.2, 'D.mp4', 0), (38.2, 47.35, 'E1.mp4', 0),
      (47.35, 51.4, 'M1.mp4', 0), (51.4, 53.5, 'E2.mp4', 0), (53.5, 59.2, 'F.mp4', 0), (59.2, 64.0, 'M2.mp4', 0),
      (64.0, 73.0, 'G1.mp4', 0), (73.0, 76.0, 'G2.mp4', 0), (76.0, 90.5, 'H.mp4', 0), (90.5, 100.0, 'I.mp4', 0), (100.0, L, 'stars_a.mp4', 5)]

# --- flimmer: tidsrom der rå grønnskjerm vises
random.seed(7)
gronn = [(0, 3.0)]
t = 3.0
while t < 13.4:                       # start: mest grønt, så mer og mer stjerner
    p = (t - 3.0) / 10.4
    on = random.uniform(0.05, 0.35) * (1 - p) + 0.02
    off = random.uniform(0.08, 0.5) * (0.3 + 2.5 * p)
    gronn.append((t, t + on)); t += on + off
for a in (9.4, 9.55, 11.7, 11.82, 12.05):   # ekstra flimmer når brillene fomles med
    gronn.append((a, a + 0.07))
t = 101.6
while t < L:                          # slutten: flimrer ut igjen
    p = (t - 101.6) / 2.4
    on = random.uniform(0.05, 0.2) * (0.3 + 3 * p); off = random.uniform(0.08, 0.4) * (1 - p) + 0.02
    gronn.append((t, t + on)); t += on + off
gronn.append((103.95, L))
def er_gronn(t): return any(a <= t < b for a, b in gronn)
def glitch(t):
    return any(abs(t - a) < 0.045 or abs(t - b) < 0.045 for a, b in gronn if 2.9 < a < 103.9)

# --- tekst
FONT = V + 'ArchitectsDaughter-Norsk.ttf'; MONT = V + 'Montserrat-Black.ttf'
def tekstbilde(tekst, size=60, maxw=960):
    f = ImageFont.truetype(FONT, size)
    ord_ = tekst.split(); linjer = []; cur = ''
    for w in ord_:
        prov = (cur + ' ' + w).strip()
        if f.getlength(prov) > maxw and cur: linjer.append(cur); cur = w
        else: cur = prov
    linjer.append(cur)
    lh = int(size * 1.25); H = lh * len(linjer) + 20
    im = Image.new('RGBA', (S, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for i, ln in enumerate(linjer):
        w = f.getlength(ln); d.text(((S - w) / 2, 10 + i * lh), ln, font=f, fill=(255, 255, 255, 255), stroke_width=6, stroke_fill=(0, 0, 0, 255))
    return np.asarray(im)

def tittelbilde():
    im = Image.new('RGBA', (S, 260), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    logo = Image.open(V + 'ben/ben-neon-transparent-1920.png').convert('RGBA')
    bb = logo.getbbox(); logo = logo.crop(bb); h = 170; logo = logo.resize((int(logo.width * h / logo.height), h), Image.LANCZOS)
    f = ImageFont.truetype(MONT, 92); txt = 'blir influenser'; tw = f.getlength(txt)
    gap = 26; total = logo.width + gap + tw; x0 = (S - total) / 2
    im.alpha_composite(logo, (int(x0), 40))
    d.text((x0 + logo.width + gap, 72), txt, font=f, fill=(255, 255, 255, 255), stroke_width=5, stroke_fill=(0, 0, 0, 255))
    return np.asarray(im)

TXT = json.load(open('tekst.json'))
TB = [(a, b, tekstbilde(s)) for a, b, s in TXT]
TITTEL = tittelbilde(); T0, T1 = 3.2, 12.9
lg = Image.open(V + 'ben/ben-ring-stjerner.png').convert('RGBA'); lg = lg.resize((150, int(lg.height * 150 / lg.width)), Image.LANCZOS)
LOGO = np.asarray(lg)

def legg(dst, rgba, x, y, alfa=1.0):
    h, w = rgba.shape[:2]; h = min(h, dst.shape[0] - y); w = min(w, dst.shape[1] - x)
    if h <= 0 or w <= 0: return
    a = (rgba[:h, :w, 3:4].astype(np.float32) / 255) * alfa
    dst[y:y + h, x:x + w] = (dst[y:y + h, x:x + w] * (1 - a) + rgba[:h, :w, :3] * a).astype(np.uint8)

# --- nøkkel (myk, tåler ujevn grønn)
def nokkel(rgb):
    r, g, b = [rgb[..., i].astype(np.int16) for i in range(3)]
    m = np.maximum(r, b); gr = g - m
    a = 1 - np.clip((gr - 18) / 40.0, 0, 1)
    a = cv2.GaussianBlur(cv2.erode(a.astype(np.float32), np.ones((3, 3), np.uint8)), (0, 0), 0.9)
    g2 = np.minimum(g, ((r + b) // 2 * 0.55 + m * 0.45).astype(np.int16))
    return np.stack([r, g2, b], -1).clip(0, 255).astype(np.uint8), a

# --- kilder
src = subprocess.Popen(['ffmpeg', '-v', 'error', '-ss', '0.16', '-t', str(L), '-i', 'intro.mp4', '-vf', 'crop=1080:1080:420:0', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{S}x{S}', '-r', str(FPS), '-i', '-',
                        '-t', str(L), '-i', 'intro.mp4', '-map', '0:v', '-map', '1:a', '-af', f'highpass=f=80,loudnorm=I=-14:TP=-1.5,afade=t=out:st={L-0.6}:d=0.6',
                        '-c:v', 'libx264', '-crf', '19', '-preset', 'medium', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', 'ben_blir_influenser.mp4'], stdin=subprocess.PIPE)
cap = {}; cur_bg = None
def bgframe(t):
    global cur_bg
    for a, b, f, off in BG:
        if a <= t < b:
            if cur_bg is None or cur_bg[0] != (a, f):
                c = cv2.VideoCapture(f); c.set(cv2.CAP_PROP_POS_MSEC, off * 1000); cur_bg = [(a, f), c, None]
            ok, fr = cur_bg[1].read()
            if ok: cur_bg[2] = cv2.cvtColor(fr, cv2.COLOR_BGR2RGB)
            return cur_bg[2]
GRONN = np.array([59, 150, 5], np.uint8)
ph = int(S * SKALA); px = (S - ph) // 2; py = S - ph
for n in range(N):
    t = n / FPS
    b = src.stdout.read(S * S * 3)
    if len(b) < S * S * 3: break
    fr = np.frombuffer(b, np.uint8).reshape(S, S, 3)
    frs = cv2.resize(fr, (ph, ph), interpolation=cv2.INTER_AREA)
    bg = bgframe(t)
    if er_gronn(t):
        ut = np.empty((S, S, 3), np.uint8); ut[:] = GRONN; ut[py:py + ph, px:px + ph] = frs
    else:
        rgb, a = nokkel(frs); ut = bg.copy()
        reg = ut[py:py + ph, px:px + ph].astype(np.float32); a3 = a[..., None]
        ut[py:py + ph, px:px + ph] = (reg * (1 - a3) + rgb * a3).astype(np.uint8)
    if glitch(t):    # RGB-forskyvning + lysblink
        ut = ut.copy(); ut[..., 0] = np.roll(ut[..., 0], 14, 1); ut[..., 2] = np.roll(ut[..., 2], -14, 1)
        ut = cv2.add(ut, np.full_like(ut, 40))
    if not (T0 <= t < T1): legg(ut, LOGO, S - 150 - 24, 22)
    if T0 <= t < T1 and not er_gronn(t):
        al = min(1, (t - T0) / 0.3, (T1 - t) / 0.4); legg(ut, TITTEL, 0, 10, al)
    for a0, a1, im in TB:
        if a0 <= t < a1: legg(ut, im, 0, S - im.shape[0] - 40)
    enc.stdin.write(ut.tobytes())
    if n % 250 == 0: print(f'{t:.0f}s', flush=True)
enc.stdin.close(); enc.wait(); print('ferdig')
