# Nøkkeltegning til miniatyrbildet: ledning med ring på stang til venstre, fiktivt (grått, stiplet) punkt speilet utenfor randen, grønne punkter på parabelen.
from PIL import Image, ImageDraw, ImageFont, ImageFilter
S=4; W,H=1120*S,736*S; F='/home/claude/videoer/_verktoy/ArchitectsDaughter-Norsk.ttf'
KR,GR,OR,GA,TU,GU=(236,239,230),(110,240,74),(241,156,44),(179,189,182),(86,215,184),(238,228,98)
im=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(im)
X=lambda x:(330+x*700)*S; Y=lambda u:(120-(u+1)*520+520)*S   # u=0 øverst ved y=120, u=-1 ved y=640
d.line([(X(1),Y(0)-40*S),(X(1),Y(-1)+60*S)],fill=KR,width=10*S); d.line([(X(1)-35*S,Y(0)-40*S),(X(1)+35*S,Y(0)-40*S)],fill=KR,width=8*S)
d.line([(X(-0.42),Y(-1)),(X(0.12),Y(-1))],fill=GA,width=6*S)                       # stanga
d.line([(X(k/100),Y((k/100)**2-1)) for k in range(101)],fill=GA,width=6*S)
for k in range(0,10,2):                                                          # stiplet forlengelse forbi randen
    a,b=-k/40,-(k+1)/40; d.line([(X(a),Y(a*a-1)),(X(b),Y(b*b-1))],fill=GA,width=6*S)
r=22*S; d.ellipse([X(0)-r,Y(-1)-r,X(0)+r,Y(-1)+r],outline=OR,width=7*S)           # ringen
r=16*S; d.ellipse([X(1)-r,Y(0)-r,X(1)+r,Y(0)+r],fill=OR)
xf=-0.25; uf=xf*xf-1
for t in range(0,360,30): d.arc([X(xf)-26*S,Y(uf)-26*S,X(xf)+26*S,Y(uf)+26*S],t,t+15,fill=GA,width=7*S)
d.text((X(xf),Y(uf)-60*S),'fiktiv',font=ImageFont.truetype(F,52*S),fill=GA,anchor='mm')
for x in (0.25,0.5,0.75):
    u=x*x-1; r=17*S; g=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(g).ellipse([X(x)-r*2,Y(u)-r*2,X(x)+r*2,Y(u)+r*2],fill=GR+(200,)); im.alpha_composite(g.filter(ImageFilter.GaussianBlur(10*S)))
    d.ellipse([X(x)-r,Y(u)-r,X(x)+r,Y(u)+r],fill=GR)
d.line([(X(0),Y(-1)-120*S),(X(0),Y(-1)+70*S)],fill=GU,width=4*S)                 # speilaksen
fs,fx=ImageFont.truetype(F,70*S),ImageFont.truetype(F,44*S); tx0,ty0=X(-0.38),Y(-0.45)
d.text((tx0,ty0),'u',font=fs,fill=OR,anchor='ls'); w=d.textlength('u',font=fs); d.text((tx0+w,ty0+18*S),'x',font=fx,fill=OR,anchor='ls'); w2=d.textlength('x',font=fx)
d.text((tx0+w+w2+6*S,ty0),'(0) = 0',font=fs,fill=OR,anchor='ls')
im.resize((W//S,H//S),Image.LANCZOS).save('tegning.png')
