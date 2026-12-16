"""Setter sammen opptaket for én versjon og speeder det opp.
python3 lag_kilde.py reel|tiktok  -> opptak/src_<v>.mov + opptak/kart_<v>.json
Biter er i «gammel k-tid» (k.mov). ('PAUSE', a, b) = bit rett fra r.mov (kunstpause).
"""
import sys, json, subprocess
FART = 1.12
PAUSE = ('PAUSE', 61.52, 62.32)
V = {
    'reel': [(0.6, 3.44), PAUSE, (3.44, 41.56), (42.62, 50.30), (50.62, 70.20), (70.50, 80.72), (81.28, 84.20)],
    'tiktok': [(0.6, 3.44), PAUSE, (3.44, 6.40), (11.40, 16.40), (16.60, 27.10), (56.44, 62.98), (63.08, 70.20), (70.50, 75.92), (76.10, 80.72), (81.28, 83.76)],
}
v = sys.argv[1]; biter = V[v]; kart = []; t = 0; liste = []
for i, b in enumerate(biter):
    if b[0] == 'PAUSE': src, a, e, ok = 'opptak/r.mov', b[1], b[2], None
    else: src, a, e, ok = 'opptak/k.mov', b[0], b[1], b[0]
    n = round((e - a) * 25); d = n * 0.04
    f = f'opptak/p_{v}_{i}.mov'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{a:.3f}', '-i', src, '-frames:v', str(n), '-c:v', 'prores_ks', '-profile:v', '3',
                    '-af', f'aresample=48000,apad,atrim=end_sample={n * 1920},afade=t=in:d=0.012,afade=t=out:st={d - 0.015:.3f}:d=0.015',
                    '-c:a', 'pcm_s16le', '-ar', '48000', f], check=True)
    liste.append(f"file '{f.split('/')[1]}'")
    if ok is not None: kart.append([ok, ok + d, t / FART])
    t += d
open('opptak/liste.txt', 'w').write('\n'.join(liste) + '\n')
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', 'opptak/liste.txt',
                '-filter_complex', f'[0:v]setpts=PTS/{FART},fps=25[v];[0:a]atempo={FART}[a]', '-map', '[v]', '-map', '[a]',
                '-c:v', 'prores_ks', '-profile:v', '3', '-c:a', 'pcm_s16le', f'opptak/src_{v}.mov'], check=True)
json.dump({'kart': kart, 'lengde': t / FART, 'fart': FART}, open(f'opptak/kart_{v}.json', 'w'))
print(v, 'lengde', round(t / FART, 2))
