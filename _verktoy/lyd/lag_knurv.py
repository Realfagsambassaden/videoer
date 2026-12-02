# Syntetisk lyd: et ark som krølles sammen (ca. 0.8 s knitring) + et lite «svusj» når papirballen kastes. Bruk: python3 lag_knurv.py knurv.wav
import sys,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt
sr=48000;T=1.05;n=int(T*sr);rng=np.random.default_rng(7);y=np.zeros(n)
bp=lambda x,a,b:sosfilt(butter(2,[a,b],'bandpass',fs=sr,output='sos'),x)
# knitring: korte klikk med tetthet som stiger og faller (0–0.75 s)
t=0.0
while t<0.78:
    rate=40+520*np.sin(np.pi*min(t/0.75,1))**1.3
    t+=rng.exponential(1/rate)
    L=int(sr*rng.uniform(0.003,0.014));c=rng.normal(0,1,L)*np.exp(-np.linspace(0,rng.uniform(4,9),L))
    c=bp(c,rng.uniform(900,2500),rng.uniform(5000,11000))*rng.uniform(0.2,1.0)
    i=int(t*sr);m=min(L,n-i);y[i:i+m]+=c[:m]
# lav rasling under
tt=np.arange(n)/sr;env=np.clip(np.sin(np.pi*np.clip(tt/0.8,0,1)),0,1)**2
y+=bp(rng.normal(0,1,n),300,2500)*0.18*env
# svusj når ballen kastes (0.72–1.05 s)
e2=np.exp(-((tt-0.86)/0.07)**2);y+=bp(rng.normal(0,1,n),600,4000)*0.5*e2
y/=np.abs(y).max()*1.15
sf.write(sys.argv[1],np.stack([y,np.roll(y,25)],1).astype('float32'),sr,subtype='PCM_16')
