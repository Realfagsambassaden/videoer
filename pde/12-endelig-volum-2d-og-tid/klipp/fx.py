# Lyd for «Endelig volum i 2D og i tid» (PDE film 12): stemmen renses (høypass, mild støyreduksjon, kompressor, de-esser), så legges lydeffektene på.
# Kjøres i arbeidsmappa: python3 fx.py <kart.json>  (opptak_lyd.wav → opptak_lyd_fx.wav)
import json, sys, subprocess, numpy as np, soundfile as sf
from scipy.signal import resample_poly
VT='/home/claude/videoer/_verktoy/lyd/'
k=json.load(open(sys.argv[1]))
def M(T):   # kildetid → tid i opptaket; kald start (K) hoppes over, og X (speedet bit) prøves sist
    for p in (0,1):
        for a,b,c,d,s in k:
            if s=='K' or (p==0)==(s=='X'): continue
            if c<=T<=d: return a+(T-c)*(b-a)/(d-c)
    return min(a for a,b,c,d,s in k if c>T and s!='K')
subprocess.run(['ffmpeg','-v','error','-y','-i','opptak_lyd.wav','-af','highpass=f=100:poles=2,afftdn=nr=30:nf=-40:tn=1,agate=threshold=0.015:ratio=4:range=0.03:attack=5:release=200,acompressor=threshold=-22dB:ratio=2.5:attack=8:release=180:makeup=2.5,deesser=i=0.35','-ar','48000','-ac','1','-c:a','pcm_s24le','stemme.wav'],check=True)
x,sr=sf.read('stemme.wav',dtype='float32')
def last(f):
    y,r=sf.read(VT+f,dtype='float32')
    if y.ndim>1: y=y.mean(1)
    if r!=sr: y=resample_poly(y,sr,r).astype('float32')
    return y
sv,po,sm,pl,sl,kn=last('overgang-svosj.wav'),last('pop.wav'),last('smokk.wav'),last('pling.wav'),last('overgang-svosj-med-slag.wav'),last('knus.wav')
kv,fa,bo,sw,kn2=last('knurv.wav'),last('fall.wav'),last('boing.wav'),last('svisj.wav'),last('knirk.wav')
# starten på 1 s-pausene og overgangen der (overgang.py; typene står i OVERGANG i edl.py – nøkkel = kildestart for steget, pausen starter 1 s før)
exec(open(__file__.rsplit('/',1)[0]+'/edl.py').read())
TYP={round(a-1.0,2):t for a,t in OVERGANG.items()}
KV=[last(f'knurv_ekte_{i}.wav') for i in (1,2,3)]
KNURV=[t for t,y in TYP.items() if y=='knurv']; SVEIP=[t for t,y in TYP.items() if y=='sveip']; SVAMP=[t for t,y in TYP.items() if y=='svamp']
tk,al,sp=last('tikk.wav'),last('alarm.wav'),last('slapp.wav')
POP=[57.7,58.2,59.3,59.6,180.7,348.6,364.2,843.7,1052.8,1136.7,1155.5,1296.3,1298.6,1301.5]
PLING=[553.6,868.9,1232.5]
spor=[(t,KV[n%3],0.7,0) for n,t in enumerate(sorted(KNURV))]+[(t,sv,0.5,0) for t in SVEIP]+[(t+0.1,sw,0.55,0) for t in SVAMP]+[(t,po,0.25,0) for t in POP]+[(t,pl,0.35,0) for t in PLING]
spor+=[(68.7,sw,0.3,0),(141.8,sm,0.4,0),(982.2,bo,0.2,0),(983.5,bo,0.28,0),(984.7,bo,0.38,0),(993.8,al,0.3,0)]+[(940.7+k*0.6,tk,0.25,0) for k in range(8)]
# kald start (videotid): tikking og alarmen etter «for fort» (læreren 15. desember 2026). Alt i kaldstarten må stilne FØR den slutter
# (KS = slutten av K-biten): ellers høres resten av alarmen også etter introen, fordi hoveddelen tas fra samme lydspor (utkast 2, 15. desember 2026).
KS=[q for q in k if q[4]=='K'][-1][1]
for tt,y,v in [(28.1-23.04+k_*0.5,tk,0.25) for k_ in range(7)]+[(34.65-23.04,al,0.3)]:
    y=y[:max(0,int((KS-0.45-tt)*sr))].copy(); f=min(len(y),int(0.15*sr))
    if f: y[-f:]*=np.linspace(1,0,f,dtype='float32')
    i=int(tt*sr); n=min(len(y),len(x)-i); x[i:i+n]+=y[:n]*v
for t,y,v,fo in spor:
    i=max(0,int((M(t)-fo)*sr)); n=min(len(y),len(x)-i); x[i:i+n]+=y[:n]*v
# «ustabilt» (kilde 993.96) følges rett av «For …» i opptaket: ton ut de siste 25 ms av biten, så det ikke høres et klikk eller en bit av neste ord
for a,b,c,d,s in k:
    if any(abs(d-e)<0.01 for e in (993.96,400.96,386.96)):   # også «… 100 grader» | «eller …» og «260 grader» | «og kaldest»
        j=int(b*sr); m=int(0.025*sr); x[j-m:j]*=np.linspace(1,0,m,dtype='float32')
sf.write('opptak_lyd_fx.wav',x,sr,subtype='PCM_24'); print('ok')
