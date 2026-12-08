# Måler forsinkelsen mellom munnbevegelse og lyd per opptaksfil. Kjøres i arbeidsmappa (opptak_v.mkv, opptak_lyd.wav, kart.json): python3 mal_leppesynk.py
# Gruppene: m7 = hovedopptak, slutt = kildetid 2000–3000, nye = ≥ 3000. Sammenlign toppene: forskjellen er hvor mye ekstra forskyvning en gruppe trenger.
import cv2, numpy as np, json, subprocess, sys, wave
k=json.load(open('kart.json'))
w=wave.open('opptak_lyd.wav');sr=w.getframerate();ch=w.getnchannels()
a=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(float).reshape(-1,ch).mean(1)
cap=cv2.VideoCapture('opptak_v.mkv'); n=int(cap.get(7)); fps=25

mot=np.zeros(n); prev=None; box=None; fr=[]
i=0
while True:
  ok,f=cap.read()
  if not ok: break
  g=cv2.cvtColor(f,cv2.COLOR_BGR2GRAY)
  if i%5==0:
    b,gg,r=[f[...,c].astype(int) for c in range(3)]
    ng=(gg-np.maximum(r,b)<25)
    rows=np.nonzero(ng[:,300:1000].sum(1)>15)[0]
    if len(rows):
      top=rows[0]; band=ng[top:top+120,300:1000]; xs=np.nonzero(band.sum(0))[0]
      cx=300+int(np.median(np.nonzero(band)[1])) if band.any() else 640
      box=(cx-70,top+215,cx+70,top+300)
  if box is not None:
    m=g[box[1]:box[3],box[0]:box[2]].astype(float)
    if prev is not None and prev.shape==m.shape: mot[i]=np.abs(m-prev).mean()
    prev=m
  i+=1
n=i;mot=mot[:n]
env=np.array([np.sqrt((a[int(j*sr/fps):int((j+1)*sr/fps)]**2).mean()+1) for j in range(n)])
env=np.log(env)
def z(x): x=x-np.convolve(x,np.ones(25)/25,'same'); return (x-x.mean())/(x.std()+1e-9)
for q in k:
  s,e=int(q[0]*fps),int(q[1]*fps)
  if e-s<75: continue
  M=z(mot[s:e]);E=z(env[s:e]); best=None
  for L in range(-12,13):   # L>0: bildet etter lyden
    if L>=0: c=np.mean(M[L:]*E[:len(E)-L])
    else: c=np.mean(M[:L]*E[-L:])
    if best is None or c>best[1]: best=(L,c)
  print(q[2],q[0],round(best[0]/fps,2),round(best[1],2))
G={}
for q in k:
  s,e=int(q[0]*fps),int(q[1]*fps)
  if e-s<40: continue
  grp='slutt' if 2000<=q[2]<3000 else ('nye' if q[2]>=3000 else 'm7')
  M=z(mot[s:e]);E=z(env[s:e])
  cs=[]
  for L in range(-15,16):
    cs.append(np.sum(M[L:]*E[:len(E)-L]) if L>=0 else np.sum(M[:L]*E[-L:]))
  G[grp]=G.get(grp,0)+np.array(cs)
for g,c in G.items():
  L=np.argmax(c)-15; print(g,L/fps,[round(x/abs(c).max(),2) for x in c])
