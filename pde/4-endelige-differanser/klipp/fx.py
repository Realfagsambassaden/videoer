# Lyd for «Endelige differanser»: stemmen renses (høypass, mild støyreduksjon, kompressor, de-esser), så legges lydeffektene på.
# Kjøres i arbeidsmappa: python3 fx.py <kart.json>  (opptak_lyd.wav → opptak_lyd_fx.wav)
import json, sys, subprocess, numpy as np, soundfile as sf
from scipy.signal import resample_poly
VT='/home/claude/videoer/_verktoy/lyd/'
k=json.load(open(sys.argv[1]))
def M(T):
    for a,b,c,d,s in k:
        if c<=T<=d: return a+(T-c)*(b-a)/(d-c)
    return min(a for a,b,c,d,s in k if c>T)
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
VISK=[926.7]       # viskelæret tar alt unntatt sentralformelen
BOING=[929.0]      # sentralformelen forsvinner
FALL=[689.6]       # «lim h→0» detter ned og ut
SLAG=[166.9,607.5,683.9]          # svosj med slag – slaget (0.6 s inn i lyden) treffer når tallet/ordet smeller inn
POP=[1330.8,1334.0,941.5,929.45,725.5,979.4,61.0,61.9,62.8,63.4,69.6,70.6,103.4,149.4,701.4,962.1,972.3,1205.0,1255.4,1356.5,645.4,656.3,663.2,779.7,788.0,933.8,945.0]
FLY=[112.8,113.6,114.3,114.9,115.5]   # avanserte operasjoner som flyr ut i rommet: pop + svisj
SMOKK=[]
PLING=[986.0,989.0,1084.5]
KNUS=[1227.9]
KV=[last(f'knurv_ekte_{i}.wav') for i in (1,2,3)]   # lærerens eget opptak av et ark som krølles (2. desember 2026)
spor=[(t,KV[n%3],0.7,0) for n,t in enumerate(sorted(KNURV))]+[(t,sv,0.5,0) for t in SVEIP]+[(t+0.1,sw,0.55,0) for t in SVAMP]+[(1331.0,kn2,0.35,0)]+[(t,sv,0.4,0) for t in VISK]+[(t,bo,0.45,0) for t in BOING]+[(t,fa,0.3,0) for t in FALL]+[(t,sl,0.5,0.6) for t in SLAG]+[(t,po,0.25,0) for t in POP+FLY]+[(t+0.7,sv,0.3,0) for t in FLY]+[(t,sm,0.45,0) for t in SMOKK]+[(t,pl,0.4,0) for t in PLING]+[(t,kn,0.85,0.0) for t in KNUS]
for t,y,v,fo in spor:
    i=max(0,int((M(t)-fo)*sr)); n=min(len(y),len(x)-i); x[i:i+n]+=y[:n]*v
sf.write('opptak_lyd_fx.wav',x,sr,subtype='PCM_24'); print('ok')
