# Lager plan.json (hvor læreren står) fra kart.json + filer.json i arbeidsmappa: stor under kald start, liten nede til høyre ellers,
# fryst i 1 s-pausene (p_*-bitene; overgang.py dekker bildet der), skjult i de lange pausene (PAUSE i edl.py), stor i midten under slaget (x_*-biten). Bruk: python3 lag_plan.py <arbeidsmappe>
import json, sys, os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'edl.py')).read())   # PAUSE
W=sys.argv[1]; k=json.load(open(f'{W}/kart.json')); F=json.load(open(f'{W}/filer.json')); OFF=0.18
assert len(k)==len(F)
seg=[]; cur=None
# «Manus 7 slutt.mov» har bildet ca. 0.18 s mer forsinket enn de andre opptakene (målt med munnbevegelse mot lydstyrke 8. desember 2026;
# læreren: «særlig på slutten så det veldig feil ut»)
def off(q): return OFF
def ny(fra,h,m,o=None): return {"fra":fra,"til":None,"opptak":round(fra+(OFF if o is None else o),2),"hoyde":h,"midt":m,"speil":True,"foran":[0,0,1920,1080]}
for q,f in zip(k,F):
    a,b=q[0],q[1]; n=os.path.basename(f)
    if q[4]=='K': h,m=1080,1250
    elif n.startswith('x_') and False: h,m=1080,960   # (ingen slag i film 5: speedet bit i vanlig størrelse)
    else: h,m=740,1450   # lenger inn, så begge armene synes (læreren 3. desember 2026)
    # 1 s-pausene: læreren står (fryst) – hele bildet krølles sammen av knurv.py. Lange pauser (PAUSE): læreren skjult.
    P=PAUSE.get(round(float(n[2:9]),2),25) if n.startswith('p_') else 25
    # læreren krølles/sveipes vekk med det gamle bildet og tones inn når det nye steget starter (læreren 4. desember 2026: aldri fryst i bakgrunnen)
    start=a+P/25 if n.startswith('p_') else a
    # bildet er forskjøvet OFF s (leppesynk): uten dette viser de siste OFF s før en overgang (eller før introen) læreren fra NESTE bit.
    # Bildet holdes derfor på bitens siste rute de siste OFF s (læreren 7. desember 2026), så det gamle bildet er det som krølles/sveipes vekk.
    if cur and (n.startswith('p_') or (q[4]!='K' and cur.get('k')) or cur.get('o')!=off(q)): cur['maks']=round(cur['til'],2); cur=None
    if cur and (cur['hoyde'],cur['midt'])==(h,m) and abs(cur['til']-start)<1e-6: cur['til']=b; continue
    cur=ny(round(start,2),h,m,off(q)); cur['o']=off(q); cur['til']=b; seg.append(cur)
    if q[4]=='K': cur['k']=1; cur.pop('foran',None)   # kald start: læreren foran kartet (læreren 14. desember 2026)
    if n.startswith('p_'): cur['inn']=0.35
for s in seg: s['til']=round(s['til'],2); s.pop('k',None); s.pop('o',None)
json.dump(seg,open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'plan.json'),'w'),indent=1); print(len(seg),'segmenter')
