import sys, math, re, concurrent.futures as cf, subprocess, io
from PIL import Image
Image.MAX_IMAGE_PIXELS=None
import urllib.request
def get(u):
    for _ in range(3):
        try: return subprocess.run(['curl','-sS','-m','60',u],capture_output=True,check=True).stdout
        except Exception: pass
    return None
def hent(id, navn, maks=4096):
    base=f'https://stsci-opo.org/{id}/'
    m=get(base+'manifest.dzi').decode(); fmt=re.search(r'Format="(\w+)"',m).group(1)
    W=int(re.search(r'Width="(\d+)"',m).group(1)); H=int(re.search(r'Height="(\d+)"',m).group(1))
    top=math.ceil(math.log2(max(W,H)))
    L=top
    while max(W,H)/2**(top-L)>maks: L-=1
    w=math.ceil(W/2**(top-L)); h=math.ceil(H/2**(top-L))
    nx,ny=math.ceil(w/256),math.ceil(h/256)
    im=Image.new('RGB',(w,h))
    def t(c,r):
        b=get(f'{base}manifest_files/{L}/{c}_{r}.{fmt}'); return c,r,b
    with cf.ThreadPoolExecutor(16) as ex:
        for c,r,b in ex.map(lambda a:t(*a),[(c,r) for c in range(nx) for r in range(ny)]):
            if b:
                try: ti=Image.open(io.BytesIO(b)); ti.load()
                except Exception: continue
                im.paste(ti,(c*256-(1 if c else 0),r*256-(1 if r else 0)))
    im.save(navn+'.jpg',quality=93); print(navn,W,H,'->',w,h)
for id,n in [('STScI-01M89HW1PJ88FH3T7X9EATNR95','fornax')]:
    hent(id,n)
