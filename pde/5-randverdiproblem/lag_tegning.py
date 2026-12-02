# Nøkkeltegning til miniatyrbildet: ledningen mellom to stolper med fire grønne punkter, og den tridiagonale matrisen.
from PIL import Image, ImageDraw, ImageFont, ImageFilter
S=4; W,H=1120*S,736*S; F='/home/claude/videoer/_verktoy/ArchitectsDaughter-Norsk.ttf'
KR,GR,OR,GA,TU=(236,239,230),(110,240,74),(241,156,44),(179,189,182),(86,215,184)
im=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(im)
X=lambda x:(60+x*560)*S; Y=lambda u:(120-u*900)*S
for x in (0,1): d.line([(X(x),Y(0)-40*S),(X(x),Y(0)+330*S)],fill=KR,width=10*S); d.line([(X(x)-35*S,Y(0)-40*S),(X(x)+35*S,Y(0)-40*S)],fill=KR,width=8*S)
d.line([(X(k/100),Y((k/100)*(k/100-1))) for k in range(101)],fill=GA,width=6*S)
for x in (0,1): r=16*S; d.ellipse([X(x)-r,Y(0)-r,X(x)+r,Y(0)+r],fill=OR)
for i,u in enumerate([-0.16,-0.24,-0.24,-0.16]):
    x=(i+1)/5; r=17*S; g=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(g).ellipse([X(x)-r*2,Y(u)-r*2,X(x)+r*2,Y(u)+r*2],fill=GR+(200,)); im.alpha_composite(g.filter(ImageFilter.GaussianBlur(10*S)))
    d.ellipse([X(x)-r,Y(u)-r,X(x)+r,Y(u)+r],fill=GR)
f=ImageFont.truetype(F,56*S); x0,y0=720*S,60*S; cw,rh=88*S,78*S
for i in range(4):
    for j in range(4):
        t='−2' if i==j else ('1' if abs(i-j)==1 else '')
        if t: d.text((x0+j*cw+cw/2,y0+i*rh+rh/2),t,font=f,fill=GR if i==j else KR,anchor='mm')
for xx in (x0-10*S,x0+4*cw+10*S):
    d.line([(xx,y0),(xx,y0+4*rh)],fill=KR,width=5*S)
    dx=18*S if xx<x0+cw else -18*S; d.line([(xx,y0),(xx+dx,y0)],fill=KR,width=5*S); d.line([(xx,y0+4*rh),(xx+dx,y0+4*rh)],fill=KR,width=5*S)
d.text((x0+2*cw,y0+4*rh+70*S),'tridiagonal',font=ImageFont.truetype(F,60*S),fill=GR,anchor='mm')
im.resize((W//S,H//S),Image.LANCZOS).save('tegning.png')
