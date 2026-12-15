# Lager biter (25 fps-rutenett) fra edl.py. Steg 1 (plan): python3 lag_biter.py plan <lyd16k.wav>  → biter_plan.json + kutt.sh (kjøres på Macen,
# kutter rett fra ProRes-opptaket, som er intra-kodet og derfor bildenøyaktig). Steg 2 (pad): python3 lag_biter.py pad <mappe med b_NN.mkv> → filer.json/biter.json
import json, sys, os, subprocess, soundfile as sf, numpy as np
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'edl.py')).read())
F=lambda t: round(t*25)/25
if sys.argv[1]=='plan':
    l,sr=sf.read(sys.argv[2],dtype='float32'); h=320
    db=np.array([20*np.log10(np.sqrt((l[i:i+h]**2).mean())+1e-9) for i in range(0,len(l)-h,h)])
    biter=[]
    for a,b,s,m in B:
        if s=='X': biter.append([F(a),F(b),s,m]); continue
        i0,i1=int(a*50),int(b*50); on=db[i0:i1]>-45; idx=np.where(on)[0]
        if 'romtone' in m or len(idx)==0: biter.append([F(a),F(b),s,m]); continue
        ts=a+idx[0]*0.02; on55=np.where(db[i0:i1]>-55)[0]; te=a+on55[-1]*0.02
        start=max(a,ts-0.2); slutt=b if s=='K' else min(b,te+0.3)
        # minst 0.3 s etter siste lyd (læreren 15. desember 2026: «sjekk at du ikke klipper lyden noe sted»): er det stille i opptaket etter b, forlenges biten
        if s!='K' and te+0.3>b:
            j0,j1=int(b*50),int((te+0.42)*50)
            if j1<=len(db) and (db[j0:j1]<-55).all(): slutt=te+0.32
        if 'START' in globals() and a in START: start=START[a]
        run=0; kutt=[]
        for k,v in enumerate(on):
            if not v: run+=1
            else:
                if run*0.02>0.85 and k-run>idx[0]: kutt.append((a+(k-run)*0.02, a+k*0.02))
                run=0
        cur=start
        for p0,p1 in kutt:
            if p0<=cur: continue
            biter.append([F(cur),F(p0+0.25),s,m]); cur=p1-0.25
        biter.append([F(cur),F(slutt),s,m])
    if 'SLUTT' in globals():   # håndsatte slutter (edl.py): halen av ordet går forbi der planen ellers ville kuttet
        for q in biter:
            for b0,b1 in SLUTT.items():
                if abs(q[1]-b0)<0.03: q[1]=F(b1)
    with open('kutt.sh','w') as k:
        k.write('# Kjøres i _arbeidsfiler/pde9 på Macen: bash kutt.sh <fra> <til>\nS=../../9_take1.mov\n')
        for i,q in enumerate(biter):
            a,b=q[0],q[1]; n=round((b-a)*25); q.append(n)
            k.write(f'[ $1 -le {i} ] && [ {i} -le $2 ] && [ ! -f c_{a:07.2f}.mkv ] && ffmpeg -v error -y -ss {a:.3f} -i $S -frames:v {n} -af atrim=end_sample={n*1920} -c:v libx264 -preset veryfast -crf 14 -pix_fmt yuv420p -c:a pcm_s16le c_{a:07.2f}.mkv\n')
    json.dump(biter,open('biter_plan.json','w'),indent=0)
    print(len(biter),'biter',round(sum(q[4] for q in biter)/25,1),'s')
else:
    mappe=os.path.abspath(sys.argv[2]); B2=json.load(open('biter_plan.json')); filer=[]
    for i,q in enumerate(B2):
        a,b,s,m,n=q; f=f'{mappe}/c_{a:07.2f}.mkv'; filer.append(f)
        if s=='X' and ('SLAG' in m or 'FART=' in m):   # speedes opp (SLAG 2.5×, ellers FART=k), stille lyd
            k=float(m.split('FART=')[1].split()[0]) if 'FART=' in m else 2.5; m2=round(n/k); tmp=f'{os.getcwd()}/x_{a:07.2f}.mkv'
            if not os.path.exists(tmp):
                subprocess.run(['ffmpeg','-v','error','-y','-i',f,'-f','lavfi','-i','anullsrc=r=48000:cl=stereo','-map','0:v','-map','1:a','-vf',f'setpts=PTS/{k}','-frames:v',str(m2),'-af',f'atrim=end_sample={m2*1920}','-r','25','-c:v','libx264','-preset','veryfast','-crf','14','-pix_fmt','yuv420p','-c:a','pcm_s16le',tmp],check=True)
            filer[-1]=tmp; q[1]=round(a+m2*k/25,2); q[4]=m2; q.append(k)
        if m.startswith('§') and (i==0 or B2[i-1][3]!=m) and not (i>0 and B2[i-1][2]=='K'):
            P=PAUSE.get(a,25) if 'PAUSE' in globals() else 25; tmp=f'{os.getcwd()}/p_{a:07.2f}.mkv'   # 1 s pause foran nytt steg: læreren skjules, tavla viser en overgang
            if not os.path.exists(tmp):
                subprocess.run(['ffmpeg','-v','error','-y','-i',f,'-vf',f'tpad=start={P}:start_mode=clone','-af',f'adelay={P*40}:all=1,atrim=end_sample={(n+P)*1920}','-c:v','libx264','-preset','veryfast','-crf','14','-pix_fmt','yuv420p','-c:a','pcm_s16le',tmp],check=True)
            filer[-1]=tmp; q[0]=round(a-P/25,2); q[4]=n+P
    json.dump(B2,open('biter.json','w'),indent=0); json.dump(filer,open('filer.json','w'))
    print(len(B2),'biter',round(sum(q[4] for q in B2)/25,1),'s')
