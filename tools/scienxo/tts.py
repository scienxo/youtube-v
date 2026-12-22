import sys, json, numpy as np, soundfile as sf
from kokoro_onnx import Kokoro
k = Kokoro("/home/claude/models/kokoro-v1.0.onnx", "/home/claude/models/voices-v1.0.bin")
script = json.load(open(sys.argv[1])); out = sys.argv[2]; voice = sys.argv[3] if len(sys.argv)>3 else "af_heart"
sr=24000; parts=[]; t=0.6; timeline=[]
parts.append(np.zeros(int(sr*0.6),dtype=np.float32))
for c in script:
    a, sr = k.create(c["text"], voice=voice, speed=c.get("speed",1.0), lang="en-us")
    # trim silence
    idx=np.where(np.abs(a)>0.01)[0]; a=a[max(0,idx[0]-240):idx[-1]+480]
    timeline.append(dict(scene=c.get("scene",""), v=c.get("v"), extra={k:c[k] for k in c if k not in ("text","cap","v","scene","pause","speed")}, text=c.get("cap",c["text"]), start=round(t,3), end=round(t+len(a)/sr,3)))
    parts.append(a.astype(np.float32)); t+=len(a)/sr
    g=c.get("pause",0.28); parts.append(np.zeros(int(sr*g),dtype=np.float32)); t+=g
parts.append(np.zeros(int(sr*1.2),dtype=np.float32)); t+=1.2
sf.write(out+".wav", np.concatenate(parts), sr)
json.dump(dict(duration=round(t,3), lines=timeline), open(out+".json","w"), indent=1)
print("duration", t)
