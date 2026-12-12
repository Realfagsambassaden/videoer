import json, subprocess, random, opentimelineio as otio
from urllib.parse import quote
exec(open('komp.py').read().split('# --- tekst')[0].replace("import json, subprocess, numpy as np, cv2, random","import random"))
inp=[];segs=[]
for i,(a,b,f,off) in enumerate(BG):
    inp+=['-i',f]; segs.append(f"[{i}:v]trim=start={off}:duration={b-a},setpts=PTS-STARTPTS,fps=25,format=yuv420p[v{i}]")
fc=';'.join(segs)+';'+''.join(f'[v{i}]' for i in range(len(BG)))+f'concat=n={len(BG)}:v=1:a=0[v]'
subprocess.run(['ffmpeg','-v','error','-y',*inp,'-filter_complex',fc,'-map','[v]','-c:v','libx264','-crf','18','-preset','medium','-pix_fmt','yuv420p','prem/bakgrunn.mp4'],check=True)
m=[]
for a,b in sorted(gronn):
    b=min(b,L)
    if m and a<=m[-1][1]: m[-1][1]=max(m[-1][1],b)
    else: m.append([a,b])
FPS=25; N=int(round(L*FPS)); OFF=4
MAC='/Users/bendavid/Library/Mobile Documents/com~apple~CloudDocs/Filmprosjekt/kosmoben/Kosmologi med Ben/'
PD=MAC+'Premiere_BenBlirInfluenser/'
RT=lambda f: otio.opentime.RationalTime(f,FPS); TR=lambda s,d: otio.opentime.TimeRange(RT(s),RT(d))
def clip(name,path,dur,inn,length): return otio.schema.Clip(name=name,media_reference=otio.schema.ExternalReference(target_url='file://'+quote(path),available_range=TR(0,dur)),source_range=TR(inn,length))
def vtrack(name,items,kind=otio.schema.TrackKind.Video):
    t=otio.schema.Track(name=name,kind=kind); pos=0
    for s,e,c in items:
        if s>pos: t.append(otio.schema.Gap(source_range=TR(0,s-pos)))
        t.append(c); pos=e
    return t
tl=otio.schema.Timeline(name='Ben blir influenser',global_start_time=RT(0))
SRC=MAC+'FaceBookIntro_v1.mp4'; SD=3345
tl.tracks.append(vtrack('V1',[(0,N,clip('bakgrunn',PD+'bakgrunn.mp4',N,0,N))]))
tl.tracks.append(vtrack('V2',[(0,N,clip('Ben (legg på Ultra Key)',SRC,SD,OFF,N))]))
items=[]
for a,b in m:
    s=int(round(a*FPS)); e=min(N,int(round(b*FPS)))
    if items and s<items[-1][1]: s=items[-1][1]
    if e>s: items.append((s,e,clip('gronnskjerm-flimmer',SRC,SD,s+OFF,e-s)))
tl.tracks.append(vtrack('V3',items))
tl.tracks.append(vtrack('V4',[(80,322,clip('tittel',PD+'tittel.png',N,0,242))]))
tl.tracks.append(vtrack('V5',[(0,N,clip('Ben-logo',PD+'logo.png',N,0,N))]))
tl.tracks.append(vtrack('A1',[(0,N,clip('lyd',SRC,SD,0,N))],otio.schema.TrackKind.Audio))
otio.adapters.write_to_file(tl,'prem/Ben_blir_influenser.xml',adapter_name='fcp_xml')
p='prem/Ben_blir_influenser.xml'; s=open(p).read()
fmt="<format><samplecharacteristics><rate><timebase>25</timebase><ntsc>FALSE</ntsc></rate><width>1080</width><height>1080</height><anamorphic>FALSE</anamorphic><pixelaspectratio>square</pixelaspectratio><fielddominance>none</fielddominance></samplecharacteristics></format>"
open(p,'w').write(s.replace("<format/>",fmt,1)); print('xml ok')
