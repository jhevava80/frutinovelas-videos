# Voz ronca (garganta quemada por el ají) para las líneas RASP: filtra v/<id>.wav sin cambiar su duración.
import numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt
from story import RASP
for id in RASP:
    a,sr=sf.read(f'v/{id}.wav'); n=len(a); t=np.arange(n)/sr
    b=sosfilt(butter(2,[500,2600],'band',fs=sr,output='sos'),a)
    br=sosfilt(butter(2,[1500,5000],'band',fs=sr,output='sos'),np.random.default_rng(4).standard_normal(n))
    env=np.convolve(np.abs(a),np.ones(400)/400,'same')
    trem=.55+.45*np.abs(np.sin(2*np.pi*7.5*t+np.sin(2*np.pi*1.3*t)*2))
    y=(b*.75+br*env*1.6)*trem
    y=y/np.sqrt(np.mean(y[np.abs(y)>.01]**2))*.11
    sf.write(f'v/{id}.wav',np.tanh(y),sr)
    print('ronca',id)
