# Syntetisk lyd: filmrull/projektor som raser forbi (1.0 s) – klikk ~24/s + sus som stiger og faller. Bruk: python3 lag_filmrull.py ut.wav
import sys,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt
sr=48000;T=1.0;n=int(T*sr);t=np.arange(n)/sr;rng=np.random.default_rng(3)
env=np.sin(np.pi*t/T)**1.5
sus=sosfilt(butter(2,[400,6000],'bandpass',fs=sr,output='sos'),rng.normal(0,1,n))*0.35
y=sus*env
f=np.linspace(18,30,n);ph=np.cumsum(f)/sr
for k in np.where(np.diff(np.floor(ph))>0)[0]:
    L=int(0.012*sr);c=rng.normal(0,1,L)*np.exp(-np.linspace(0,9,L));c=sosfilt(butter(2,[1500,7000],'bandpass',fs=sr,output='sos'),c)
    y[k:k+L]+=c[:n-k]*0.9*env[k]
y/=np.abs(y).max()*1.1
sf.write(sys.argv[1],np.stack([y,np.roll(y,30)],1).astype('float32'),sr,subtype='PCM_16')
