# Nøkkeltegning til miniatyrbildet: sekantene + navnene (sentral størst).
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
S=4; W,H=1120*S,736*S
F='/home/claude/videoer/_verktoy/ArchitectsDaughter-Norsk.ttf'
TU,OR,LI,GR,KR=(86,215,184),(241,156,44),(180,140,255),(110,240,74),(236,239,230)
im=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(im)
# tegning øverst (0..400*S)
u=np.sin; x0,x1=0.35,2.85
X=lambda x:(180+(x-x0)/(x1-x0)*760)*S
Y=lambda y:(290-(y-0.25)/0.8*270)*S
d.line([(X(x),Y(u(x))) for x in np.linspace(x0,x1,300)],fill=TU,width=7*S)
xa,xi,xb=1.15,1.75,2.35
def sek(p,q,c,ut):
    s=(u(q)-u(p))/(q-p); a,b=p-ut,q+ut
    d.line([(X(a),Y(u(p)+s*(a-p))),(X(b),Y(u(p)+s*(b-p)))],fill=c,width=7*S)
sek(xa,xi,LI,0.45); sek(xi,xb,OR,0.45); sek(xa,xb,GR,0.5)
for x in (xa,xi,xb):
    r=13*S; d.ellipse([X(x)-r,Y(u(x))-r,X(x)+r,Y(u(x))+r],fill=KR,outline=(13,17,16),width=3*S)
# navnene
def tekst(t,y,sz,c,glod=False):
    f=ImageFont.truetype(F,sz*S); w=d.textlength(t,font=f); x=(W-w)/2; print(t,w/S)
    if glod:
        g=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(g).text((x,y*S),t,font=f,fill=c+(255,))
        im.alpha_composite(g.filter(ImageFilter.GaussianBlur(10*S)))
    sk=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(sk).text((x,y*S),t,font=f,fill=(0,0,0,200),stroke_width=4*S,stroke_fill=(0,0,0,200))
    im.alpha_composite(sk); ImageDraw.Draw(im).text((x,y*S),t,font=f,fill=c+(255,))
tekst('sentraldifferanse',320,136,GR,True)
tekst('framoverdifferanse',505,104,OR)
tekst('bakoverdifferanse',612,104,LI)
im.resize((W//S,H//S),Image.LANCZOS).save('tegning.png')
