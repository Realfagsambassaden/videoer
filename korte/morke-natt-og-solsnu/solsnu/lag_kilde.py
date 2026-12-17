"""Lager src_<v>.mov (720p25, 1.12x) + kart_<v>.json fra mezz.mov. Biter deles automatisk der pausene er >0.4 s."""
import sys, json, subprocess, numpy as np, os
FART = 1.12
V = {
 'reel': [(13.0,20.0,'krok'),(53.0,67.9,'tall'),(102.3,112.5,'ikke'),(176.9,186.0,'appelsin'),(317.2,335.6,'forklaring'),('VO',15.5,27.35,'vo'),('VO',38.1,48.1,'vo2'),
          (341.7,349.6,'mandag'),(356.5,359.6,'solverv'),(383.7,391.4,'kaldest'),(416.0,429.7,'havet'),(468.85,472.35,'slutt')],
}
V['tiktok'] = V['reel'][:9]
x = np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','proxy.mp4','-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,dtype=np.float32)
en = np.array([20*np.log10(np.sqrt(np.mean(x[i:i+640]**2))+1e-9) for i in range(0,len(x)-640,640)])
thr = max(np.percentile(en,30),-46)
def del_opp(a,e):
    i0,i1 = int(round(a/0.04)),int(round(e/0.04)); tale = en[i0:i1]>thr; seg=[];s=None;st=0
    for i,t in enumerate(tale):
        if t:
            if s is None: s=i
            st=0
        elif s is not None:
            st+=1
            if st*0.04>=0.40: seg.append([s,i-st+1]); s=None; st=0
    if s is not None: seg.append([s,len(tale)])
    seg=[q for q in seg if (q[1]-q[0])*0.04>0.1]; out=[]
    for j,(s0,s1) in enumerate(seg):
        fa=a+s0*0.04-(0.10 if j==0 else 0.11); fe=a+s1*0.04+(0.30 if j==len(seg)-1 else 0.11)
        out.append((max(a,fa),min(e,fe)))
    return out
v = sys.argv[1]; kart=[]; t=0; liste=[]; os.makedirs('tmp',exist_ok=True)
for item in V[v]:
    if item[0] == 'VO':
        _, fa, fe, navn = item; n = round((fe-fa)*25); d = n*0.04; f=f'tmp/p_{len(liste)}.mov'
        subprocess.run(['ffmpeg','-v','error','-y','-ss','330','-i','mezz.mov','-ss',f'{fa:.3f}','-i','vo.m4a','-map','0:v','-map','1:a','-frames:v',str(n),'-c:v','libx264','-crf','12','-preset','veryfast',
            '-af',f'highpass=f=80,volume=-3.5dB,aresample=48000,apad,atrim=end_sample={n*1920},afade=t=in:d=0.02,afade=t=out:st={d-0.04:.3f}:d=0.04','-c:a','pcm_s16le','-ar','48000','-ac','1',f],check=True)
        liste.append(f"file '{os.path.abspath(f)}'"); kart.append({'navn':navn,'kilde':'vo','fra':fa,'til':fe,'start':t/FART,'slutt':(t+d)/FART}); t+=d; continue
    a,e,navn = item
    for (fa,fe) in del_opp(a,e):
        n = round((fe-fa)*25); d = n*0.04; f=f'tmp/p_{len(liste)}.mov'
        subprocess.run(['ffmpeg','-v','error','-y','-ss',f'{fa:.3f}','-i','mezz.mov','-frames:v',str(n),'-c:v','libx264','-crf','12','-preset','veryfast',
            '-af',f'aresample=48000,apad,atrim=end_sample={n*1920},afade=t=in:d=0.02,afade=t=out:st={d-0.04:.3f}:d=0.04','-c:a','pcm_s16le','-ar','48000','-ac','1',f],check=True)
        liste.append(f"file '{os.path.abspath(f)}'")
        kart.append({'navn':navn,'kilde':'k1','fra':fa,'til':fe,'start':t/FART,'slutt':(t+d)/FART}); t+=d
open('tmp/liste.txt','w').write('\n'.join(liste)+'\n')
subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i','tmp/liste.txt','-filter_complex',f'[0:v]setpts=PTS/{FART},fps=25[v];[0:a]atempo={FART}[a]',
    '-map','[v]','-map','[a]','-c:v','libx264','-crf','12','-preset','veryfast','-pix_fmt','yuv420p','-c:a','pcm_s16le',f'src_{v}.mov'],check=True)
json.dump({'kart':kart,'lengde':t/FART,'fart':FART},open(f'kart_{v}.json','w'),indent=1)
print(v,'lengde',round(t/FART,2),len(kart),'biter')
