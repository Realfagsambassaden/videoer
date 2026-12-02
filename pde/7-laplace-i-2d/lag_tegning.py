# Nøkkeltegning til miniatyrbildet: plate med varm overkant, 3 × 3 punkter med løsningen, midtpunktet 25 grønt med fire piler inn.
from PIL import Image, ImageDraw, ImageFont, ImageFilter
S=4; W,H=1120*S,736*S; F='/home/claude/videoer/_verktoy/ArchitectsDaughter-Norsk.ttf'
KR,GR,BL,VA=(236,239,230),(110,240,74),(79,159,216),(255,106,61)
V=[[43,53,43],[19,25,19],[7,10,7]]
im=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(im)
x0,y0,P=200*S,90*S,600*S
def farge(v):
    v=max(0,min(1,v/60)); import math
    return (int(40+215*v),int(90+60*math.sin(math.pi*v)),int(230-200*v))
for i in range(60):   # svak varmegradient
    v=1-i/60; c=farge(60*v*v)+(110,); d.rectangle([x0,y0+i*P/60,x0+P,y0+(i+1)*P/60],fill=c)
d.line([(x0,y0),(x0,y0+P),(x0+P,y0+P),(x0+P,y0)],fill=BL,width=9*S)
g=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(g).line([(x0,y0),(x0+P,y0)],fill=VA+(255,),width=26*S); im.alpha_composite(g.filter(ImageFilter.GaussianBlur(12*S)))
d.line([(x0,y0),(x0+P,y0)],fill=VA,width=12*S)
f=ImageFont.truetype(F,64*S); r=56*S
for i in range(3):
    for j in range(3):
        X,Y=x0+P*(j+1)/4,y0+P*(i+1)/4; c=GR if (i,j)==(1,1) else KR
        if (i,j)==(1,1):
            gg=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(gg).ellipse([X-r*1.6,Y-r*1.6,X+r*1.6,Y+r*1.6],fill=GR+(170,)); im.alpha_composite(gg.filter(ImageFilter.GaussianBlur(14*S)))
        d.ellipse([X-r,Y-r,X+r,Y+r],fill=farge(V[i][j])+(255,),outline=c,width=(9 if c==GR else 5)*S)
        d.text((X,Y+4*S),str(V[i][j]),font=f,fill=KR,anchor='mm')
d.text((x0+P/2,y0-50*S),'100 °C',font=ImageFont.truetype(F,62*S),fill=VA,anchor='mm')
d.text((x0+P+40*S,y0+P/2),'0 °C',font=ImageFont.truetype(F,58*S),fill=BL,anchor='lm')
im.resize((W//S,H//S),Image.LANCZOS).save('tegning.png')
