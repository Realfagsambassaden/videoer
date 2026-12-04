# Gjør lyden i ekstratakene (biter fra et nytt opptak) lik resten: EQ (1/3-oktav), talenivå og romtone fra nabobitene.
# Bruk (i arbeidsmappa, etter sett_opptak.py og før fx.py): python3 lydmatch_biter.py opptak_lyd.wav kart.json [grense=3000]
# Biter i kart.json med kildetid ≥ grense regnes som ekstratake. Referanse: opptil 25 s vanlig lyd før og etter hver bit.
import sys, json, numpy as np, soundfile as sf
from scipy.signal import welch, firwin2, fftconvolve
fil, kartfil = sys.argv[1], sys.argv[2]; G = float(sys.argv[3]) if len(sys.argv) > 3 else 3000
x, sr = sf.read(fil, dtype='float64'); mono = x.ndim == 1
if mono: x = x[:, None]
k = json.load(open(kartfil)); ny = [(q[0], q[1]) for q in k if q[2] >= G]
vanlig = [(q[0], q[1]) for q in k if q[2] < G and q[4] != 'K']
def spek(y):
    f = 1024; fr = y[:len(y) // f * f].reshape(-1, f); e = np.sqrt((fr ** 2).mean(1))
    sp = fr[e > np.percentile(e, 40)].ravel(); F, P = welch(sp, sr, nperseg=4096); return F, P, np.sqrt((sp ** 2).mean())
def stoy(y):
    f = 1024; fr = y[:len(y) // f * f].reshape(-1, f); e = np.sqrt((fr ** 2).mean(1)); return np.percentile(e, 10), fr[e < np.percentile(e, 12)].ravel()
ut = x.copy()
for a, b in ny:
    ref = np.concatenate([x[int(max(p, a - 25) * sr):int(min(q, a) * sr), 0] for p, q in vanlig if q <= a and q > a - 25] +
                         [x[int(max(p, b) * sr):int(min(q, b + 25) * sr), 0] for p, q in vanlig if p >= b and p < b + 25] + [np.zeros(0)])
    if len(ref) < sr * 3: print('for lite referanse ved', a); continue
    ia, ib = int(a * sr), int(b * sr); e0 = x[ia:ib, 0]
    F, Pr, rr = spek(ref); _, Pe, _ = spek(e0)
    g = np.zeros_like(F)
    for i, f in enumerate(F):
        m = (F >= f / 2 ** (1 / 6)) & (F <= f * 2 ** (1 / 6)) if f > 0 else F < 20
        g[i] = 10 * np.log10((Pr[m].mean() + 1e-20) / (Pe[m].mean() + 1e-20))
    g = np.clip(g, -6, 10); g[F < 50] = 0
    h = firwin2(2047, F / (sr / 2), 10 ** (g / 20))
    for c in range(x.shape[1]):
        y = fftconvolve(x[max(0, ia - 4096):ib + 4096, c], h, mode='same')[ia - max(0, ia - 4096):][:ib - ia]
        _, _, re = spek(y); y = y * rr / re
        nr, rom = stoy(ref); ne, _ = stoy(y)
        if nr > ne and len(rom): kk = np.sqrt(nr ** 2 - ne ** 2) / np.sqrt((rom ** 2).mean()); y = y + np.tile(rom, len(y) // len(rom) + 1)[:len(y)] * kk
        n = int(0.03 * sr); w = np.linspace(0, 1, n)
        y[:n] = x[ia:ia + n, c] * (1 - w) + y[:n] * w; y[-n:] = y[-n:] * (1 - w) + x[ib - n:ib, c] * w
        ut[ia:ib, c] = y
    print(f'{a:.2f}–{b:.2f}: nivå {20*np.log10(rr/re):+.1f} dB, EQ (200/1k/3k/8k):', [round(float(np.interp(q, F, g)), 1) for q in [200, 1000, 3000, 8000]], f'støy ref {20*np.log10(nr):.0f} / ny {20*np.log10(ne):.0f} dB')
sf.write(fil, ut[:, 0] if mono else ut, sr, subtype='PCM_24')
