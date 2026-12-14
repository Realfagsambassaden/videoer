# Lyd for «Varmeligningen i tid» (PDE film 8): stemmen renses (høypass, mild støyreduksjon, kompressor, de-esser), så legges lydeffektene på.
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
tk,al=last('tikk.wav'),last('alarm.wav')
POP=[54.1,61.8,62.3,456.0,609.2,666.4,700.2,830.8,1018.8,1070.6]
PLING=[450.0+k*0.333 for k in range(9)]+[888.3,933.0,969.8,1079.1]
TIKK=[648.9+k*(666.4-648.9)/40 for k in range(40)]+[629.6+k*0.55 for k in range(32) if 629.6+k*0.55<647.4]+[1009.2+k*0.6 for k in range(17)]
spor=[(t,KV[n%3],0.7,0) for n,t in enumerate(sorted(KNURV))]+[(t,sv,0.5,0) for t in SVEIP]+[(t+0.1,sw,0.55,0) for t in SVAMP]+[(t,po,0.25,0) for t in POP]+[(t,pl,0.3,0) for t in PLING]
spor+=[(t,tk,0.35,0) for t in TIKK]+[(608.42,kn2,0.6,0),(926.05,kn2,0.6,0),(614.0,al,0.35,0),(602.6,bo,0.3,0)]
KS=[q for q in k if q[4]=='K'][-1][1]
for tt,y,v in [(2.1,tk,0.3),(2.7,tk,0.3),(3.3,tk,0.3),(3.9,tk,0.3),(4.5,tk,0.3),(6.0,al,0.3)]:   # kald start (videotid)
    i=int(tt*sr); n=min(len(y),len(x)-i); x[i:i+n]+=y[:n]*v
for t,y,v,fo in spor:
    i=max(0,int((M(t)-fo)*sr)); n=min(len(y),len(x)-i); x[i:i+n]+=y[:n]*v
sf.write('opptak_lyd_fx.wav',x,sr,subtype='PCM_24'); print('ok')
