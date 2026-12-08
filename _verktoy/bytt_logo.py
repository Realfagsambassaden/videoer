"""Bytter DrNormann-logoen nede til høyre i et ferdig miniatyrbilde (2560×1440) med Ben-ringen.
   python3 _verktoy/bytt_logo.py <inn.jpg> <ut.jpg> [--uten-ring] [--stor]
DrNormann-teksten (grønn glød) fjernes med inpainting, og Ben-logoen legges oppå samme sted
som thumbnail.js plasserer den (høyre 18, bunn 12, høyde 112 av 1280×720)."""
import sys, cv2, numpy as np
from PIL import Image
from pathlib import Path
V = Path(__file__).parent
inn, ut = sys.argv[1], sys.argv[2]
ring = '--uten-ring' not in sys.argv
im = cv2.imread(inn)
if im.shape[1] < 2560: im = cv2.resize(im, (2560, 1440), interpolation=cv2.INTER_LANCZOS4)
h, w = im.shape[:2]; k = w / 1280
x0, y0, x1, y1 = w - int(118 * k), h - int(112 * k), w - int(6 * k), h - int(6 * k)
if '--stor' in sys.argv:  # eldre bilder (Arbeid) har logoen litt høyere og lenger til venstre
    x0, y0 = w - int(140 * k), h - int(160 * k)
reg = im[y0:y1, x0:x1].astype(int)
b, g, r = reg[..., 0], reg[..., 1], reg[..., 2]
maske = ((g - np.maximum(r, b) > 35) & (g > 110)).astype(np.uint8) * 255
maske = cv2.dilate(maske, np.ones((7, 7), np.uint8), iterations=2)
full = np.zeros((h, w), np.uint8); full[y0:y1, x0:x1] = maske
im = cv2.inpaint(im, full, 9, cv2.INPAINT_TELEA)
P = Image.fromarray(cv2.cvtColor(im, cv2.COLOR_BGR2RGB)).convert('RGBA')
if ring:
    L = Image.open(V / 'ben/ben-ring-stjerner.png').convert('RGBA'); H = int(112 * k)
else:
    L = Image.open(V / 'ben/ben-neon-transparent-1920.png').convert('RGBA'); H = int(96 * k)
L = L.resize((round(L.width * H / L.height), H), Image.LANCZOS)
P.alpha_composite(L, (w - int(18 * k) - L.width, h - int(12 * k) - H))
P.convert('RGB').save(ut, quality=92)
print('Ferdig:', ut)
