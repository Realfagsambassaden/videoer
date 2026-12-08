import sys, subprocess, numpy as np, sherpa_onnx as so, json
M='/home/claude/tt/sherpa-onnx-whisper-turbo/turbo-'
rec=so.OfflineRecognizer.from_whisper(encoder=M+'encoder.int8.onnx',decoder=M+'decoder.int8.onnx',tokens=M+'tokens.txt',language='no',task='transcribe',num_threads=2)
for d in sys.argv[1:]:
    c=json.load(open(f'/home/claude/videoer/korte/{d}/klipp.json')); f=f'/home/claude/videoer/korte/{d}/tmp/{c["ut"]}'
    r=subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True); x=np.frombuffer(r.stdout,dtype=np.float32)
    # kuttene i ferdig tid
    t=0; k=[]
    for b in c['biter']: t+=(b['til']-b['fra'])/b.get('fart',1); k.append(round(t,2))
    print('#####',d,'kutt:',k,flush=True)
    a=0.0
    for e in k:
        if e-a>0.3:
            st=rec.create_stream(); st.accept_waveform(16000,x[int(a*16000):int(e*16000)]); rec.decode_stream(st); print(f'  {a:5.1f}-{e:5.1f}: {st.result.text.strip()}',flush=True)
        a=e
