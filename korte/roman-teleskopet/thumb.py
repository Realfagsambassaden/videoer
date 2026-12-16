import sys; sys.argv = ['x', 'reel']
exec(open('komp2.py').read().split("if __name__")[0])
import subprocess
r = subprocess.run(['ffmpeg','-v','error','-ss','0.3','-i','opptak/src_reel.mov','-frames:v','1','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
fr = np.frombuffer(r, np.uint8).reshape(720,1280,3)
out = kb(IMG['orion'], 0.3, 1.6, 1.6, (0.52, 0.47), (0.52, 0.47))
out = cv2.convertScaleAbs(out, alpha=0.85)
# planeter
for (cx, cy, r_, col) in [(150, 700, 46, (220,150,90)), (930, 760, 34, (230,110,80)), (880, 560, 22, (240,200,120)), (190, 1020, 26, (170,140,220))]:
    pop(out, planet(r_, col), cx, cy, 99, 0)
rgb, a = ben_lag(fr); ben_paa(out, rgb, a, 1.72)
pop(out, LONE, 930, 1180, 99, 0, 1.0, 1.25)
def stor(txt, size, farge=(255,255,255)):
    im = Image.fromarray(tekst(txt, size, farge, MONT, 1020, 10))
    glod = im.split()[3].filter(ImageFilter.GaussianBlur(18)); g = Image.new('RGBA', im.size, GRONN + (0,)); g.putalpha(glod.point(lambda v: int(v*0.7)))
    return np.asarray(Image.alpha_composite(g, im))
a1 = stor('Finnes det LIV', 118); legg(out, a1, 0, 250)
a2 = stor('på andre planeter?', 92); legg(out, a2, 0, 250 + a1.shape[0] - 30)
t3 = tekst('NASAs nye planetjeger', 70, GUL); legg(out, t3, 0, 1530)
legg(out, logo(), 44, 120)
cv2.imwrite('thumb_9x16.jpg', cv2.cvtColor(out, cv2.COLOR_RGB2BGR), [cv2.IMWRITE_JPEG_QUALITY, 93])
