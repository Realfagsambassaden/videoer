"""Kjøres på Macen i SoMe/_arbeid/olbers. python3 lag_kilde.py reel|tiktok
Lager src_<v>.mp4 (720p25, speedet 1.12x) + kart_<v>.json (bit, kildetid -> ny tid)."""
import sys, json, subprocess, os
FART = 1.12
K1 = '../../MørkNattehimmel_1.mov'; K2 = '../../MørkNattehimmel_2.mov'
SVAR = [('k1', 276.10, 283.45, 'svar1'), ('k1', 256.17, 260.80, 'svar2'), ('k1', 286.30, 293.60, 'svar3')]
V = {
    'reel': [('k2', 50.55, 52.25, 'spm'), ('k2', 55.15, 60.20, 'sur'), ('k2', 60.45, 82.95, 'paradoks'),
             ('k1', 119.05, 123.25, 'navn'), ('k1', 175.75, 186.00, 'kepler'), ('k1', 198.20, 206.25, 'olbers1'),
             ('k1', 210.60, 217.62, 'olbers2'), ('k1', 230.00, 237.95, 'stov')] + SVAR,
    'tiktok': [('k1', 20.50, 23.95, 'krok'), ('k1', 24.30, 28.45, 'krok2'), ('k1', 98.55, 115.75, 'paradoks'),
               ('k1', 119.05, 123.25, 'navn')] + SVAR,
}
V = {k: [tuple(x) for x in b] for k, b in json.load(open('biter.json')).items()}
v = sys.argv[1]; kart = []; t = 0; liste = []
for i, (k, a, e, navn) in enumerate(V[v]):
    src = K1 if k == 'k1' else K2
    n = round((e - a) * 25); d = n * 0.04
    f = os.path.expanduser(f'~/olbtmp/p_{v}_{i}.mov')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{a:.3f}', '-i', src, '-frames:v', str(n), '-c:v', 'prores_ks', '-profile:v', '2',
                    '-af', f'aresample=48000,apad,atrim=end_sample={n * 1920},afade=t=in:d=0.02,afade=t=out:st={d - 0.04:.3f}:d=0.04',
                    '-c:a', 'pcm_s16le', '-ar', '48000', '-ac', '1', f], check=True)
    liste.append(f"file '{f}'")
    kart.append({'navn': navn, 'kilde': k, 'fra': a, 'til': e, 'start': t / FART, 'slutt': (t + d) / FART})
    t += d
open(os.path.expanduser(f'~/olbtmp/liste_{v}.txt'), 'w').write('\n'.join(liste) + '\n')
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', os.path.expanduser(f'~/olbtmp/liste_{v}.txt'),
                '-filter_complex', f'[0:v]setpts=PTS/{FART},fps=25[v];[0:a]atempo={FART}[a]', '-map', '[v]', '-map', '[a]',
                '-c:v', 'libx264', '-preset', 'medium', '-crf', '12', '-pix_fmt', 'yuv420p', '-c:a', 'pcm_s16le', f'src_{v}.mov'], check=True)
json.dump({'kart': kart, 'lengde': t / FART, 'fart': FART}, open(f'kart_{v}.json', 'w'), indent=1)
print(v, 'lengde', round(t / FART, 2))
