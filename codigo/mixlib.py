# Música dramática sintetizada y efectos (sin música de terceros). Usado por capNN/mix.py
import numpy as np,json,soundfile as sf
from scipy.signal import butter,sosfilt
sr=44100;T=json.load(open('T.json'));TOT=T[-1]['end'];N=int(TOT*sr)+sr;X={x['id']:x for x in T}
rng=np.random.default_rng(1);mus=np.zeros(N);fx=np.zeros(N);vo=np.zeros(N)
def add(b,s,t,g=1):
    i=int(t*sr)
    if i<0: s=s[-i:];i=0
    s=s[:max(0,N-i)]; b[i:i+len(s)]+=s*g
tt=lambda d:np.arange(int(d*sr))/sr
hz=lambda m:440*2**((m-69)/12)
def filt(x,f,k='low',o=2): return sosfilt(butter(o,f,k,fs=sr,output='sos'),x)
def strg(m,d,a=.25,r=.4,br=1800):
    t=tt(d+r);v=.004*np.sin(2*np.pi*5.2*t)*np.minimum(1,t/.5);y=0
    for de in(-.06,0,.07):
        ph=2*np.pi*np.cumsum(hz(m+de)*(1+v))/sr; y=y+sum(np.sin(k*ph+k*de*9)/k for k in range(1,9))
    e=np.minimum(1,t/a)*np.minimum(1,np.maximum(0,(d+r-t)/r)); return filt(y*e,br)/6
def piano(m,d=1.6):
    t=tt(d);f=hz(m);return sum(np.sin(2*np.pi*f*k*t*(1+.0004*k*k))*np.exp(-t*(2+k*1.1))/k**1.3 for k in range(1,7))*np.minimum(1,t/.004)
def noise(d):return rng.standard_normal(int(d*sr))
def hit(deep=1):
    t=tt(1.8); return (np.sin(2*np.pi*(42+50*np.exp(-t*18))*t)*np.exp(-t*3)*1.2+filt(noise(1.8),300)*np.exp(-t*7)*1.5)*deep
def sting(t0,notes=(50,57,62,65,68),d=1.1,g=.5):
    add(fx,hit(),t0,.5)
    for n in notes: add(fx,strg(n,d,.015,.7,3200),t0,g*.38)
def dun(t0):
    for i,(dt,ns,d) in enumerate(((0,(45,57,60),.16),(.24,(44,56,59),.16),(.48,(41,53,57,62),1.0))):
        for n in ns: add(fx,strg(n,d,.01,.35,3000),t0+dt,.24)
        add(fx,hit(),t0+dt,.28+.14*(i==2))
def whoosh(t0,d=.45):
    t=tt(d); add(fx,filt(noise(d),[500,3500],'band')*np.sin(np.pi*t/d)**2,t0-d*.6,.35)
def thunder(t0,g=.6):
    t=tt(3); add(fx,filt(noise(3),220)*(np.exp(-t*1.6)+.6*np.exp(-((t-.6)/.3)**2))*3,t0,g*.5); add(fx,filt(noise(.25),2500)*np.exp(-tt(.25)*22),t0,g*.4)
def gasp(t0,g=.3):
    t=tt(.55)
    for f in(700,1100,1650): add(fx,filt(noise(.55),[f*.85,f*1.2],'band')*np.sin(np.pi*np.minimum(1,t/.5))**1.5,t0+rng.random()*.06,g)
def bell(t0,m,g=.1): t=tt(1.5); add(fx,sum(np.sin(2*np.pi*hz(m)*k*t)*np.exp(-t*(3+k)) for k in(1,2.76,5.4)),t0,g)
def steps(t0,n,dt=.32,g=.35):
    for i in range(n): add(fx,filt(noise(.09),[150,900],'band')*np.exp(-tt(.09)*45),t0+i*dt,g)
def slam(t0,g=.9):
    t=tt(1.2); add(fx,(np.sin(2*np.pi*(55+30*np.exp(-t*25))*t)*np.exp(-t*5)*1.4+filt(noise(1.2),600)*np.exp(-t*9)*1.6),t0,g)
    for k in range(3): add(fx,filt(noise(.06),[1500,5000],'band')*np.exp(-tt(.06)*60),t0+.35+k*.09,.25*g)
def creak(t0,d=1.2,g=.25):
    t=tt(d); f=180+60*np.sin(t*7)+40*t; ph=2*np.pi*np.cumsum(f)/sr; add(fx,filt(np.sign(np.sin(ph))*(.6+.4*np.sin(t*31)),[200,2200],'band')*np.sin(np.pi*t/d),t0,g)
def amb(a,b,g,lo=700,hi=6500):
    d=b-a;t=tt(d);x=filt(filt(noise(d),lo,'high'),hi); add(fx,x*np.minimum(1,np.minimum(t/.5,(d-t)/.5)),a,g)
def seawash(a,b,g=.12):
    d=b-a;t=tt(d);x=filt(noise(d),[120,1400],'band')*(.55+.45*np.sin(2*np.pi*t/3.2)**2); add(fx,x*np.minimum(1,np.minimum(t/.6,(d-t)/.6)),a,g)
Am=(45,57,60,64);Dm=(50,57,62,65);F=(41,57,60,65);E=(40,56,59,64);C_=(48,55,60,64);G=(43,55,59,62);Bb=(46,58,62,65)
def sec(a,b,ch,beat,arp=1,g=1,pad=1,trem=0,oct=12):
    t=a;i=0
    while t<b-.05:
        c=ch[i%len(ch)];d=min(beat*4,b-t)
        for n in c[1:]: add(mus,strg(n,d),t,.10*pad*g)
        add(mus,strg(c[0],d,.1,.4,700),t,.22*g)
        if trem:
            for k in range(int(d/.125)): add(mus,strg(c[1]-12,.06,.01,.05,1400),t+k*.125,.13*g*(1.3 if k%4==0 else .8))
        if arp:
            pt=[c[1],c[2],c[3],c[2],c[1]+12,c[3],c[2],c[3]]
            for k in range(8):
                if k*beat/2<d-.02: add(mus,piano(pt[k]+oct),t+k*beat/2,.13*g)
        t+=beat*4;i+=1
s=lambda k:X[k]['t0']; e=lambda k:X[k]['end']
def finish(echo=()):
    for x in T:
        a,_=sf.read(f"v/{x['id']}.wav")
        if x['id'] in echo:
            b=a.copy()
            for d_,gg in((.09,.3),(.19,.2),(.31,.12)): k=int(d_*sr); b[k:]+=a[:-k]*gg
            a=b
        add(vo,a,x['t0'])
    env=np.convolve(np.abs(vo),np.ones(sr//8)/(sr//8),'same');env=np.convolve(env/(env.max()*.35),np.ones(sr//10)/(sr//10),'same');duck=1-.58*np.clip(env,0,1)
    m=mus/np.abs(mus).max(); k=int(.03*sr); L=m.copy();Rr=np.roll(m,k//3)*.8+m*.2
    end=np.ones(N);z=int(TOT*sr);end[z-int(.7*sr):z]=np.linspace(1,0,int(.7*sr));end[z:]=0
    fade=np.minimum(1,np.arange(N)/(.01*sr))
    out=np.stack([vo*1.35+(mm*.42+fx*.5)*duck for mm in(L,Rr)],1)*(end*fade)[:,None]
    out=np.tanh(out*1.1)[:z]; sf.write('mix.wav',out,sr)
    print('rms voz',np.sqrt(np.mean(vo[vo!=0]**2)),'pico',abs(out).max())
