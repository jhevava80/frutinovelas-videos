# Voz grabada por parlantes (filtro de radio) para las líneas RADIO: filtra v/<id>.wav sin cambiar su duración.
import numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt
from story import RADIO
for id in RADIO:
    a,sr=sf.read(f'v/{id}.wav'); n=len(a)
    b=sosfilt(butter(3,[350,3200],'band',fs=sr,output='sos'),a)
    hiss=sosfilt(butter(2,[2000,7000],'band',fs=sr,output='sos'),np.random.default_rng(7).standard_normal(n))*.01
    y=np.tanh(b*2.2)+hiss
    y=y/np.sqrt(np.mean(y[np.abs(y)>.01]**2))*.13
    sf.write(f'v/{id}.wav',y,sr); print('radio',id)
