# Overganger i 1 s-pausene foran hvert nytt steg, lagt oppå den ferdige komposisjonen (dekker både tavla og læreren).
# Tre typer, som skal varieres (læreren, 2. desember 2026): «knurv» – det siste bildet krølles sammen til en papirball som kastes ut;
# «sveip» – en lysende grønn stripe sveiper over og tar med seg det gamle bildet; «svamp» – en svamp (_verktoy/svamp.png) vasker tavla.
# «stegN» – et stort tall N zoomer ut over figuren, som blir stående (3. desember 2026).
# Typen per pause står i OVERGANG i edl.py (nøkkel = kildestart for steget); ellers roteres typene.
# Bruk (i arbeidsmappa): python3 overgang.py komp.mp4 kompK.mp4   (leser kart.json, filer.json og PAUSE/OVERGANG i edl.py)
import json, os, sys, subprocess, numpy as np, cv2
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'edl.py')).read())
INN,UT=sys.argv[1],sys.argv[2]; FPS=30; HW,HH=960,540; NX,NY=26,15; DUR=30
k=json.load(open('kart.json')); F=json.load(open('filer.json'))
T=[]
for q,f in zip(k,F):
    n=os.path.basename(f)
    if not n.startswith('p_'): continue
    a=round(float(n[2:9]),2)
    if PAUSE.get(a,25)!=25 or abs(a-1230.72)<0.01: continue    # lang pause (eget opplegg) og glasskår etter slaget
    T.append((q[0],(OVERGANG if 'OVERGANG' in globals() else {}).get(a,['knurv','sveip','svamp'][len(T)%3])))
cap=cv2.VideoCapture(INN)
def bilde(i):
    cap.set(cv2.CAP_PROP_POS_FRAMES,i); ok,im=cap.read(); assert ok,i; return im
ease=lambda x:0.5-0.5*np.cos(np.pi*np.clip(x,0,1))
def stegtall(t0,mappe,tall):
    # stort stegtall som fyller tavla og zoomer ut (trommeslag i fx.py). Figuren under blir stående – ingenting vaskes ut.
    from PIL import Image, ImageDraw, ImageFont, ImageFilter
    os.makedirs(mappe,exist_ok=True); i0=int(round(t0*FPS)); H,W=1080,1920
    f=ImageFont.truetype('/home/claude/videoer/_verktoy/Montserrat-Black.ttf',900)
    base=Image.new('RGBA',(900,1100),(0,0,0,0)); ImageDraw.Draw(base).text((450,560),tall,font=f,fill=(238,228,98,255),anchor='mm')
    glod=base.filter(ImageFilter.GaussianBlur(40))
    for fr in range(DUR):
        s_=fr/FPS; u=min(1,s_/0.75); sk=2.2-1.75*(1-(1-u)**3)          # fra stor (fyller bildet) til liten
        a=min(1,s_/0.06)*(1 if s_<0.55 else max(0,1-(s_-0.55)/0.4))
        ut=Image.new('RGBA',(W,H),(0,0,0,0)); w,h=int(900*sk*0.75),int(1100*sk*0.75)
        for lag_,al in ((glod,0.9),(base,1.0)):
            im=lag_.resize((max(1,w),max(1,h)),Image.LANCZOS); A=np.array(im).astype(np.float32); A[...,3]*=a*al
            ut.alpha_composite(Image.fromarray(A.clip(0,255).astype(np.uint8)),((W-w)//2,(H-h)//2-40))
        arr=np.array(ut); arr=arr[...,[2,1,0,3]]; cv2.imwrite(f'{mappe}/{fr:03d}.png',arr)
    subprocess.run(['ffmpeg','-v','error','-y','-framerate',str(FPS),'-i',f'{mappe}/%03d.png','-c:v','qtrle','-pix_fmt','argb',f'{mappe}.mov'],check=True)
    return i0
def lag(t0,mappe,typ='knurv'):
    if typ.startswith('steg'): return stegtall(t0,mappe,typ[4:])
    if typ!='knurv': return vask(t0,mappe,typ)
    os.makedirs(mappe,exist_ok=True); i0=int(round(t0*FPS))
    src=cv2.resize(bilde(i0-1),(HW,HH),interpolation=cv2.INTER_AREA)
    rng=np.random.default_rng(int(t0*100))
    gx,gy=np.meshgrid(np.linspace(0,HW,NX+1),np.linspace(0,HH,NY+1)); V0=np.stack([gx,gy],-1)
    nx=(gx-HW/2)/(HW/2); ny=(gy-HH/2)/(HH/2); d=np.clip(np.hypot(nx,ny)/1.42,0,1)
    C=np.array([HW*0.47,HH*0.5]); Rb=70
    def glatt(nx_,ny_,lo=-1,hi=1):   # glatt støy (som et ark som bøyes), ikke tilfeldig per hjørne
        z=rng.uniform(lo,hi,(ny_,nx_)).astype(np.float32); return cv2.resize(z,(NX+1,NY+1),interpolation=cv2.INTER_CUBIC)
    D0=V0-C; L0=np.hypot(D0[...,0],D0[...,1])+1e-3
    forsink=0.30*(1-d)+0.10*glatt(5,4,0,1)                       # kantene krølles først
    radius=Rb*(0.55+0.45*np.clip(glatt(6,4,0,1),0,1))
    vri=glatt(4,3)*0.9
    bolge=np.stack([glatt(11,7),glatt(11,7)],-1)*48
    tris=[]
    for j in range(NY):
        for i in range(NX):
            tris+= [((j,i),(j,i+1),(j+1,i)),((j+1,i+1),(j+1,i),(j,i+1))]
    lys=rng.uniform(-1,1,len(tris))
    for f in range(DUR):
        s=f/FPS; u=ease(s/0.68)
        p=ease(np.clip((u-forsink)/(1-forsink),0,1))
        sk=(1-p)+p*np.minimum(1,radius/L0)
        an=vri*p; ca,sa=np.cos(an),np.sin(an)
        D=np.stack([ca*D0[...,0]-sa*D0[...,1],sa*D0[...,0]+ca*D0[...,1]],-1)*sk[...,None]
        V=C+D+bolge*(np.sin(np.pi*p)+0.35*p)[...,None]*(0.35+0.65*sk[...,None])
        # kastet: ballen roterer og flyr opp og ut til venstre
        w=ease(np.clip((s-0.68)/0.32,0,1))
        if w>0:
            ang=-3.5*w; c,sn=np.cos(ang),np.sin(ang); D=V-C; D=np.stack([c*D[...,0]-sn*D[...,1],sn*D[...,0]+c*D[...,1]],-1)*(1-0.3*w)
            V=C+D+np.array([-760*w,-330*w+90*w*w])
        P=float(p.mean())
        ut=np.zeros((HH,HW,4),np.float32); P=float(p.mean())
        for idx in range(len(tris)):
            a,b,c3=tris[idx]; s3=np.float32([V0[a],V0[b],V0[c3]]); d3=np.float32([V[a],V[b],V[c3]])
            x,y,ww,hh=cv2.boundingRect(d3)
            if ww<=0 or hh<=0 or x>=HW or y>=HH or x+ww<=0 or y+hh<=0: continue
            Mx=cv2.getAffineTransform(s3,d3-np.float32([x,y]))
            patch=cv2.warpAffine(src,Mx,(ww,hh),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT).astype(np.float32)
            ar=(d3[1][0]-d3[0][0])*(d3[2][1]-d3[0][1])-(d3[2][0]-d3[0][0])*(d3[1][1]-d3[0][1]); bak=ar<0
            g=(0.55 if bak else 1+0.35*lys[idx]*min(1,P*1.6)); patch=np.clip(patch*g*(1-0.12*P)+(26 if bak else 10)*P,0,255)
            m=np.zeros((hh,ww),np.float32); cv2.fillConvexPoly(m,np.int32(np.round(d3-[x,y])),1.0,lineType=cv2.LINE_AA)
            X0,Y0=max(0,x),max(0,y); X1,Y1=min(HW,x+ww),min(HH,y+hh)
            mm=m[Y0-y:Y1-y,X0-x:X1-x,None]; pp=patch[Y0-y:Y1-y,X0-x:X1-x]
            ut[Y0:Y1,X0:X1,:3]=ut[Y0:Y1,X0:X1,:3]*(1-mm)+pp*mm; ut[Y0:Y1,X0:X1,3:]=np.maximum(ut[Y0:Y1,X0:X1,3:],mm)
        stor=cv2.resize(ut,(1920,1080),interpolation=cv2.INTER_LINEAR)
        rgba=np.dstack([stor[...,:3],stor[...,3:]*255]).clip(0,255).astype(np.uint8)
        cv2.imwrite(f'{mappe}/{f:03d}.png',rgba)
    subprocess.run(['ffmpeg','-v','error','-y','-framerate',str(FPS),'-i',f'{mappe}/%03d.png','-c:v','qtrle','-pix_fmt','argb',f'{mappe}.mov'],check=True)
    return i0
SV=cv2.imread('/home/claude/videoer/_verktoy/svamp.png',cv2.IMREAD_UNCHANGED)
def vask(t0,mappe,typ):
    os.makedirs(mappe,exist_ok=True); i0=int(round(t0*FPS)); old=bilde(i0-1).astype(np.float32)
    H,W=1080,1920; yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
    if typ=='svamp':   # liten svamp som vasker i tre striper (fram, tilbake, fram)
        sh=430; sw=int(SV.shape[1]*sh/SV.shape[0]); sp=cv2.resize(SV,(sw,sh),interpolation=cv2.INTER_AREA)
        sti=[(-250,190),(2170,190),(2170,540),(-250,540),(-250,890),(2170,890)]
        L=[np.hypot(sti[i+1][0]-sti[i][0],sti[i+1][1]-sti[i][1]) for i in range(len(sti)-1)]; LT=sum(L)
        def punkt(fr):
            r=fr*LT
            for i,l in enumerate(L):
                if r<=l: q=r/l; return (sti[i][0]+(sti[i+1][0]-sti[i][0])*q, sti[i][1]+(sti[i+1][1]-sti[i][1])*q), i
                r-=l
            return sti[-1], len(L)-1
    for f in range(DUR):
        s_=f/FPS; u=ease((s_-0.08)/0.72)
        ut=np.zeros((H,W,4),np.float32)
        if typ=='sveip':
            X=-500+(W+1000)*u; d=xx-(X+0.35*(yy-H/2))          # skrå linje; til venstre for den er det nye bildet
            a_old=np.clip(d/40,0,1)
            gl=np.clip(np.exp(-(d/150)**2)*0.9+np.exp(-(d/40)**2),0,1)       # lysende stripe
            hvit=np.exp(-(d/40)**2)[...,None]
            farge=np.array([122,255,157],np.float32)*(1-hvit)+np.array([235,255,240],np.float32)*hvit   # BGR grønn → hvit kjerne
            rgb=np.where(a_old[...,None]>0, old*(1-gl[...,None])+farge*gl[...,None], farge)
            ut[...,:3]=rgb; ut[...,3]=np.maximum(a_old,gl)*255
        else:
            u2=ease((s_-0.05)/0.85); (px_,py_),seg=punkt(u2)
            m=np.zeros((H,W),np.uint8)
            r=u2*LT; prev=sti[0]
            for i,l in enumerate(L):                       # alt svampen har vasket så langt
                q=min(1,r/l) if l>0 else 1; nx_=prev[0]+(sti[i+1][0]-prev[0])*q; ny_=prev[1]+(sti[i+1][1]-prev[1])*q
                cv2.line(m,(int(prev[0]),int(prev[1])),(int(nx_),int(ny_)),255,int(sh*0.9))
                r-=l; prev=sti[i+1]
                if r<=0: break
            vasket=cv2.GaussianBlur(m,(0,0),18).astype(np.float32)/255
            a_old=1-vasket
            vat=vasket*np.clip(1-(s_-0.05)*1.2,0,1)*0.25            # vått spor som tørker
            ut[...,:3]=old*a_old[...,None]+np.array([70,80,76])*(1-a_old)[...,None]
            ut[...,3]=np.maximum(a_old,vat)*255
            vin=np.degrees(0.15*np.sin(s_*16))
            M_=cv2.getRotationMatrix2D((sw/2,sh/2),vin,1.0); M_[0,2]+=px_-sw/2; M_[1,2]+=py_-sh/2
            spr=cv2.warpAffine(sp,M_,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT,borderValue=(0,0,0,0)).astype(np.float32)
            al=spr[...,3:]/255; ut[...,:3]=ut[...,:3]*(1-al)+spr[...,:3]*al; ut[...,3:]=np.maximum(ut[...,3:],spr[...,3:])
        cv2.imwrite(f'{mappe}/{f:03d}.png',ut.clip(0,255).astype(np.uint8))
    subprocess.run(['ffmpeg','-v','error','-y','-framerate',str(FPS),'-i',f'{mappe}/%03d.png','-c:v','qtrle','-pix_fmt','argb',f'{mappe}.mov'],check=True)
    return i0
inn=[];filt=[];sist='0:v'
for n,(t0,typ) in enumerate(T):
    m=f'knurv/k{n:02d}'; i0=lag(t0,m,typ); inn+=['-itsoffset',f'{i0/FPS:.4f}','-i',f'{m}.mov']
    filt.append(f'[{sist}][{n+1}:v]overlay=eof_action=pass[v{n}]'); sist=f'v{n}'
    print(typ,n,round(t0,2),flush=True)
subprocess.run(['ffmpeg','-v','error','-y','-i',INN]+inn+['-filter_complex',';'.join(filt),'-map',f'[{sist}]','-c:v','libx264','-crf','14','-preset','veryfast','-pix_fmt','yuv420p',UT],check=True)
print('ferdig',UT)
