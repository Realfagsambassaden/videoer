# Lager tre lydeffekter (3. desember 2026): tromme.wav (tungt trommeslag til stegtallene),
# knake.wav (knaking/knirking i hjernen når læreren tenker) og fløyte.wav (komisk glidefløyte når noe vinkes inn).
import numpy as np, soundfile as sf
sr=48000; rng=np.random.default_rng(3)
def env(n,a,d): t=np.arange(n)/sr; return np.minimum(t/a,1)*np.exp(-t/d)
# tromme: dyp bass med tonehøyde som synker + kort slag av støy + litt rom
n=int(1.2*sr); t=np.arange(n)/sr
f=48+70*np.exp(-t/0.05); fase=2*np.pi*np.cumsum(f)/sr
bass=np.sin(fase)*env(n,0.002,0.35)
slag=rng.normal(0,1,n)*env(n,0.001,0.025); 
from scipy.signal import butter,sosfilt
slag=sosfilt(butter(2,[150,2500],'bandpass',fs=sr,output='sos'),slag)
x=bass*0.9+slag*0.5
x=x+0.25*np.concatenate([np.zeros(int(0.03*sr)),x[:-int(0.03*sr)]])
x=np.tanh(x*1.4); x/=np.abs(x).max(); sf.write('tromme.wav',x*0.95,sr)
# knake: fire korte knekk med litt tonalt knirk
n=int(0.9*sr); y=np.zeros(n)
for k,t0 in enumerate([0.0,0.17,0.31,0.52]):
    i=int(t0*sr); L=int(0.045*sr); tt=np.arange(L)/sr
    c=rng.normal(0,1,L)*np.exp(-tt/0.008)+0.6*np.sin(2*np.pi*(900+300*k)*tt)*np.exp(-tt/0.015)
    y[i:i+L]+=c*(0.8+0.2*k%2)
y=sosfilt(butter(2,[300,6000],'bandpass',fs=sr,output='sos'),y); y/=np.abs(y).max(); sf.write('knake.wav',y*0.8,sr)
# fløyte: glidefløyte opp (komisk «fiuuu»)
n=int(0.55*sr); t=np.arange(n)/sr
f=700+1600*(t/t[-1])**1.5; fase=2*np.pi*np.cumsum(f)/sr
z=np.sin(fase)*(1+0.03*np.sin(2*np.pi*7*t))*np.minimum(t/0.03,1)*np.minimum((t[-1]-t)/0.08,1)
z+=0.2*np.sin(2*fase); z/=np.abs(z).max(); sf.write('fløyte.wav',z*0.6,sr)
print('ok')
