# Escenas del Capítulo 5: El secreto de Kike. Cada escena: f(c, u=tiempo en escena, d=duración, t=tiempo global, m=boca(personaje), L=línea)
# Reutiliza fondos del Cap. 2 (cuarto de Kike), Cap. 3 (casita de noche) y Cap. 4 (salón de la hacienda, auto, disfraz).
from base import *
import importlib.util, os
_d=os.path.dirname(os.path.abspath(__file__))
def _load(n,p):
    sp=importlib.util.spec_from_file_location(n,os.path.join(_d,'..',p,'scenes.py')); m=importlib.util.module_from_spec(sp); sp.loader.exec_module(m); return m
c2=_load('cap02_scenes','cap02'); c3=_load('cap03_scenes','cap03'); c4=_load('cap04_scenes','cap04')
room_bg,candlef,letterpaper=c2.room_bg,c2.candlef,c2.letterpaper
house_bg=c3.house_bg
salon_bg,paintwall,disguise,scroll,limo,sparkle=c4.salon_bg,c4.paintwall,c4.disguise,c4.scroll,c4.limo,c4.sparkle
GALA='gala perlas'     # Perla sigue con el vestido del disfraz (sin sombrero)
TABLE=lambda c:(c.drawRect(R(-100,1200,W+200,900),P(None,sh=lin(0,1200,0,1500,['#8A5A32','#4A2A14']))),c.drawLine(-100,1202,W+100,1202,P(OUT,sw=8)))
def lt(t,L): return t-L['t0']

def letter_env(c,x,y,s=1,rot=0,txt=1):
    # sobre con la letra de don Peral
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s)
    fo(c,skia.Path().addRoundRect(R(-110,-70,220,140),8,8),P(None,sh=lin(-110,-70,110,70,['#FFF6DC','#EAD6A8'])),6)
    c.drawPath(poly([(-110,-70),(0,8),(110,-70)],False),P(C('#8A6A3A',200),sw=4))
    ell(c,0,4,16,16,P('#8DB02B')); c.drawCircle(0,4,16,P(OUT,sw=3))
    if txt:
        text(c,'Para: Kike',-96,46,'hand',34,'#1F3A8A',align='l'); text(c,'De: Don Peral',-100,-40,'hand',26,'#1F3A8A',align='l')
    c.restore()
def bagopen(c,hl,hr):
    pass

def trap(c,u,d,t,m,L):
    j=L['id']; sh=8*max(0,1-u/.6)
    c.save(); cam(c,540,1000,1.08+.03*u,sh*sin(u*60),0); salon_bg(c,1)
    for gx in(430,650): char(c,'coco',gx,1290,.62,'angry',0,t,(0,.3))
    char(c,'limon',820,1580,1.1,'evil',m('LISANDRO'),t,(-.6,0),hands=((-260,-330),(150,-150)) if j=='h1' else None)
    char(c,'perla',290,1600,1.1,'angry' if j=='h2' else 'shock',m('PERLA'),t,(.6,-.1),variant=GALA,hands=((-200,-150),(230,-330)) if j=='h2' else ((-200,-150),(210,-260)),
         front=disguise(hat=0,extra=lambda c,hl,hr:scroll(c,hr[0],hr[1]-20,.85,-25)))
    c.restore(); vig(c,200,'#05020A')

def tease(c,u,d,t,m,L):
    close_bg(c,t,'#6A4A9A','#120A26')
    c.save(); cam(c,540,760,1.0+.05*u)
    char(c,'kike',540,1560,1.85,'worried',0,t,(-.6,.2),hands=((-170,-150),(150,-150)))
    c.restore()
    # el bolso del cartero brilla: guarda un secreto
    z=1.0+.05*u; bx=540+(112*1.85)*z; by=H*.43+(1560-113*1.85-760)*z
    k=.6+.4*sin(t*5); ell(c,bx,by,170,150,P(C('#FFE9A0',int(90*k)),blur=40))
    for i in range(3):
        a=ease((lt(t,L)-.6-i*.4)/.5)
        if a>0: letter_env(c,bx-40+i*45,by-60-90*a,.55,-10+i*10,0)
    vig(c,190,'#05020A')

def title(c,u,d,t,m,L):
    c.save(); cam(c,540,820,1.1); hac_bg(c,1); c.restore(); c.drawRect(R(0,0,W,H),P(C('#0B0620',150)))
    a=back(u/.45); b=back((u-.15)/.45)
    char(c,'limon',860+500*(1-a),1390,1.08,'evil',0,t,(-.7,0))
    char(c,'kike',225-500*(1-a),1400,1.0,'worried',0,t,(.8,0),front=lambda c,hl,hr:letter_env(c,hr[0],hr[1]-40,.6,-8,0))
    char(c,'perla',545,1440,1.2,'sad',0,t,(0,.2),variant=GALA,hands=((-90,-130),(90,-130)))
    bigtitle(c,400,k=max(.01,b))
    k=ease((u-.9)/.3)
    if k>0:
        c.save(); c.translate(540,680); c.scale(k,k); fo(c,skia.Path().addRoundRect(R(-420,-52,840,104),52,52),'#D3122E',8,C('#FFE9A8')); text(c,'CAP. 5: EL SECRETO DE KIKE',0,24,'title',64,maxw=770); c.restore()

def dark(c,u,d,t,m,L):
    c.save(); cam(c,540,820,1.15+.03*u); salon_bg(c,1)
    char(c,'limon',780,1580,1.1,'shock',0,t,(-.3,-.8))
    char(c,'perla',300,1600,1.1,'shock',0,t,(.4,-.8),variant=GALA,front=lambda c,hl,hr:scroll(c,hr[0],hr[1]-20,.85,-25))
    c.restore()
    # las velas se apagan una por una
    k=ease((u-.5)/1.8); c.drawRect(R(0,0,W,H),P(C('#000006',int(225*k))))
    if k>.9:
        z=1.15+.03*u
        for sd in(-1,1): ell(c,540+(780+sd*57-540)*z,H*.43+(1140-820)*z,16,10,P(C('#FFF6C0',int(220*(k-.9)*10))))  # ojos de Lisandro en lo oscuro
    for i in range(5):
        x=W/2+(380+i*80-540)*(1.15+.03*u); y=H*.43+(222-820)*(1.15+.03*u)
        if u<.5+i*.4: ell(c,x,y,26,26,P(C('#FFC24A',160),blur=10))
        elif u<.9+i*.4:
            for s_ in range(3): ell(c,x+8*sin(t*4+s_),y-30-s_*30-(u-.5-i*.4)*60,10+s_*4,10+s_*4,P(C('#AAAAAA',60)))

def dark2(c,u,d,t,m,L):
    c.save(); cam(c,260,760,1.3+.03*u); salon_bg(c,1)
    c.save(); c.clipRect(R(70,420,300,480)); c.drawRect(R(70,420,300,480),P(C('#3A5AA0',140)))
    char(c,'sandia',220,1040,.85,'angry',m('SANDRA'),t,(.4,.3),hands=((-210,-420),(230,-560+30*sin(t*10)))); c.restore()
    fo(c,skia.Path().addRect(R(70,420,300,480)),P(C('#000000',0)),14,C('#6B3A1C'))
    c.restore()
    c.drawRect(R(0,0,W,H),P(None,sh=rad(260*0+W*.3,700,900,[C('#000006',0),C('#000006',120),C('#000006',235)],[0,.4,1])))
    # luz de luna que entra por la ventana
    c.drawPath(poly([(60,300),(460,300),(900,1900),(200,1900)]),P(C('#BFD4FF',25)))

def dark3(c,u,d,t,m,L):
    close_bg(c,t,'#3A0A14','#050002'); sh=10*max(0,1-u/.5)
    c.save(); cam(c,540,720,1.0+.05*u,sh*sin(u*70),0)
    char(c,'limon',540,1540,1.95,'angry',m('LISANDRO'),t,(0,0),hands=((-260,-420),(260,-420)))
    c.restore(); c.drawRect(R(0,0,W,H),P(C('#000010',90))); vig(c,220,'#000000')

def torch(c,x,y,t,s=1):
    c.drawLine(x,y,x,y-120*s,P('#5A3A1C',sw=14*s)); f=1+.1*sin(t*19)
    ell(c,x,y-160*s,120*s,120*s,P(C('#FF9A30',70),blur=30))
    q=skia.Path(); q.moveTo(x,y-210*s*f); q.cubicTo(x+30*s,y-160*s,x+24*s,y-120*s,x,y-120*s); q.cubicTo(x-24*s,y-120*s,x-30*s,y-160*s,x,y-210*s*f); c.drawPath(q,P('#FFB830'))
def run(c,u,d,t,m,L):
    j=L['id']
    if j=='r1':
        k=lt(t,L); pan=k*90
        c.save(); cam(c,540+pan,1000,1.05); hac_bg(c,1)
        for i,(kk,x,s,v) in enumerate((('kike',220,.85,''),('perla',420,.95,GALA),('sandia',640,.92,''))):
            char(c,kk,x+k*170,1560,s,'shock' if kk!='sandia' else 'angry',0,t+i*.13,(1,0),walk=1,variant=v,
                 front=(lambda c,hl,hr:scroll(c,hr[0],hr[1]-20,.8,-25)) if kk=='perla' else None)
        for gx in(-260,-60):
            char(c,'coco',gx+k*150,1500,.7,'angry',0,t,(1,0),walk=1); torch(c,gx+k*150+100,1500-170,t,.9)
        c.restore(); c.drawRect(R(0,0,W,H),P(C('#05082A',70))); vig(c,190,'#02030F'); return
    k=lt(t,L)
    c.save(); cam(c,640,1000,1.15+.03*k); hac_bg(c,1)
    limo(c,760,1540,.8)
    char(c,'kike',420,1580,.95,'angry',m('KIKE'),t,(.7,0),hands=((-200,-150),(240,-420)))
    char(c,'perla',180,1590,1.0,'shock',0,t,(.8,0),variant=GALA,walk=1,front=lambda c,hl,hr:scroll(c,hr[0],hr[1]-20,.8,-25))
    c.restore(); c.drawRect(R(0,0,W,H),P(C('#05082A',70))); vig(c,190,'#02030F')

def spill(c,u,d,t,m,L):
    c.save(); cam(c,540,980,1.12+.03*u); room_bg(c,0)
    char(c,'sandia',220,1260,.95,'shock' if u>1.6 else 'neutral',0,t,(.7,.3))
    char(c,'perla',830,1260,1.0,'shock' if u>1.6 else 'sad',0,t,(-.6,.3),variant=GALA)
    char(c,'kike',520,1260,1.0,'shock' if u>1.3 else 'happy',0,t,(0,.4),hands=((-180,-140),(140,-130)))
    TABLE(c)
    candlef(c,960,1330,t,.8)
    # las cartas salen volando del bolso y caen sobre la mesa
    rnd=random.Random(11)
    for i in range(16):
        st=1.3+i*.08; k=(u-st)
        if k<0: continue
        x0,y0=520+112,1260-113; vx=rnd.uniform(-420,420); vy=rnd.uniform(-900,-500); g=1900
        tt_=min(k,1.2); x=x0+vx*tt_; y=y0+vy*tt_+g*tt_*tt_/2; yl=rnd.uniform(1250,1420)
        if y>yl and vy+g*tt_>0: y=yl
        letter_env(c,x,y,.5,rnd.uniform(-30,30)+k*90*(y<yl),0)
    c.restore(); c.drawRect(R(0,0,W,H),P(None,sh=rad(860,780,1300,[C('#FFB040',35),C('#000000',0),C('#05020A',200)],[0,.45,1])))

def letters(c,u,d,t,m,L):
    j=L['id']; c.drawRect(R(0,0,W,H),P(None,sh=rad(540,760,1200,['#6A3A18','#1A0A04'])))
    rnd=random.Random(5)
    for i in range(14): letter_env(c,rnd.uniform(80,1000),rnd.uniform(380,1500),.9,rnd.uniform(-35,35),1)
    if j=='l1':
        k=lt(t,L); c.save(); cam(c,540,1120,1.0+.04*k)
        char(c,'perla',540,1900,1.5,'shock',m('PERLA'),t,(0,-.6),variant=GALA,hands=((-240,-560),(240,-560)),front=lambda c,hl,hr:letter_env(c,(hl[0]+hr[0])/2,hl[1]-40,1.6,-3,1))
        c.restore()
        if k<.5: lines(c,t,'#FFE9B0',int(80*(1-k/.5)))
    else:
        k=lt(t,L); c.drawRect(R(0,0,W,H),P(C('#0A0402',110)))
        n=min(4,int(k/.7)+1)
        for i in range(n):
            a=back((k-i*.7)/.3); letter_env(c,300+(i%2)*480,640+(i//2)*520,1.75*a,(-6,5,4,-5)[i],1)
        if k>2.6:
            text(c,'Don Peral',780,400,'hand',90,'#FFE9A8','#1A0614',10)
    vig(c,190,'#0A0402')

def confront(c,u,d,t,m,L):
    j=L['id']; who=L['who']
    foc={'PERLA':(330,950),'KIKE':(780,950),'SANDRA':(560,950)}[who]; z=1.35+.03*lt(t,L)
    c.save(); cam(c,*foc,z); room_bg(c,0)
    char(c,'sandia',560,1250,.92,'shock' if j=='c4' else 'worried',m('SANDRA'),t,(.5,.2) if j!='c4' else (.6,0),hands=((-200,-150),(230,-330)) if j=='c4' else None)
    pe={'c1':'sad','c2':'shock','c3':'cry','c4':'cry','c5':'angry'}[j]
    char(c,'perla',300,1260,1.05,pe,m('PERLA'),t,(.7,0),variant=GALA,hands=((-160,-130),(230,-400)) if j=='c1' else None,
         front=(lambda c,hl,hr:letter_env(c,hr[0]+20,hr[1]-30,.7,-15,0)) if j=='c1' else None)
    char(c,'kike',820,1260,1.0,'sad',m('KIKE'),t,(-.7,.4))
    TABLE(c)
    rnd=random.Random(5)
    for i in range(8): letter_env(c,rnd.uniform(120,960),rnd.uniform(1260,1400),.45,rnd.uniform(-30,30),0)
    candlef(c,960,1330,t,.8)
    c.restore(); c.drawRect(R(0,0,W,H),P(None,sh=rad(540,800,1300,[C('#FFB040',30),C('#000000',0),C('#05020A',210)],[0,.45,1])))
    if j=='c2' and lt(t,L)<.5: lines(c,t,'#FFFFFF',int(80*(1-lt(t,L)/.5)))

def betray(c,u,d,t,m,L):
    j=L['id']; close_bg(c,t,'#2A6A3A' if j=='b1' else '#7A1A28','#06140A' if j=='b1' else '#120206')
    c.save(); cam(c,540,720,1.0+.05*lt(t,L))
    char(c,'perla',540,1560,1.9,'cry' if j=='b1' else 'angry',m('PERLA'),t,(0,0) if j=='b1' else (.3,0),variant=GALA,hands=((-200,-330),(200,-330)) if j=='b1' else ((-230,-150),(250,-420)))
    c.restore(); vig(c,190,'#05000A')

def moon(c,u,d,t,m,L):
    k=lt(t,L); c.save(); cam(c,520,1000,1.0+.03*k); house_bg(c,0)
    # puerta abierta con luz
    c.drawRect(R(560,1010,150,350),P(None,sh=lin(0,1010,0,1360,['#FFE2A0','#E8902A']))); fo(c,skia.Path().addRect(R(560,1010,150,350)),P(C('#000000',0)),10,C('#3A2010'))
    char(c,'perla',600-420*ease(k/2.6),1560,.9-.12*ease(k/2.6),'cry',0,t,(-1,0),flip=-1,walk=1,variant=GALA)
    c.restore(); petals(c,t,6,'#FFC2D4'); vig(c,190,'#02030F')

def moon2(c,u,d,t,m,L):
    k=lt(t,L); c.save(); cam(c,420,1000,1.1+.03*k); house_bg(c,0)
    c.drawRect(R(560,1010,150,350),P(None,sh=lin(0,1010,0,1360,['#FFE2A0','#E8902A']))); fo(c,skia.Path().addRect(R(560,1010,150,350)),P(C('#000000',0)),10,C('#3A2010'))
    a=ease(k/1.0)
    char(c,'perla',180,1560,.82,'cry',0,t,(1,0) if k>.8 else (-1,0),variant=GALA)
    char(c,'kike',640-160*a,1560,.88,'worried',m('KIKE'),t,(-1,0),walk=1 if a<1 else 0,hands=((-170,-330),(180,-150)),front=lambda c,hl,hr:letter_env(c,hl[0]+10,hl[1]-20,.45,-10,0))
    c.restore(); vig(c,190,'#02030F')

def sepia(c,a=.6):
    c.drawRect(R(0,0,W,H),P(C('#7A4A1A',int(120*a))))
def letter2(c,u,d,t,m,L):
    k=lt(t,L); c.drawRect(R(0,0,W,H),P(None,sh=rad(540,760,1200,['#E8C890','#5A3A1A'])))
    # recuerdo: la cara de don Peral sobre la carta (sin mostrar dónde está)
    c.save(); cam(c,540,1000,1.0+.03*k); char(c,'peral',540,1540,1.7,'sad',m('DON PERAL'),t,(0,.2)); c.restore()
    sepia(c,.8); c.drawRect(R(0,0,W,H),P(C('#F2E0B8',70)))
    c.save(); c.translate(540,1190); c.rotate(-3)
    fo(c,skia.Path().addRect(R(-400,-230,800,440)),P(None,sh=lin(-400,-230,400,210,['#FFF9E6','#F0DDB0'])),7)
    for i,s in enumerate(('Kike, cuida a mi hija.','Si Lisandro sabe que estoy','vivo, irá por ella.')):
        n=int(len(s)*min(1,max(0,(k-i*1.2)/1.2)))
        text(c,s[:n],-350,-120+i*100,'hand',78,'#1F3A8A',align='l')
    text(c,'— P.',260,170,'hand',70,'#1F3A8A',align='l')
    c.restore(); vig(c,200,'#2A1406')

def moon3(c,u,d,t,m,L):
    j=L['id']; k=lt(t,L)
    foc={'k3':(620,960),'p1':(380,960),'p2':(620,960)}[j]
    c.save(); cam(c,*foc,1.35+.03*k); house_bg(c,0)
    pe={'k3':'sad','p1':'cry','p2':'sad'}[j]
    char(c,'perla',380,1560,.95,pe,m('PERLA'),t,(.8,0),variant=GALA,hands=((-200,-330),(200,-330)) if j=='p1' else None)
    char(c,'kike',660,1560,.92,'happy' if j=='p2' else 'sad',m('KIKE'),t,(-.8,0),hands=((-170,-330),(180,-150)) if j=='k3' else None,front=(lambda c,hl,hr:letter_env(c,hl[0]+10,hl[1]-20,.45,-10,0)) if j=='k3' else None)
    c.restore()
    if j=='p2':
        petals(c,t,14,'#FF5C8A')
    vig(c,190,'#02030F')

def bushes(c,u,d,t,m,L):
    k=lt(t,L); c.save(); cam(c,540,1100,1.2+.05*k); house_bg(c,0)
    pk=ease((k-.4)/.8)
    char(c,'limon',560,1500-140*pk,1.0,'evil',0,t,(-.6,0))
    c.drawRect(R(-200,700,W+400,1400),P(C('#05082A',150)))
    bush(c,420,1450,1.3); bush(c,760,1470,1.2)
    for x,y in((380,1450),(790,1460)): ell(c,x,y,20,20,P(C('#E8305A',200)))
    c.restore(); vig(c,220,'#02030F')

def capture(c,u,d,t,m,L):
    j=L['id']; k=lt(t,L); sh=8*max(0,1-k/.4) if j=='x3' else 0
    c.save(); cam(c,560,1000,1.1+.03*k,sh*sin(k*70),0); house_bg(c,0)
    # dos guardias coco agarran a Kike
    kx=600
    char(c,'coco',kx-170,1560,.85,'angry',0,t,(.6,0),hands=((-180,-150),(230,-330)))
    char(c,'coco',kx+170,1560,.85,'angry',0,t,(-.6,0),hands=((-230,-330),(180,-150)))
    char(c,'kike',kx,1580,.88,'shock' if j=='x2' else 'angry',m('KIKE'),t,(-.8,0) if j=='x3' else (.4,-.3),hands=((-230,-520+20*sin(t*14)),(230,-520+20*sin(t*14+2))))
    char(c,'limon',900,1570,1.02,'evil',m('LISANDRO'),t,(-.8,0),hands=((-230,-330),(150,-150)) if j=='x2' else None)
    char(c,'perla',180,1570,.95,'shock',0,t,(.8,0),variant=GALA,front=lambda c,hl,hr:scroll(c,hr[0],hr[1]-20,.8,-25))
    c.restore(); vig(c,190,'#02030F')
    if j=='x2' and k<.5: lines(c,t,'#FFD0D0',int(80*(1-k/.5)))

def scream(c,u,d,t,m,L):
    close_bg(c,t,'#C4183A','#2A0410'); k=lt(t,L)
    c.save(); cam(c,540,720,1.0+.08*k,6*sin(k*60),0)
    char(c,'perla',540,1580,1.95,'cry',max(m('PERLA'),.5),t,(0,-.3),variant=GALA,hands=((-230,-560),(230,-560)))
    c.restore(); lines(c,t,'#FFD0D0',70); vig(c,190,'#14020A')

def threat(c,u,d,t,m,L):
    close_bg(c,t,'#7A1A28','#120206'); k=lt(t,L)
    c.save(); cam(c,540,720,1.0+.05*k)
    char(c,'limon',540,1540,1.95,'evil',m('LISANDRO'),t,(0,0),hands=((-230,-200),(260,-420)))
    c.restore(); candlef(c,150,1720,t,1.2); vig(c,200,'#05000A')

def end(c,u,d,t,m,L):
    c.save(); cam(c,540,1000,1.0+.03*u); house_bg(c,0)
    a=ease(u/3)
    for gx in(560,860):
        char(c,'coco',gx+260*a,1420,.6,'angry',0,t,(1,0),walk=1)
    char(c,'kike',710+260*a,1440,.6,'cry',0,t,(-1,0),walk=1,hands=((-200,-420),(200,-420)))
    char(c,'perla',300,1620,1.0,'cry',0,t,(.6,-.3),variant=GALA,front=lambda c,hl,hr:scroll(c,hr[0],hr[1]-10,.8,-20))
    c.restore(); c.drawRect(R(0,0,W,H),P(C('#0A0A20',120)))
    vig(c,200,'#02030F')
    k=back(u/.4); c.save(); c.translate(540,330); c.scale(k,k); text(c,'¿SALVARÁ A KIKE',0,0,'title',104,'#FFFFFF','#1A0614',26,maxw=980); text(c,'O AL CONTRATO?',0,135,'title',120,'#FFD23C','#1A0614',30,maxw=980); c.restore()
    w=u-1.5
    if w>0:
        k=back(w/.4)*(1+.03*sin(t*6)); c.save(); c.translate(540,1395); c.scale(k,k); fo(c,skia.Path().addRoundRect(R(-420,-78,840,156),78,78),P(None,sh=lin(0,-78,0,78,['#FF4A78','#C4123F'])),10,C('#FFFFFF')); text(c,'Comenta CARTERO',0,32,'title',100,'#FFFFFF','#6B0A26',12,maxw=760); c.restore()
        text(c,'para el CAPÍTULO 6',540,1555,'title',78,'#FFE9A8','#1A0614',20)
S=dict(trap=trap,tease=tease,title=title,dark=dark,dark2=dark2,dark3=dark3,run=run,spill=spill,letters=letters,confront=confront,betray=betray,moon=moon,moon2=moon2,letter2=letter2,moon3=moon3,bushes=bushes,capture=capture,scream=scream,threat=threat,end=end)
