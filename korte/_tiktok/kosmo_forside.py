"""Fast forsidemal for alt som handler om kosmologi (KosmoBen).
python3 kosmo_forside.py <oppsett.json> <ut.jpg>
oppsett: {"tittel": ["HVORFOR ER DET", "*MØRKT* OM NATTA?"],   * * = oransje ord
          "video": "src.mov", "tid": 1.6,   (bilde av Ben foran grønnskjerm)
          "merke": "KOSMOLOGI", "beskjaer": [80, 1115]}
Stil: stjernehimmel, grønt lys bak Ben, «UNIVERSET med Ben» stort øverst, tittel i Montserrat Black. Alt viktig ligger innenfor midtre 3:4 (y 240–1680), så TikTok-rutenettet ikke kutter.
Ben stor nede, Ben-logoen nede til høyre. 1080x1920.
"""
import sys, json, subprocess, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter
V = '/home/claude/videoer/_verktoy/'
W, H = 1080, 1920
GRONN = (110, 240, 74); ORANSJ = (241, 156, 44)
o = json.load(open(sys.argv[1]))

# himmel
rng = np.random.default_rng(3); sky = np.zeros((H, W, 3), np.float32)
yy = np.linspace(0, 1, H)[:, None]
sky[..., 0] = 4 + 8 * yy; sky[..., 1] = 6 + 14 * yy; sky[..., 2] = 16 + 30 * yy
for _ in range(900):
    x, y, v = rng.uniform(0, W), rng.uniform(0, H), rng.power(3)
    cv2.circle(sky, (int(x * 4), int(y * 4)), max(1, int(9 * v)), (255 * v, 248 * v, 230 * v), -1, cv2.LINE_AA, 2)
# grønt lys bak Ben
g = np.zeros((H, W), np.float32); cv2.circle(g, (540, 1380), 520, 1, -1); g = cv2.GaussianBlur(g, (0, 0), 180)
sky += g[..., None] * np.array([40, 120, 30], np.float32)
img = Image.fromarray(np.clip(sky, 0, 255).astype(np.uint8)).convert('RGBA')

# Ben
x0, x1 = o.get('beskjaer', [80, 1115])
fr = subprocess.run(['ffmpeg', '-v', 'error', '-ss', str(o['tid']), '-i', o['video'], '-frames:v', '1', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True).stdout
fr = np.frombuffer(fr, np.uint8).reshape(720, 1280, 3)[:, x0:x1].astype(np.int16)
gg = fr[..., 1] - np.maximum(fr[..., 0], fr[..., 2])
a = np.clip((50 - gg) / 35, 0, 1).astype(np.float32); a = cv2.GaussianBlur(cv2.erode(a, np.ones((3, 3), np.uint8), iterations=2), (0, 0), 0.8)
fr[..., 1] = np.minimum(fr[..., 1], (fr[..., 0] + fr[..., 2]) // 2 + 4)
ben = np.dstack([np.clip(fr, 0, 255).astype(np.uint8), (a * 255).astype(np.uint8)])
ben = Image.fromarray(ben, 'RGBA'); bb = ben.getbbox(); ben = ben.crop(bb)
sk = 1.95; ben = ben.resize((int(ben.width * sk), int(ben.height * sk)), Image.LANCZOS)
cx = o.get('ben_x', 540); by = H - ben.height + int(o.get('ben_dy', 60))
glod = ben.split()[3].filter(ImageFilter.GaussianBlur(22)); gl = Image.new('RGBA', ben.size, GRONN + (0,)); gl.putalpha(glod.point(lambda v: int(v * 0.6)))
img.alpha_composite(gl, (cx - ben.width // 2, by)); img.alpha_composite(ben, (cx - ben.width // 2, by))

# tittel
f = ImageFont.truetype(V + 'Montserrat-Black.ttf', o.get('str', 96)); d0 = ImageDraw.Draw(img)
lag = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lag); y = o.get('tittel_y', 650)
for linje in o['tittel']:
    deler = linje.split('*'); total = sum(f.getlength(p) for p in deler); x = (W - total) / 2
    for i, p in enumerate(deler):
        d.text((x, y), p, font=f, fill=(ORANSJ if i % 2 else (255, 255, 255)) + (255,), stroke_width=9, stroke_fill=(0, 0, 0, 255)); x += f.getlength(p)
    y += int(f.size * 1.08)
glow = lag.split()[3].filter(ImageFilter.GaussianBlur(18)); gg2 = Image.new('RGBA', (W, H), GRONN + (0,)); gg2.putalpha(glow.point(lambda v: int(v * 0.55)))
img.alpha_composite(gg2); img.alpha_composite(lag)

# merkelapp: «UNIVERSET» over hele bredden, «med Ben» i håndskrift under
m = o.get('merke', 'UNIVERSET med Ben'); hoved, _, rest = m.partition(' ')
st = 200
while ImageFont.truetype(V + 'Montserrat-Black.ttf', st).getlength(hoved) > 880: st -= 4
fh = ImageFont.truetype(V + 'Montserrat-Black.ttf', st); fr_ = ImageFont.truetype(V + 'ArchitectsDaughter-Norsk.ttf', 76)
st = int(st * 0.82); fh = ImageFont.truetype(V + 'Montserrat-Black.ttf', st)
ml = Image.new('RGBA', (W, H), (0, 0, 0, 0)); dm = ImageDraw.Draw(ml); wx = fh.getlength(hoved); y = o.get('merke_y', 270)
bb2 = dm.textbbox((0, 0), hoved, font=fh); th = bb2[3] - bb2[1]; pad = 34
bw = wx + 2 * pad; bx = (W - bw) / 2; bh = th + 2 * 26
dm.rounded_rectangle((bx, y, bx + bw, y + bh), radius=26, fill=GRONN + (255,))
dm.text((bx + pad, y + 26 - bb2[1]), hoved, font=fh, fill=(13, 17, 16, 255))
gm = ml.split()[3].filter(ImageFilter.GaussianBlur(24)); g3 = Image.new('RGBA', (W, H), GRONN + (0,)); g3.putalpha(gm.point(lambda v: int(v * 0.75)))
ben_lg = Image.open(V + 'ben/ben-neon-transparent-1920.png').convert('RGBA'); ben_lg = ben_lg.crop(ben_lg.getbbox())
ben_lg = ben_lg.resize((int(ben_lg.width * 105 / ben_lg.height), 105), Image.LANCZOS)
img.alpha_composite(g3); img.alpha_composite(ml)
fmed = ImageFont.truetype(V + 'ArchitectsDaughter-Norsk.ttf', 52)
ly = int(y + bh + 14); lx = int((W + fmed.getlength('med') + 16 - ben_lg.width) / 2)
ImageDraw.Draw(img).text((lx - fmed.getlength('med') - 16, ly + 34), 'med', font=fmed, fill=(255, 255, 255, 255), stroke_width=3, stroke_fill=(0, 0, 0, 255))
img.alpha_composite(ben_lg, (lx, ly))
img.convert('RGB').save(sys.argv[2], quality=92)
