# Nøkkeltegning til miniatyrbildet: plukket streng (oransje) og en frosk som hopper bukk over den.
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import math
S=4; W,H=1120*S,736*S; F='/home/claude/videoer/_verktoy/ArchitectsDaughter-Norsk.ttf'
KR,OR,FR,GU=(236,239,230),(241,156,44),(127,214,90),(238,228,98)
im=Image.new('RGBA',(W,H),(0,0,0,0));d=ImageDraw.Draw(im)
x0,x1,y0=100*S,1020*S,560*S
P=[(x0,y0),(x0+0.3*(x1-x0),y0-230*S),(x1,y0)]
g=Image.new('RGBA',(W,H),(0,0,0,0));ImageDraw.Draw(g).line(P,fill=OR+(255,),width=26*S,joint='curve');im.alpha_composite(g.filter(ImageFilter.GaussianBlur(12*S)))
d.line(P,fill=OR,width=10*S,joint='curve')
for X,Y in [P[0],P[2]]: d.ellipse([X-16*S,Y-16*S,X+16*S,Y+16*S],fill=KR)
# hoppbue
B=[(380*S+t*520*S,330*S-math.sin(math.pi*t)*250*S) for t in [k/40 for k in range(41)]]
d.line(B,fill=GU,width=7*S)
# frosk på toppen av buen
cx,cy=640*S,95*S
d.ellipse([cx-90*S,cy-55*S,cx+90*S,cy+55*S],outline=FR,width=9*S,fill=(127,214,90,70))
d.ellipse([cx+40*S,cy-95*S,cx+90*S,cy-45*S],outline=FR,width=9*S,fill=(127,214,90,70))
d.ellipse([cx+60*S,cy-80*S,cx+76*S,cy-64*S],fill=FR)
d.line([(cx-70*S,cy+30*S),(cx-160*S,cy+90*S),(cx-120*S,cy+120*S)],fill=FR,width=9*S)
d.line([(cx+50*S,cy+40*S),(cx+90*S,cy+120*S)],fill=FR,width=9*S)
im.resize((W//S,H//S),Image.LANCZOS).save('tegning.png')
