# Lyd for «Randverdiproblem» (PDE film 5): stemmen renses (høypass, mild støyreduksjon, kompressor, de-esser), så legges lydeffektene på.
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
subprocess.run(['ffmpeg','-v','error','-y','-i','opptak_lyd.wav','-af','highpass=f=75,afftdn=nr=10:nf=-40:tn=1,acompressor=threshold=-22dB:ratio=2.5:attack=8:release=180:makeup=2.5,deesser=i=0.35','-ar','48000','-ac','1','-c:a','pcm_s24le','stemme.wav'],check=True)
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
KNURV=[t for t,y in TYP.items() if y=='knurv']; SVEIP=[t for t,y in TYP.items() if y=='sveip']; SVAMP=[t for t,y in TYP.items() if y=='svamp']
POP=[18.3,20.5,66.7,67.2,215.2,226.3,276.5,287.0,290.8,316.3,405.85,406.2,406.55,406.9,407.45,407.7,407.95,408.2,411.4,628.4,628.95,629.5,630.05,643.6,648.0,730.4,941.2,941.7,942.2,942.7]
PLING=[777.0,853.2]
KV=[last(f'knurv_ekte_{i}.wav') for i in (1,2,3)]   # lærerens eget opptak av et ark som krølles (2. desember 2026)
spor=[(t,KV[n%3],0.7,0) for n,t in enumerate(sorted(KNURV))]+[(t,sv,0.5,0) for t in SVEIP]+[(t+0.1,sw,0.55,0) for t in SVAMP]+[(t,po,0.25,0) for t in POP]+[(t,pl,0.4,0) for t in PLING]+[(949.4,kn2,0.35,0)]
for t,y,v,fo in spor:
    i=max(0,int((M(t)-fo)*sr)); n=min(len(y),len(x)-i); x[i:i+n]+=y[:n]*v
# tikking mens læreren «regner i hodet» (den speedede biten)
t0,t1=M(748.62),M(764.98)
for t in np.arange(t0,t1,0.125):
    i=int(t*sr); L=int(0.012*sr); c=np.random.default_rng(int(t*100)).normal(0,1,L)*np.exp(-np.linspace(0,8,L))*0.12
    x[i:i+L]+=c[:max(0,min(L,len(x)-i))]
sf.write('opptak_lyd_fx.wav',x,sr,subtype='PCM_24'); print('ok')
