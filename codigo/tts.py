# Genera las voces (Kokoro TTS offline) de story.py del capítulo -> v/*.wav y T.json
# Uso (desde la carpeta de trabajo con kokoro-v1.0.onnx y voices-v1.0.bin):
#   PYTHONPATH=codigo:codigo/capNN python3 codigo/tts.py
from kokoro_onnx import Kokoro
import numpy as np, soundfile as sf, subprocess, os, json
from story import L
from voces import V
k=Kokoro("kokoro-v1.0.onnx","voices-v1.0.bin"); os.makedirs("v",exist_ok=True)
t=0;T=[]
for id,sc,who,tx,p in L:
    v,sp,st=V[who]
    a,sr=k.create(tx,voice=v,speed=sp,lang="es")
    sf.write("v/raw.wav",a,sr)
    r=2**(st/12)
    subprocess.run(["ffmpeg","-y","-loglevel","error","-i","v/raw.wav","-af",f"asetrate={int(sr*r)},aresample=44100,atempo={1/r}","v/"+id+".wav"],check=True)
    a,sr=sf.read(f"v/{id}.wav")
    i=np.where(abs(a)>.01)[0]; a=a[max(0,i[0]-900):i[-1]+2500]; a=a/np.sqrt(np.mean(a[abs(a)>.02]**2))*.15
    a=np.tanh(a*1.1); sf.write(f"v/{id}.wav",a,sr)
    T.append(dict(id=id,sc=sc,who=who,tx=tx,t0=t,t1=t+len(a)/sr,end=t+len(a)/sr+p)); t=T[-1]["end"]
    print(id,who,round(T[-1]["t0"],2),round(T[-1]["t1"],2))
print("TOTAL",t); json.dump(T,open("T.json","w"))
