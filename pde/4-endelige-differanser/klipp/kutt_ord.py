# Kutter bort enkeltord inne i en bit (etter «lag_biter.py pad»): KUTT = [(kildestart, kildeslutt)] på 25 fps-rutenettet.
# «store» i «det kaller vi da bare store U i» (u_i er den eksakte verdien – læreren ville stryke «store»).
import json, subprocess, os
KUTT=[(646.76,647.28)]   # 647.28: hele halen av «store» skal bort (lydrest i utkast 3)
B=json.load(open('biter.json')); F=json.load(open('filer.json')); B2=[]; F2=[]
for q,f in zip(B,F):
    a,b=q[0],q[1]; hit=[k for k in KUTT if a<k[0]<k[1]<b]
    if not hit: B2.append(q); F2.append(f); continue
    k0,k1=hit[0]
    for (s,e,nav) in [(a,k0,'A'),(k1,b,'B')]:
        n=round((e-s)*25); ut=f'{os.getcwd()}/o_{a:07.2f}{nav}.mkv'
        subprocess.run(['ffmpeg','-v','error','-y','-ss',f'{s-a:.3f}','-i',f,'-frames:v',str(n),'-af',f'atrim=end_sample={n*1920}','-c:v','libx264','-preset','veryfast','-crf','14','-pix_fmt','yuv420p','-c:a','pcm_s16le',ut],check=True)
        B2.append([s,e,q[2],q[3]+('' if nav=='A' else ' (etter kutt)'),n]); F2.append(ut)
json.dump(B2,open('biter.json','w'),indent=0); json.dump(F2,open('filer.json','w')); print(len(B2),'biter')
