import json, sys, subprocess, numpy as np, sherpa_onnx as so
M='/home/claude/tt/sherpa-onnx-whisper-turbo/turbo-'
rec=so.OfflineRecognizer.from_whisper(encoder=M+'encoder.int8.onnx',decoder=M+'decoder.int8.onnx',tokens=M+'tokens.txt',language='no',task='transcribe',num_threads=2)
def lyd(src,a,b):
    a=max(a,0); r=subprocess.run(['ffmpeg','-v','error','-ss',str(a),'-t',str(b-a),'-i',src,'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True)
    return np.frombuffer(r.stdout,dtype=np.float32)
def tr(x):
    if len(x)<1600: return ''
    st=rec.create_stream(); st.accept_waveform(16000,x); rec.decode_stream(st); return st.result.text.strip()
for d in sys.argv[1:]:
    c=json.load(open(f'/home/claude/videoer/korte/{d}/klipp.json')); print('#####',d,flush=True)
    for i,b in enumerate(c['biter']):
        if not b.get('lyd',True) or b.get('vo'): continue
        src=c['kilder'][b['k']]; a,t=b['fra'],b['til']
        print(f"[{i}] {a}-{t}  FØR: {tr(lyd(src,a-1.5,a))} | BIT: {tr(lyd(src,a,t))} | ETTER: {tr(lyd(src,t,t+1.5))}",flush=True)
