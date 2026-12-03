#!/usr/bin/env python3
"""Fjerner munnklikk og små dunk (korte transienter, under ca. 6 ms) i lærerens stemme.
Bruk: python3 avklikk.py inn.wav ut.wav
Et klikk er en kort topp som stikker mye høyere enn lydnivået rundt (20 ms før og etter).
Toppen erstattes med en myk overgang mellom nabosamplene. Tale med stemme (lengre toner) røres ikke."""
import sys, numpy as np, soundfile as sf
from scipy.ndimage import maximum_filter1d, uniform_filter1d
x, sr = sf.read(sys.argv[1]); mono = x.mean(1) if x.ndim > 1 else x
a = np.abs(mono)
kort = maximum_filter1d(a, int(0.002*sr))                 # toppnivå i 2 ms
env = np.sqrt(uniform_filter1d(mono**2, int(0.030*sr)))   # RMS i 30 ms
bak = np.minimum(np.roll(env, int(0.02*sr)), np.roll(env, -int(0.02*sr)))  # nivået litt før/etter
kand = (kort > 6*np.maximum(bak, 1e-4)) & (kort > 0.01)
# grupper og godta bare korte hendelser (< 6 ms)
idx = np.flatnonzero(kand); n = 0
y = x.copy()
if len(idx):
    grupper = np.split(idx, np.flatnonzero(np.diff(idx) > int(0.001*sr)) + 1)
    for gr in grupper:
        if (gr[-1]-gr[0]) > 0.006*sr: continue
        i0 = max(0, gr[0]-int(0.002*sr)); i1 = min(len(x)-1, gr[-1]+int(0.002*sr))
        L = i1-i0; f = np.hanning(L+2)[1:-1]
        # demp toppen kraftig, men behold romtone
        g = 1 - 0.9*f
        if y.ndim > 1: y[i0:i1] *= g[:, None]
        else: y[i0:i1] *= g
        n += 1
sf.write(sys.argv[2], y, sr, subtype='PCM_16')
print(f'{n} klikk dempet')
