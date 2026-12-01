# Syntetisk lyd: slag mot kamera + glass som knuses (egen lyd, ingen lisens). Bruk: python3 lag_knus.py ut.wav
import sys,numpy as np,soundfile as sf
sr=48000;rng=np.random.default_rng(7);T=2.2;n=int(T*sr);y=np.zeros(n)
t=np.arange(n)/sr
# 1) dypt slag (punch): sinus 55->35 Hz med rask decay + klikk
f=55*np.exp(-t*3); ph=2*np.pi*np.cumsum(f)/sr
y+=0.9*np.sin(ph)*np.exp(-t*9)
cl=rng.normal(0,1,int(0.012*sr))*np.exp(-np.linspace(0,8,int(0.012*sr)));y[:len(cl)]+=0.6*cl
# 2) knas: båndpasset støy som eksploderer og dør ut
from scipy.signal import butter,sosfilt
st=int(0.015*sr);nz=rng.normal(0,1,n-st)*np.exp(-np.arange(n-st)/sr*7)
sos=butter(4,[2500,12000],'bandpass',fs=sr,output='sos');y[st:]+=0.55*sosfilt(sos,nz)
# 3) glasskår: mange korte, høye «pling» som faller tilfeldig i 1.3 s
for k in range(140):
    t0=0.02+abs(rng.normal(0,0.35))*(1 if k>30 else 0.15); i0=int(t0*sr)
    if i0>=n: continue
    fr=rng.uniform(2800,9000); L=int(rng.uniform(0.03,0.18)*sr); tt=np.arange(min(L,n-i0))/sr
    amp=rng.uniform(0.04,0.18)*np.exp(-t0*1.6)
    y[i0:i0+len(tt)]+=amp*np.sin(2*np.pi*fr*tt+rng.uniform(0,6))*np.exp(-tt*rng.uniform(25,60))
# litt rom (korte refleksjoner)
for d,a in [(0.023,0.25),(0.041,0.15),(0.067,0.1)]:
    i=int(d*sr);y[i:]+=a*y[:-i]
y/=np.abs(y).max()*1.12
st=np.stack([y,np.roll(y,int(0.0007*sr))],1)
sf.write(sys.argv[1],st.astype('float32'),sr,subtype='PCM_16')
