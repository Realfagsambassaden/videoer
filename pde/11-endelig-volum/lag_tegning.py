from PIL import Image, ImageDraw, ImageFont, ImageFilter
import sys
S=3; W,H=1120*S,736*S; F='/home/claude/videoer/_verktoy/ArchitectsDaughter-Norsk.ttf'
KR,OR,GR,GU,BL,RD,TU=(236,239,230),(241,156,44),(110,240,74),(238,228,98),(79,159,216),(224,87,61),(86,215,184)
def ny(): im=Image.new('RGBA',(W,H),(0,0,0,0));return im,ImageDraw.Draw(im)
def f(s): return ImageFont.truetype(F,s*S)
def pil(d,x0,y0,x1,y1,c,w=8):
    import math;d.line([(x0*S,y0*S),(x1*S,y1*S)],fill=c,width=w*S);a=math.atan2(y1-y0,x1-x0);L=26
    d.polygon([(x1*S,y1*S),((x1-L*math.cos(a-0.45))*S,(y1-L*math.sin(a-0.45))*S),((x1-L*math.cos(a+0.45))*S,(y1-L*math.sin(a+0.45))*S)],fill=c)
def glod(im,c):
    g=im.filter(ImageFilter.GaussianBlur(10*S));o=Image.new('RGBA',im.size,(0,0,0,0));o.alpha_composite(g);o.alpha_composite(im);return o
def vc(c): return (int(40+215*c),int(90+60*__import__('math').sin(3.1416*c)),int(230-200*c))
film=sys.argv[1];im,d=ny()
if film=='10':
    x,y,w,h,dd=260,200,460,320,110
    d.polygon([(x*S,y*S),((x+dd)*S,(y-dd*0.6)*S),((x+w+dd)*S,(y-dd*0.6)*S),((x+w)*S,y*S)],outline=BL,width=6*S)
    d.polygon([((x+w)*S,y*S),((x+w+dd)*S,(y-dd*0.6)*S),((x+w+dd)*S,(y+h-dd*0.6)*S),((x+w)*S,(y+h)*S)],outline=BL,width=6*S)
    d.rectangle([x*S,y*S,(x+w)*S,(y+h)*S],outline=BL,width=6*S,fill=(79,159,216,40))
    for k in range(4): pil(d,60,250+k*70,240,250+k*70,TU,6); pil(d,x+w+dd+20,230+k*70,x+w+dd+180,230+k*70,TU,6)
    d.text(((x+w/2-50)*S,(y+h/2-60)*S),'ρφ',font=f(90),fill=KR)
    pil(d,x+w,y+h/2+60,x+w+110,y+h/2+60,RD,7)
elif film=='11':
    x,y,c,h=80,300,190,140;T=[140,220,300,380,460]
    for i,v in enumerate(T):
        d.rectangle([(x+i*c)*S,y*S,(x+(i+1)*c)*S,(y+h)*S],fill=vc((v-100)/400)+(170,),outline=BL,width=5*S)
        d.text(((x+i*c+40)*S,(y+40)*S),str(v),font=f(56),fill=KR)
    for i in range(5): pil(d,x+i*c+150,y-60,x+i*c+225,y-60,RD,6) if i<4 else None
    d.line([((x+c/2)*S,(y+h+260)*S),((x+4.5*c)*S,(y+h+60)*S)],fill=GR,width=9*S)
    for i in range(5): d.ellipse([(x+(i+0.5)*c-14)*S,(y+h+260-i*50-14)*S,(x+(i+0.5)*c+14)*S,(y+h+260-i*50+14)*S],fill=KR)
elif film=='12':
    PL=[[146,130,124],[206,178,166],[242,211,197],[260,228,212]];x,y,c=330,60,150
    for i in range(4):
        for j in range(3):
            d.rectangle([(x+j*c)*S,(y+i*c)*S,(x+(j+1)*c)*S,(y+(i+1)*c)*S],fill=vc((PL[i][j]-100)/160)+(190,),outline=BL,width=5*S)
            d.text(((x+j*c+30)*S,(y+i*c+40)*S),str(PL[i][j]),font=f(54),fill=KR)
    for i in range(4): pil(d,170,y+(i+0.5)*c,310,y+(i+0.5)*c,GU,8)
    d.line([((x-6)*S,(y-8)*S),((x+3*c+6)*S,(y-8)*S)],fill=BL,width=14*S)
elif film=='13':
    def bx(x,y,w,h,c,s,sz=44):
        d.rounded_rectangle([x*S,y*S,(x+w)*S,(y+h)*S],radius=18*S,outline=c,width=6*S);tw=d.textlength(s,font=f(sz));d.text(((x+w/2)*S-tw/2,(y+h/2-sz*0.7)*S),s,font=f(sz),fill=c)
    bx(40,40,260,120,KR,'PDE');bx(400,40,300,120,GR,'type');bx(780,40,320,120,OR,'betingelser',40)
    pil(d,300,100,395,100,KR,5);pil(d,700,100,775,100,KR,5)
    bx(40,300,460,120,TU,'differanser');bx(600,300,460,120,TU,'volum');pil(d,170,165,170,295,KR,5)
    pil(d,270,425,480,520,KR,5);pil(d,830,425,620,520,KR,5);bx(360,525,400,110,GR,'A · U = b')
im=glod(im,None);im.save(f'tegning.png')
