"""Eksamenstips #3: setter sammen læreren (grønnskjerm, nøklet) og skjermopptaket av Claude-samtalen
til én stående 1080x1920-video (komp.mp4) med lyd. lag.py legger på teksting, stempler og sluttkort."""
import subprocess, os, sys
from PIL import Image
U = '/mnt/user-data/uploads/Filmprosjekt/Eksamenstips'
KI = U + '/_arbeid/tips3/ki.mov'
SK = U + '/Tips 3/Screen Recording 2026-12-04 at 09.49.00.mov'
V = '/home/claude/videoer/_verktoy'
F = 1.08; FPS = 30
VAR = sys.argv[1] if len(sys.argv) > 1 else 'skjerm'   # 'skjerm' = skjermopptaket, 'chat' = egne snakkebobler (chat.js)
T = 'tmp' if VAR == 'skjerm' else 'tmp_' + VAR; os.makedirs(T, exist_ok=True)
KEY = "chromakey=0x46960f:0.11:0.03,despill=green"
# bakgrunn
bg = Image.new('RGB', (1080, 1920), (13, 17, 16))
tav = Image.open(V + '/tavle-bakgrunn.webp').convert('RGB')
s = max(1080 / tav.width, 1920 / tav.height); tav = tav.resize((int(tav.width * s) + 1, int(tav.height * s) + 1))
tav = tav.crop((0, 0, 1080, 1920)); bg = Image.blend(bg, tav, 0.12); bg.save(T + '/bg.png')
# lydbiter (kutt i stillhet), og bildeskudd i lærertid: (fra, til, oppsett, skjerm)
LYD = [(9.64, 13.75), (13.75, 18.3), (19.05, 30.6), (64.6, 72.6), (79.6, 84.45)]
# utsnitt i skjermopptaket: (x0, y0, x1, y1) – panorerer fra (x0,y0) til (x1,y1); størrelse 760x688
INN = (300, 560, 300, 560)                 # skrivefeltet
PAN = (820, 100, 170, 160)                 # fra spørsmålet (høyre) til svaret (venstre)
TOPP = (820, 100, 820, 100)
NED = (820, 1000, 820, 1000)
SKUDD = [
    (9.64, 13.75, 'skjerm', (13.0, 18.6, INN)),
    (13.75, 18.3, 'stor', None),
    (19.05, 22.2, 'skjerm', (21.0, 25.5, PAN)),
    (22.2, 24.55, 'skjerm', (25.8, 29.3, PAN)),
    (24.55, 25.3, 'skjerm', (30.3, 33.6, TOPP)),
    (25.3, 25.92, 'skjerm', (38.0, 41.6, NED)),
    (25.92, 27.6, 'skjerm', (43.6, 50.6, PAN)),
    (27.6, 30.6, 'skjerm', (53.0, 58.6, PAN)),
    (64.6, 72.6, 'stor', None),
    (79.6, 84.45, 'stor', None),
]
def ut(T0):   # lærertid -> tid i ferdig video
    acc = 0
    for a, b in LYD:
        if a <= T0 <= b + 1e-6: return (acc + T0 - a) / F
        acc += b - a
    raise ValueError(T0)
def run(c): subprocess.run(c, check=True)
CHATS = {0: ['t1', 't2', 't3', 't4', 's0'], 2: ['s1'], 3: ['s1', 's2'], 4: ['s3'], 5: ['s4', 's5'], 6: ['s7', 's8'], 7: ['s9', 's10']}
def chatkilde(i, d):   # ett bilde per tilstand, like lange deler av skuddet → concat-fil
    st = CHATS[i]; f = f"{T}/chat_{i}.txt"
    open(f, 'w').write(''.join(f"file '{os.path.abspath('tmp')}/chat_{x}.png'\nduration {d/len(st):.4f}\n" for x in st) + f"file '{os.path.abspath('tmp')}/chat_{st[-1]}.png'\n")
    return ['-f', 'concat', '-safe', '0', '-i', f]
deler = []
for i, (a, b, opp, sk) in enumerate(SKUDD):
    n = round(ut(b) * FPS) - round(ut(a) * FPS); d = n / FPS
    inn = ['-loop', '1', '-framerate', str(FPS), '-i', T + '/bg.png', '-ss', str(a), '-t', str(b - a + 0.5), '-i', KI]
    ben = f"[1:v]setpts=(PTS-STARTPTS)/{F},fps={FPS},tpad=stop_mode=clone:stop_duration=2,crop=700:720:290:0,{KEY},"
    if opp == 'stor':
        fc = ben + "scale=1225:-2[b];[0:v][b]overlay=-72:660:shortest=1[v]"
    else:
        s0, s1, (x0, y0, x1, y1) = sk; cw, ch = 760, 688
        cx = f"'{x0}+({x1-x0})*min(max((t/{d}-0.3)/0.6,0),1)'"; cy = f"'{y0}+({y1-y0})*min(max((t/{d}-0.3)/0.6,0),1)'"
        if VAR == 'chat':
            inn += chatkilde(i, d); src = f"[2:v]fps={FPS},tpad=stop_mode=clone:stop_duration=2,"
        else:
            inn += ['-ss', str(s0), '-t', str(s1 - s0 + 0.5), '-i', SK]
            src = f"[2:v]setpts=(PTS-STARTPTS)*{d/(s1-s0)},fps={FPS},tpad=stop_mode=clone:stop_duration=2,crop={cw}:{ch}:{cx}:{cy},"
        fc = (src + f"scale=860:-2,pad=iw+12:ih+12:6:6:0x6ef04a[s];"
              + ben + "scale=640:-2[b];[0:v][s]overlay=104:430[v1];[v1][b]overlay=500:1360:shortest=1[v]")
    o = f"{T}/d{i:02d}.mkv"
    run(['ffmpeg', '-v', 'error', '-y', *inn, '-filter_complex', fc, '-map', '[v]', '-frames:v', str(n), '-c:v', 'libx264', '-crf', '15', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', o])
    deler.append(o); print(o, n)
# finale: LOVE YOU!!! <3 og svaret, med markering (stum)
n1, n2 = 36, 90
if VAR == 'chat':
    for nn, st, o in ((n1, 's11', 'f1'), (n2, 's12', 'f2')):
        run(['ffmpeg', '-v', 'error', '-y', '-loop', '1', '-framerate', str(FPS), '-i', T + '/bg.png', '-loop', '1', '-framerate', str(FPS), '-i', f"tmp/chat_{st}.png", '-filter_complex',
             "[1:v]scale=860:-2,pad=iw+12:ih+12:6:6:0x6ef04a[s];[0:v][s]overlay=104:430[v]", '-map', '[v]', '-frames:v', str(nn), '-c:v', 'libx264', '-crf', '15', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', f"{T}/{o}.mkv"])
else:
    run(['ffmpeg', '-v', 'error', '-y', '-loop', '1', '-framerate', str(FPS), '-i', T + '/bg.png', '-ss', '58.9', '-t', '2', '-i', SK, '-filter_complex',
         f"[1:v]setpts=(PTS-STARTPTS)*{n1/FPS/1.6},fps={FPS},crop=640:580:960:60,scale=860:-2,pad=iw+12:ih+12:6:6:0x6ef04a[s];[0:v][s]overlay=104:430[v]",
         '-map', '[v]', '-frames:v', str(n1), '-c:v', 'libx264', '-crf', '15', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', T + '/f1.mkv'])
    hl = "drawbox=x=712:y=281:w=700:h=36:color=yellow@0.45:t=fill:enable='gte(t,0.5)',drawbox=x=236:y=319:w=612:h=36:color=yellow@0.45:t=fill:enable='gte(t,0.9)'"
    run(['ffmpeg', '-v', 'error', '-y', '-loop', '1', '-framerate', str(FPS), '-i', T + '/bg.png', '-ss', '61.6', '-t', '4', '-i', SK, '-filter_complex',
         f"[1:v]setpts=(PTS-STARTPTS)*{n2/FPS/3.0},fps={FPS},{hl},crop=760:688:'200+300*min(t/{n2/FPS},1)':130,scale=860:-2,pad=iw+12:ih+12:6:6:0x6ef04a[s];[0:v][s]overlay=104:430[v]",
         '-map', '[v]', '-frames:v', str(n2), '-c:v', 'libx264', '-crf', '15', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', T + '/f2.mkv'])
deler += [T + '/f1.mkv', T + '/f2.mkv']
open(T + '/liste.txt', 'w').write(''.join(f"file '{os.path.basename(p)}'\n" for p in deler))
run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', T + '/liste.txt', '-c', 'copy', T + '/video.mkv'])
# lyd
fc = ''.join(f"[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS,afade=t=in:d=0.02,afade=t=out:st={b-a-0.03}:d=0.03[a{i}];" for i, (a, b) in enumerate(LYD))
fc += ''.join(f"[a{i}]" for i in range(len(LYD))) + f"concat=n={len(LYD)}:v=0:a=1,atempo={F},apad=pad_dur={(n1+n2)/FPS + 0.5}[a]"
run(['ffmpeg', '-v', 'error', '-y', '-i', KI, '-filter_complex', fc, '-map', '[a]', '-ar', '48000', '-ac', '2', T + '/lyd.wav'])
run(['ffmpeg', '-v', 'error', '-y', '-i', T + '/video.mkv', '-i', T + '/lyd.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'pcm_s16le', '-shortest', f'komp_{VAR}.mov'])
print('tidsplan:', [(round(ut(a), 2), round(ut(b), 2)) for a, b, *_ in SKUDD])
