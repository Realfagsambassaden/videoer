# Lyd for «Endelige differanser»: stemmen renses (høypass, mild støyreduksjon, kompressor, de-esser), så legges lydeffektene på.
# Kjøres i arbeidsmappa: python3 fx.py <kart.json>  (opptak_lyd.wav → opptak_lyd_fx.wav)
import json, sys, subprocess, numpy as np, soundfile as sf
from scipy.signal import resample_poly
VT='/home/claude/videoer/_verktoy/lyd/'
k=json.load(open(sys.argv[1]))
def M(T):
    for a,b,c,d,s in k:
        if c<=T<=d: return a+T-c
    return min(a for a,b,c,d,s in k if c>T)
subprocess.run(['ffmpeg','-v','error','-y','-i','opptak_lyd.wav','-af','highpass=f=75,afftdn=nr=10:nf=-40:tn=1,acompressor=threshold=-22dB:ratio=2.5:attack=8:release=180:makeup=2.5,deesser=i=0.35','-ar','48000','-ac','1','-c:a','pcm_s24le','stemme.wav'],check=True)
x,sr=sf.read('stemme.wav',dtype='float32')
def last(f):
    y,r=sf.read(VT+f,dtype='float32')
    if y.ndim>1: y=y.mean(1)
    if r!=sr: y=resample_poly(y,sr,r).astype('float32')
    return y
sv,po,sm,pl,sl,kn=last('overgang-svosj.wav'),last('pop.wav'),last('smokk.wav'),last('pling.wav'),last('overgang-svosj-med-slag.wav'),last('knus.wav')
SVISJ=[146.0,333.9,352.5,375.9,778.2,815.4,929.5,1073.5,1188.5,1329.7]
SLAG=[166.9,607.3,683.9]          # svosj med slag – slaget (0.6 s inn i lyden) treffer når tallet/ordet smeller inn
POP=[61.0,61.9,62.8,63.4,69.6,103.4,149.4,701.4,962.1,972.3,1205.0,1255.4,1356.5,645.4,656.3,663.2]
SMOKK=[70.6,689.0,689.3]
PLING=[180.6,986.0,1084.5]
KNUS=[1227.9]
spor=[(t,sv,0.45,0) for t in SVISJ]+[(t,sl,0.5,0.6) for t in SLAG]+[(t,po,0.25,0) for t in POP]+[(t,sm,0.45,0) for t in SMOKK]+[(t,pl,0.4,0) for t in PLING]+[(t,kn,0.8,0.0) for t in KNUS]
for t,y,v,fo in spor:
    i=max(0,int((M(t)-fo)*sr)); n=min(len(y),len(x)-i); x[i:i+n]+=y[:n]*v
sf.write('opptak_lyd_fx.wav',x,sr,subtype='PCM_24'); print('ok')
