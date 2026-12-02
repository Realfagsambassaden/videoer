# Syntetisk lyd: lysbildefløyte som faller (noe som detter ned og ut), 0.8 s. Bruk: python3 lag_fall.py fall.wav
import sys,numpy as np,soundfile as sf
sr=48000;T=0.8;tt=np.arange(int(T*sr))/sr
f=1500*np.exp(-tt/T*np.log(1500/260))+6*np.sin(2*np.pi*7*tt)*np.linspace(1,6,len(tt))
ph=2*np.pi*np.cumsum(f)/sr
y=(np.sin(ph)+0.25*np.sin(2*ph)+0.08*np.sin(3*ph))*np.minimum(1,tt/0.03)*np.minimum(1,(T-tt)/0.12)
y/=np.abs(y).max()*1.25
sf.write(sys.argv[1],np.stack([y,y],1).astype('float32'),sr,subtype='PCM_16')
