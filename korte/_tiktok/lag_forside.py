#!/usr/bin/env python3
"""TikTok-forsidebilde fra mal (_tiktok/forside.html).
Bruk: python3 korte/_tiktok/lag_forside.py korte/<slug>     (leser <slug>/forside.json)
forside.json: {"kilde": sti til video, "t": sekund for bildet, "nr": 2, "hoved": "BEVEG DEG", "mellom": "", "under": "", "stryk": false,
               "serie": "EKSAMENSTIPS", "hoved_px": 150, "ut": "eksamenstips02_forside.jpg"}
Bildet blir 1080×1920 JPG i <slug>/tmp/. All tekst holdes innenfor 3:4-utsnittet som TikTok-profilen viser."""
import json, os, subprocess, sys
HER = os.path.dirname(os.path.abspath(__file__)); M = os.path.abspath(sys.argv[1]); F = json.load(open(os.path.join(M, 'forside.json')))
os.makedirs(os.path.join(M, 'tmp'), exist_ok=True); bg = os.path.join(M, 'tmp', 'forside_bg.png')
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(F['t']), '-i', F['kilde'], '-frames:v', '1', '-vf', 'scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920:(iw-1080)*%s:(ih-1920)/2' % F.get('x', 0.5), bg], check=True)
F['bilde'] = 'file://' + bg; ut = os.path.join(M, 'tmp', F.get('ut', 'forside.jpg'))
js = f"""const {{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch({{executablePath:process.env.CHROME||'/usr/bin/google-chrome'}});
const p=await b.newPage({{viewport:{{width:1080,height:1920}}}});await p.goto('file://{HER}/forside.html');await p.evaluate(f=>window.sett(f),{json.dumps(F)});
await p.waitForTimeout(700);await p.screenshot({{path:'{ut}',type:'jpeg',quality:92}});await b.close();}})();"""
subprocess.run(['node', '-e', js], check=True, env={**os.environ, 'NODE_PATH': os.path.join(HER, '..', '..', 'node_modules')})
print(ut)
