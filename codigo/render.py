# Render de un capítulo: PYTHONPATH=codigo:codigo/capNN python3 codigo/render.py 0 99999 salida.mp4
#                      o: ... render.py sheet hoja.png t1 t2 t3 ...
import sys,json,subprocess,re,numpy as np,soundfile as sf
from scenes import *
import story
from voces import COL
T=json.load(open('T.json')); FPS=30; TOT=T[-1]['end']; N=int(TOT*FPS)
AMP={}
for x in T:
    a,sr=sf.read(f"v/{x['id']}.wav"); h=sr//FPS
    e=np.array([np.sqrt(np.mean(a[i:i+h]**2)) for i in range(0,len(a),h)]); e=np.convolve(e,[.25,.5,.25],'same'); AMP[x['id']]=np.clip(e/.2,0,1)
G_=[]
for x in T:
    if G_ and G_[-1]['sc']==x['sc']: G_[-1]['e']=x['end']
    else: G_.append(dict(sc=x['sc'],s=x['t0'],e=x['end']))
STOP=('la','el','de','del','y','un','a','don','su','lo','con','mi','tu','por','más','que','ya','no','me','te','en','ese','esa','nos','al','los','las','una')
def bal(ws,n):
    from itertools import combinations
    best=None
    for cut in combinations(range(1,len(ws)),n-1):
        k=(0,)+cut+(len(ws),); g=[' '.join(ws[k[i]:k[i+1]]) for i in range(n)]
        sc=max(map(len,g))**2+sum(250 for x in g[:-1] if x.split()[-1].lower() in STOP)
        sc-=sum(25 for x in g[:-1] if x[-1] in ',:;.')
        if best is None or sc<best[0]: best=(sc,g)
    return best[1]
def chunks(tx):
    ph=[]
    for p in re.findall(r'.+?(?:\.\.\.|[.!?]+)(?:\s|$)|.+$',tx):
        p=p.strip()
        if ph and len(ph[-1])+len(p)<26: ph[-1]+=' '+p
        else: ph.append(p)
    out=[]
    for p in ph: out+= [p] if len(p)<=46 else bal(p.split(),-(-len(p)//42))
    return out
def wrap(s,f,mw):
    if f.measureText(s)<=mw: return [s]
    return bal(s.split(),2)
def subs(c,t,x):
    if x['sc'] in('title','end') or not(x['t0']<=t<x['t1']+.25): return
    ch=chunks(x['tx']); n=sum(map(len,ch)); u=(t-x['t0'])/(x['t1']-x['t0']); acc=0
    for s in ch:
        acc+=len(s)/n
        if u<acc: break
    f=font('sub',56); L=wrap(s,f,900); y=1440
    tag=x['who']; tf=font('title',44); w=tf.measureText(tag)
    c.drawPath(skia.Path().addRoundRect(R(540-w/2-28,y-58,w+56,62),31,31),P(COL[tag])); text(c,tag,540,y-12,'title',44)
    for i,l in enumerate(L): text(c,l,540,y+64+i*70,'sub',56,'#FFFFFF','#12040C',16,maxw=1000)
def frame(i,c):
    t=i/FPS; x=[a for a in T if a['t0']<=t][-1]; g=[a for a in G_ if a['s']<=t][-1]
    k=int((t-x['t0'])*FPS); am=AMP[x['id']]
    m=lambda w:(float(am[k]) if w==x['who'] and k<len(am) else 0)
    c.save(); c.clear(0xFF000000); S[g['sc']](c,t-g['s'],g['e']-g['s'],t,m,x); c.restore()
    if g['sc'] not in story.NOLABEL:
        text(c,f'{story.SERIE} • CAP. {story.CAP}',540,150,'title',40,C('#FFFFFF',215),C('#12040C',170),8)
    subs(c,t,x)
if __name__=='__main__':
    sfc=skia.Surface(W,H); c=sfc.getCanvas()
    if sys.argv[1]=='sheet':
        ts=[float(a) for a in sys.argv[3:]]; n=len(ts); co=min(6,n); sh=skia.Surface(co*360,((n-1)//co+1)*640); k=sh.getCanvas()
        for j,t in enumerate(ts): frame(int(t*FPS),c); k.drawImageRect(sfc.makeImageSnapshot(),R(j%co*360,j//co*640,360,640),skia.SamplingOptions(skia.FilterMode.kLinear,skia.MipmapMode.kLinear))
        sh.makeImageSnapshot().save(sys.argv[2],skia.kPNG)
    else:
        a,b=int(sys.argv[1]),min(N,int(sys.argv[2])); p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgba','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','medium','-crf','18','-pix_fmt','yuv420p',sys.argv[3]],stdin=subprocess.PIPE)
        for i in range(a,b): frame(i,c); p.stdin.write(sfc.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType).tobytes())
        p.stdin.close(); p.wait()
