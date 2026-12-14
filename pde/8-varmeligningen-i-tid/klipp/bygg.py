# Bygger anim.html fra anim.mal.html med klippekartet. Kjør fra videomappa: python3 klipp/bygg.py <kart.json> <lengde> [filer.json]
import sys, json, os
k=json.load(open(sys.argv[1])); L=float(sys.argv[2])
F=json.load(open(sys.argv[3])) if len(sys.argv)>3 else json.load(open(os.path.join(os.path.dirname(sys.argv[1]),'filer.json')))
P=[[q[2],round(q[2]+1.0,2)] for q,f in zip(k,F) if os.path.basename(f).startswith('p_')]
s=open('anim.mal.html').read()
s=s.replace('/*KART*/[]',json.dumps([q[:5] for q in k])).replace('/*TEMPO*/1','1').replace('/*LENGDE*/300',str(L)).replace('/*PAUSER*/[]',json.dumps(P))
open('anim.html','w').write(s); print('PAUSER',P)
