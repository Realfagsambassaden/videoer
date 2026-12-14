# Nøkkeltegning til miniatyrbildet: varmeflekken på staven – pen (r = 0.4, grønn) og sagtakket (r = 0.6, rød).
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np
S=4; W,H=1120*S,736*S; F='/home/claude/videoer/_verktoy/ArchitectsDaughter-Norsk.ttf'
KR,GR,RD=(236,239,230),(110,240,74),(224,87,61)
def ex(r,n):
    U=np.zeros(11);U[3:8]=100
    for k in range(n):
        V=U.copy();V[1:-1]=U[1:-1]+r*(U[2:]-2*U[1:-1]+U[:-2]);U=V
    return U
im=Image.new('RGBA',(W,H),(0,0,0,0));d=ImageDraw.Draw(im)
def plott(U,y0,sk,col,x0=120*S,w=880*S):
    P=[(x0+i*w/10,y0-v*sk) for i,v in enumerate(U)]
    g=Image.new('RGBA',(W,H),(0,0,0,0));ImageDraw.Draw(g).line(P,fill=col+(255,),width=22*S,joint='curve');im.alpha_composite(g.filter(ImageFilter.GaussianBlur(10*S)))
    d.line(P,fill=col,width=9*S,joint='curve')
    for X,Y in P: d.ellipse([X-11*S,Y-11*S,X+11*S,Y+11*S],fill=KR)
    d.line([(x0-20*S,y0),(x0+w+20*S,y0)],fill=(150,160,155),width=3*S)
plott(ex(0.4,12),300*S,2.2*S,GR)
U=ex(0.6,24);plott(U,560*S,230*S/abs(U).max(),RD)
f=ImageFont.truetype(F,64*S)


im.resize((W//S,H//S),Image.LANCZOS).save('tegning.png')
