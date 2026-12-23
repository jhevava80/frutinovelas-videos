# Escenas del Capítulo 6: El regreso. Cada escena: f(c, u=tiempo en escena, d=duración, t=tiempo global, m=boca(personaje), L=línea)
# Reutiliza fondos y escenas del Cap. 2 (bote), Cap. 3 (casita de noche), Cap. 4 (jardín, rosas, contrato) y Cap. 5 (amenaza, grito).
from base import *
import importlib.util, os
_d=os.path.dirname(os.path.abspath(__file__))
def _load(n,p):
    sp=importlib.util.spec_from_file_location(n,os.path.join(_d,'..',p,'scenes.py')); m=importlib.util.module_from_spec(sp); sp.loader.exec_module(m); return m
c2=_load('cap02_scenes','cap02'); c3=_load('cap03_scenes','cap03'); c4=_load('cap04_scenes','cap04'); c5=_load('cap05_scenes','cap05')
house_bg=c3.house_bg; scroll,rose=c4.scroll,c4.rose; torch=c5.torch; boatd=c2.boatd
GALA='gala perlas'     # Perla sigue con el vestido morado del Cap. 5 (sin sombrero)
def lt(t,L): return t-L['t0']
SCR=lambda r=-25:(lambda c,hl,hr:scroll(c,hr[0],hr[1]-20,.8,r))

def sepia(c,a=.8):
    c.drawRect(R(0,0,W,H),P(C('#7A4A1A',int(120*a)))); c.drawRect(R(0,0,W,H),P(C('#F2E0B8',60)))

@cached
def garden_bg(c,_=0):
    # jardín de la hacienda de noche, con rosales
    hac_bg.__wrapped__(c,1)
    for x in(120,360,720,970): bush(c,x,1340,.6)
    for x in(120,360,720,970): rose(c,x,1290,1)
    c.drawRect(R(-100,-100,W+200,H+200),P(C('#05082A',60)))

def post(c,x,y):
    # poste del jardín donde amarran a Kike
    fo(c,skia.Path().addRect(R(x-30,y-640,60,650)),P(None,sh=lin(x-30,0,x+30,0,['#8A5A32','#4A2A14'])),7)
def ropes(c,x,y,s):
    for dy in(-180,-260):
        c.drawOval(skia.Rect(x-150*s,y+dy*s-16*s,x+150*s,y+dy*s+16*s),P('#C9A86A',sw=10*s)); c.drawOval(skia.Rect(x-150*s,y+dy*s-16*s,x+150*s,y+dy*s+16*s),P(OUT,sw=3*s))

def tease(c,u,d,t,m,L):
    k=lt(t,L); c.save(); cam(c,540,1100,1.15+.06*k); garden_bg(c,0)
    a=ease((k-.3)/1.2)
    sil(c,560,1560,1.0,t,eyes=a>.5,hat=1,col='#0A1410')
    bush(c,380,1480,1.1); bush(c,760,1500,1.0)
    for x,y in((330,1440),(450,1400),(700,1450),(820,1420)): rose(c,x,y,1.1)
    c.restore(); petals(c,t,10,'#FF5C8A'); vig(c,220,'#02030F')

def title(c,u,d,t,m,L):
    c.save(); cam(c,540,820,1.1); hac_bg(c,1); c.restore(); c.drawRect(R(0,0,W,H),P(C('#0B0620',150)))
    a=back(u/.45); b=back((u-.15)/.45)
    char(c,'limon',860+500*(1-a),1390,1.08,'evil',0,t,(-.7,0),front=SCR(20))
    sil(c,225-500*(1-a),1400,1.0,t,eyes=1,hat=1,col='#0A1410')
    char(c,'perla',545,1440,1.2,'worried',0,t,(0,.2),variant=GALA,hands=((-90,-130),(90,-130)))
    bigtitle(c,400,k=max(.01,b))
    k=ease((u-.9)/.3)
    if k>0:
        c.save(); c.translate(540,680); c.scale(k,k); fo(c,skia.Path().addRoundRect(R(-420,-52,840,104),52,52),'#D3122E',8,C('#FFE9A8')); text(c,'CAP. 6: EL REGRESO',0,24,'title',68,maxw=770); c.restore()

def alone(c,u,d,t,m,L):
    j=L['id']; k=lt(t,L)
    if j=='a1':
        c.save(); cam(c,420,1000,1.0+.03*u); house_bg(c,0)
        char(c,'perla',420,1560,.95,'sad',0,t,(0,-.2),variant=GALA,hands=((-90,-200),(90,-200)),front=lambda c,hl,hr:scroll(c,0,hl[1]-20,.95,-5))
        c.restore(); c.drawRect(R(0,0,W,H),P(C('#05082A',60))); vig(c,200,'#02030F'); return
    close_bg(c,t,'#3A4A8A','#070B24')
    c.save(); cam(c,540,720,1.0+.05*k)
    char(c,'perla',540,1560,1.9,'cry',m('PERLA'),t,(0,.3) if k<1.8 else (.4,0),variant=GALA,hands=((-110,-200),(110,-200)),front=lambda c,hl,hr:scroll(c,0,hl[1]-20,.95,-5))
    c.restore(); vig(c,190,'#02030F')

def talk(c,u,d,t,m,L):
    j=L['id']; k=lt(t,L)
    if j=='s1': a=ease(k/1.2); foc=(560,960); z=1.15
    else: a=1; foc=(380,960); z=1.35+.03*k
    c.save(); cam(c,*foc,z); house_bg(c,0)
    char(c,'perla',380,1560,.95,'shock' if j=='s1' and k<.8 else ('worried' if j=='s2' else 'sad'),m('PERLA'),t,(.8,0),variant=GALA,
         hands=((-200,-150),(230,-400)) if j=='s2' else None,front=None if j=='s2' else SCR())
    char(c,'sandia',1000-300*a,1560,.95,'angry' if j=='s1' else 'worried',m('SANDRA'),t,(-.8,0),walk=1 if a<1 else 0,hands=((-230,-330),(180,-150)) if j=='s1' and a>=1 else None)
    c.restore()
    if j=='s2':
        petals(c,t,14,'#FF5C8A')
    vig(c,190,'#02030F')

def mem(c,u,d,t,m,L):
    # recuerdo del Cap. 4: el jardinero callado que la miraba desde el rosal
    j=L['id']; k=lt(t,L)
    c.save(); cam(c,640,1000,1.15+.03*u); hac_bg(c,0)
    for x in(140,380,700,960): bush(c,x,1350,.55)
    for x in(140,380,700,960): rose(c,x,1300,1)
    char(c,'perla',420,1560,1.0,'sad',0,t,(.6,-.3),variant=GALA,front=c4.disguise())
    gx=900; sil(c,gx,1520,.85,t,eyes=1,hat=1,col='#13241A')
    limb(c,gx-90,1520-300*.85,gx-170,1520-330*.85+10*sin(t*4),'#13241A',w=24,bend=20,handcol='#13241A')
    c.drawLine(gx-170,1520-330*.85,gx-215,1520-380*.85,P('#8A8A9A',sw=8))
    c.restore(); sepia(c,.8)
    if j=='s4':
        z=1.15+.03*u; a=.5+.5*sin(t*5)
        c.drawCircle(540+(gx-640)*z,825+(1520-300*.85-1000)*z,190,P(C('#FFF2A0',int(220*a)),sw=10))
    vig(c,200,'#2A1406')
    text(c,'ESA TARDE',540,330,'title',64,'#FFE9A8','#2A1406',14)

def enter(c,u,d,t,m,L):
    k=lt(t,L); a=ease(k/3)
    c.save(); cam(c,540+40*k,1000,1.0); garden_bg(c,0)
    char(c,'coco',1060,1480,.6,'angry',0,t,(-.8,0)); torch(c,1120,1380,t,.85); torch(c,700,1380,t,.85)
    post(c,880,1560)
    char(c,'kike',880,1580,.8,'worried',0,t,(-.6,0),hands=((-160,-200),(160,-200))); ropes(c,880,1580,.8)
    char(c,'limon',540,1560,.95,'evil',0,t,(-.8,0))
    char(c,'perla',-60+300*a,1580,.9,'worried',0,t,(1,0),walk=1 if a<1 else 0,variant=GALA,front=SCR())
    c.restore(); vig(c,200,'#02030F')

def exch_scene(c,t,m,j,k,foc,z,snatch=0,sh=0):
    c.save(); cam(c,*foc,z,sh,0); garden_bg(c,0)
    char(c,'coco',1060,1480,.6,'angry',0,t,(-.8,0)); torch(c,1120,1380,t,.85); torch(c,700,1380,t,.85)
    post(c,880,1560)
    char(c,'kike',880,1580,.8,'angry' if j=='g2' else 'worried',m('KIKE'),t,(-.6,0),hands=((-160,-200),(160,-200))); ropes(c,880,1580,.8)
    pe={'g2':'worried','g3':'angry','g4':'angry','g5':'shock','g6':'shock','g7':'cry'}.get(j,'shock')
    le={'g2':'smug','g3':'evil','g4':'smug','g5':'evil','g6':'laugh','g7':'laugh'}.get(j,'evil')
    sx=240+300*snatch
    if snatch<1: perf=SCR()
    else: perf=None
    lh=((-230,-330+60*snatch),(150,-150)) if j in('g5','g6') else None
    char(c,'limon',540,1560,.95,le,m('LISANDRO'),t,(-.8,0),hands=lh,front=(lambda c,hl,hr:scroll(c,hl[0],hl[1]-20,.8,25)) if snatch>=1 else None)
    char(c,'perla',240,1580,.9,pe,m('PERLA'),t,(1,0),variant=GALA,hands=((-200,-150),(230,-330)) if j=='g4' else None,front=perf if snatch<=0 else None)
    if 0<snatch<1:
        scroll(c,sx,1580-260+80*sin(snatch*pi)*-1,.75,-25+50*snatch)
    c.restore(); vig(c,200,'#02030F')

def exch(c,u,d,t,m,L):
    j=L['id']; k=lt(t,L)
    foc={'KIKE':(760,1000),'LISANDRO':(520,1000),'PERLA':(320,1000)}[L['who']]
    exch_scene(c,t,m,j,k,foc,1.3+.03*k)

def snatch(c,u,d,t,m,L):
    k=lt(t,L); s=ease((k-.5)/.5)
    exch_scene(c,t,m,'g6',k,(420,1000),1.15+.03*k,snatch=s if s<1 else 1,sh=8*sin(k*60)*max(0,1-abs(k-.9)/.4))
    if .8<k<1.3: lines(c,t,'#FFFFFF',int(80*(1-(k-.8)/.5)))

def laugh(c,u,d,t,m,L):
    close_bg(c,t,'#C98A00','#2A1A00'); k=lt(t,L)
    c.save(); cam(c,540,720,1.0+.05*k)
    char(c,'limon',540,1540,1.95,'laugh' if k<1.2 else 'evil',m('LISANDRO'),t,(0,0),hands=((-230,-200),(260,-560)),front=lambda c,hl,hr:scroll(c,hr[0],hr[1]-30,1.6,15))
    c.restore(); vig(c,200,'#05000A')

def voice(c,u,d,t,m,L):
    k=lt(t,L); sh=8*max(0,1-k/.4)
    c.save(); cam(c,540,1150,1.35+.05*k,sh*sin(k*70),0); garden_bg(c,0)
    sil(c,560,1620,1.0,t,eyes=1,hat=1,col='#0A1410')
    bush(c,380,1560,1.2); bush(c,760,1580,1.1)
    for x,y in((320,1520),(450,1480),(700,1530),(830,1500)): rose(c,x,y,1.1)
    c.restore(); vig(c,230,'#02030F')
    if k<.5: lines(c,t,'#FFFFFF',int(90*(1-k/.5)))

def reveal(c,u,d,t,m,L):
    # el jardinero sale de entre los rosales y la luna le ilumina la cara
    k=lt(t,L); a=ease((k-.3)/1.5); b=ease((k-2.0)/1.0)
    c.save(); cam(c,560,1050,1.2+.04*k); garden_bg(c,0)
    x=560; y=1560+60*(1-a)
    char(c,'peral',x,y,1.0,'sad',0,t,(0,.1))
    if b<1:
        c.saveLayerAlpha(None,int(255*(1-b))); sil(c,x,y,1.0,t,eyes=0,hat=1,col='#0A1410'); c.restore()
    for xx,yy in((300,1640),(820,1650)): bush(c,xx,yy,1.0)
    for xx,yy in((250,1590),(380,1560),(760,1600),(880,1580)): rose(c,xx,yy,1.0)
    c.restore()
    c.drawPath(poly([(200,0),(620,0),(900,1900),(220,1900)]),P(C('#DDE6FF',int(40*b))))
    vig(c,210,'#02030F')

def closeP(c,u,d,t,m,L):
    close_bg(c,t,'#FF86AE','#5A0A2A'); k=lt(t,L)
    c.save(); cam(c,540,720,1.0+.06*k)
    char(c,'perla',540,1560,1.95,'shock',m('PERLA'),t,(0,-.2),variant=GALA,hands=((-200,-560),(200,-560)))
    c.restore()
    if k<.4: lines(c,t,'#FFFFFF',int(90*(1-k/.4)))
    vig(c,180,'#1A0010')

def closeD(c,u,d,t,m,L):
    close_bg(c,t,'#E8B46A','#3A2010'); k=lt(t,L)
    c.save(); cam(c,540,720,1.0+.05*k)
    char(c,'peral',540,1560,1.9,'cry',m('DON PERAL'),t,(0,0),hands=((-200,-150),(250,-420)))
    c.restore(); petals(c,t,8,'#FF86AE'); vig(c,180,'#1A0A04')

def closeL(c,u,d,t,m,L):
    close_bg(c,t,'#7A1A28','#120206'); k=lt(t,L); sh=10*max(0,1-k/.5)
    c.save(); cam(c,540,720,1.0+.05*k,sh*sin(k*70),0)
    char(c,'limon',540,1540,1.95,'shock',m('LISANDRO'),t,(0,-.3),hands=((-260,-420),(260,-420)),front=lambda c,hl,hr:scroll(c,hr[0],hr[1]-30,1.4,15))
    c.restore(); vig(c,200,'#05000A')

def fishboat(c,x,y):
    # barca del pescador que lo rescató
    c.drawLine(x,y-60,x,y-330,P('#5A3A1C',sw=12)); fo(c,poly([(x+6,y-320),(x+150,y-90),(x+6,y-90)]),'#F2E8D0',6)
    q=skia.Path(); q.moveTo(x-200,y-60); q.lineTo(x+220,y-60); q.cubicTo(x+190,y+10,x+150,y+40,x+110,y+40); q.lineTo(x-140,y+40); q.cubicTo(x-170,y+30,x-190,y-10,x-200,y-60); q.close()
    fo(c,q,P(None,sh=lin(0,y-60,0,y+40,['#B07A4A','#6A4020'])),7); c.drawLine(x-190,y-35,x+205,y-35,P('#2F66A3',sw=10))
def sea(c,u,d,t,m,L):
    # recuerdo: hace cinco años, un pescador lo saca del mar
    k=lt(t,L)
    c.drawRect(R(0,0,W,H),P(None,sh=lin(0,0,0,1100,['#4A6A9A','#9AB8D8'])))
    ell(c,820,400,110,110,P('#FFF6CF'))
    c.save(); cam(c,540,1100,1.0+.04*k)
    fishboat(c,800,1320)
    char(c,'peral',420,1500-30*sin(t*2),.85,'shock',m('DON PERAL'),t,(1,-.3),hands=((-200,-560),(230,-480+40*ease(k/1.5))))
    wave(c,1330,30,0,'#2F5A8A',t); wave(c,1440,36,2,'#1E4470',t)
    c.restore()
    sepia(c,.9); vig(c,200,'#2A1406')
    text(c,'HACE CINCO AÑOS',540,330,'title',64,'#FFE9A8','#2A1406',14)

def mem2(c,u,d,t,m,L):
    k=lt(t,L)
    c.save(); cam(c,600,1000,1.1+.03*k); hac_bg(c,0)
    for x in(140,380,700,960): bush(c,x,1350,.55)
    for x in(140,380,700,960): rose(c,x,1300,1)
    char(c,'perla',300,1560,.9,'sad',0,t,(.4,-.3),variant='')
    char(c,'peral',820,1540,.85,'sad',m('DON PERAL'),t,(-.8,0),hands=((-200,-330+10*sin(t*4)),(150,-150)))
    c.drawLine(820-170*.85,1540-330*.85,820-215*.85,1540-380*.85,P('#8A8A9A',sw=8))
    c.restore(); sepia(c,.7); vig(c,200,'#2A1406')

def hug(c,u,d,t,m,L):
    j=L['id']; k=lt(t,L)
    c.save(); cam(c,540,980,1.35+.03*u); garden_bg(c,0)
    char(c,'peral',640,1560,.95,'cry' if j=='u1' else 'happy',m('DON PERAL'),t,(-.8,0),hands=((-230,-260),(160,-200)))
    char(c,'perla',440,1570,.92,'cry',m('PERLA'),t,(.8,0),variant=GALA,hands=((-160,-200),(260,-260)))
    c.restore(); petals(c,t,18,'#FF86AE')
    for i in range(3):
        y=(t*60+i*300)%900; ell(c,540+60*sin(t*2+i),1100-y,22,20,P(C('#FF5C8A',int(200*(1-y/900)))))
    vig(c,190,'#02030F')

def free(c,u,d,t,m,L):
    k=lt(t,L)
    c.save(); cam(c,700,1000,1.25+.03*k); garden_bg(c,0)
    post(c,880,1560)
    char(c,'sandia',1020,1560,.85,'happy',0,t,(-.8,0))
    char(c,'kike',800,1580,.8,'happy',m('KIKE'),t,(-.6,0),walk=1,hands=((-200,-420+20*sin(t*10)),(200,-420)))
    c.drawPath(path2([(860,1400),(900,1470),(950,1500)]),P('#C9A86A',sw=9))
    char(c,'peral',420,1560,.9,'happy',0,t,(.8,0))
    char(c,'perla',260,1570,.85,'happy',0,t,(.8,0),variant=GALA)
    c.restore(); vig(c,190,'#02030F')

def stand(c,u,d,t,m,L):
    k=lt(t,L)
    c.save(); cam(c,560,980,1.25+.03*k); garden_bg(c,0)
    char(c,'perla',260,1580,.85,'angry',0,t,(.8,0),variant=GALA)
    char(c,'peral',460,1560,.95,'angry',m('DON PERAL'),t,(.8,0),hands=((-200,-150),(250,-420)))
    char(c,'limon',820,1560,.95,'shock' if k<2 else 'angry',0,t,(-.8,0),front=lambda c,hl,hr:scroll(c,hr[0],hr[1]-20,.8,25))
    c.restore(); vig(c,190,'#02030F')

def closeL2(c,u,d,t,m,L):
    close_bg(c,t,'#8A2A0A','#1A0400'); k=lt(t,L)
    c.save(); cam(c,540,720,1.0+.06*k)
    char(c,'limon',540,1540,1.95,'evil',m('LISANDRO'),t,(0,0),hands=((-230,-200),(260,-420)))
    c.restore(); vig(c,210,'#05000A')

def torchrun(c,u,d,t,m,L):
    k=lt(t,L); a=ease((k-.6)/1.0); b=ease((k-1.6)/2.4)
    c.save(); cam(c,560,1000,1.05+.03*k); hac_bg(c,1)
    char(c,'perla',120,1600,.8,'shock',0,t,(.8,-.2),variant=GALA)
    char(c,'peral',300,1600,.85,'shock',0,t,(.8,-.2))
    char(c,'coco',940,1580,.75,'shock',0,t,(-.8,-.2),hands=((-180,-150),(230,-330+200*a)))
    if a<1: torch(c,940+230*.75,1580-330*.75+150*a,t,.8)
    s_=.9-.4*b; lx=700-80*a-160*b; ly=1580-300*b
    char(c,'limon',lx,ly,s_,'evil',0,t,(-1,0),walk=1 if b>0 else 0,hands=((-230,-150),(230,-480)) if a>=1 else ((-230,-150),(230,-330)))
    if a>=1: torch(c,lx+230*s_,ly-480*s_+130*s_,t,.85*s_/.9)
    c.restore(); c.drawRect(R(0,0,W,H),P(C('#05082A',50))); vig(c,190,'#02030F')

def fire(c,u,d,t,m,L):
    close_bg(c,t,'#E8601A','#2A0800'); k=lt(t,L)
    c.save(); cam(c,540,720,1.0+.06*k,4*sin(t*20),0)
    char(c,'limon',540,1540,1.95,'laugh' if k>1.6 else 'evil',m('LISANDRO'),t,(0,0),hands=((-230,-200),(180,-560)))
    torch(c,540+180*1.95,1540-560*1.95+170,t,1.4)
    c.restore()
    r=random.Random(3)
    for i in range(30):
        y=(r.random()*H-t*(200+r.random()*200))%H; x=r.random()*W+30*sin(t*3+i); ell(c,x,y,4,4,P(C('#FFB040',200)))
    vig(c,200,'#1A0400')

def scream(c,u,d,t,m,L):
    close_bg(c,t,'#E8601A','#2A0410'); k=lt(t,L)
    c.save(); cam(c,540,720,1.0+.08*k,6*sin(k*60),0)
    char(c,'perla',540,1580,1.95,'cry',max(m('PERLA'),.5),t,(0,-.3),variant=GALA,hands=((-230,-560),(230,-560)))
    c.restore(); lines(c,t,'#FFD0A0',70); vig(c,190,'#14020A')

def end(c,u,d,t,m,L):
    c.save(); cam(c,540,1000,1.0+.03*u); hac_bg(c,1)
    a=ease(u/3)
    char(c,'limon',380+120*a,1300,.5,'evil',0,t,(1,0),walk=1,hands=((-230,-420),(150,-150)))
    torch(c,380+120*a-230*.5,1300-420*.5+60,t,.5)
    char(c,'perla',260,1640,.9,'cry',0,t,(.6,-.3),variant=GALA)
    char(c,'peral',820,1640,.95,'angry',0,t,(-.6,-.3))
    c.restore(); c.drawRect(R(0,0,W,H),P(C('#0A0A20',120)))
    c.drawRect(R(0,0,W,H),P(None,sh=rad(540,1000,900,[C('#FF7A1A',40),C('#FF7A1A',0)])))
    vig(c,200,'#02030F')
    k=back(u/.4); c.save(); c.translate(540,330); c.scale(k,k); text(c,'¿PODRÁN SALVAR',0,0,'title',104,'#FFFFFF','#1A0614',26,maxw=980); text(c,'LA HACIENDA?',0,135,'title',120,'#FFD23C','#1A0614',30,maxw=980); c.restore()
    w=u-1.5
    if w>0:
        k=back(w/.4)*(1+.03*sin(t*6)); c.save(); c.translate(540,1395); c.scale(k,k); fo(c,skia.Path().addRoundRect(R(-420,-78,840,156),78,78),P(None,sh=lin(0,-78,0,78,['#FF7A1A','#C4123F'])),10,C('#FFFFFF')); text(c,'Comenta FUEGO',0,32,'title',100,'#FFFFFF','#6B0A26',12,maxw=760); c.restore()
        text(c,'para el CAPÍTULO 7',540,1555,'title',78,'#FFE9A8','#1A0614',20)

threat=c5.threat
S=dict(threat=threat,tease=tease,title=title,alone=alone,talk=talk,mem=mem,enter=enter,exch=exch,snatch=snatch,laugh=laugh,voice=voice,reveal=reveal,
       closeP=closeP,closeD=closeD,closeL=closeL,sea=sea,mem2=mem2,hug=hug,free=free,stand=stand,closeL2=closeL2,torch=torchrun,fire=fire,scream=scream,end=end)
