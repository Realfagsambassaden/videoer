"""Fast forsidemal for alt som handler om kosmologi (KosmoBen).
python3 kosmo_forside.py <oppsett.json> <ut.jpg>
oppsett: {"tittel": ["HVORFOR ER DET", "*MØRKT* OM NATTA?"],   * * = oransje ord
          "video": "src.mov", "tid": 1.6,   (bilde av Ben foran grønnskjerm)
          "merke": "KOSMOLOGI", "beskjaer": [80, 1115]}
Stil: stjernehimmel med grønt lys bak Ben, stor hvit Montserrat Black med grønn glød, merkelapp oppe til venstre,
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
f = ImageFont.truetype(V + 'Montserrat-Black.ttf', o.get('str', 118)); d0 = ImageDraw.Draw(img)
lag = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lag); y = o.get('tittel_y', 270)
for linje in o['tittel']:
    deler = linje.split('*'); total = sum(f.getlength(p) for p in deler); x = (W - total) / 2
    for i, p in enumerate(deler):
        d.text((x, y), p, font=f, fill=(ORANSJ if i % 2 else (255, 255, 255)) + (255,), stroke_width=9, stroke_fill=(0, 0, 0, 255)); x += f.getlength(p)
    y += int(f.size * 1.08)
glow = lag.split()[3].filter(ImageFilter.GaussianBlur(18)); gg2 = Image.new('RGBA', (W, H), GRONN + (0,)); gg2.putalpha(glow.point(lambda v: int(v * 0.55)))
img.alpha_composite(gg2); img.alpha_composite(lag)

# merkelapp
fm = ImageFont.truetype(V + 'ArchitectsDaughter-Norsk.ttf', 54); m = o.get('merke', 'KOSMOLOGI')
d0 = ImageDraw.Draw(img); d0.text((60, 130), m, font=fm, fill=(255, 255, 255, 255)); d0.line((60, 205, 60 + fm.getlength(m), 205), fill=GRONN + (255,), width=6)
# logo
lg = Image.open(V + 'ben/ben-neon-transparent-1920.png').convert('RGBA'); lg = lg.crop(lg.getbbox())
lg = lg.resize((int(lg.width * 120 / lg.height), 120), Image.LANCZOS); img.alpha_composite(lg, (W - lg.width - 50, 110))
img.convert('RGB').save(sys.argv[2], quality=92)
