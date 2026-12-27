# Escenas de La Voz Robada - Capítulo 3: La audición. Reutiliza todo lo de vr02 (que a su vez trae vr01).
# Nuevos: antifaz de Mora (mask), cartel del concurso, escenario del concurso (contest_bg), mesa del jurado, botón dorado, confeti.
from base import *
import importlib.util, os
_d=os.path.dirname(os.path.abspath(__file__))
def _load(n,p):
    sp=importlib.util.spec_from_file_location(n,os.path.join(_d,'..',p,'scenes.py')); m=importlib.util.module_from_spec(sp); sp.loader.exec_module(m); return m
v2=_load('vr02_scenes','vr02')
globals().update({k:v for k,v in vars(v2).items() if not k.startswith('__') and k not in('S',)})

# ---------- utilería ----------
def star(c,x,y,r,col='#FFD23C',rot=0):
    pts=[(x+(r if i%2==0 else r*.45)*sin(rot+i*pi/5),y-(r if i%2==0 else r*.45)*cos(rot+i*pi/5)) for i in range(10)]
    fo(c,poly(pts),col,max(2,r*.12))
def mask(c,x=0,y=-352,s=1):
    # antifaz morado con estrellas doradas (en coordenadas del cuerpo de Mora: ojos en (±52,-352))
    c.save(); c.translate(x,y); c.scale(s,s)
    q=smooth([(-175,-30),(-120,-78),(-40,-70),(0,-48),(40,-70),(120,-78),(175,-30),(160,40),(90,78),(20,60),(0,40),(-20,60),(-90,78),(-160,40)])
    for sd in(-1,1): q.addOval(skia.Rect(sd*52-47,-56,sd*52+47,56))
    q.setFillType(skia.PathFillType.kEvenOdd)
    c.drawPath(q,P(None,sh=lin(0,-80,0,80,['#9A4AD8','#4A1478']))); c.drawPath(q,P(OUT,sw=7))
    for sd in(-1,1): star(c,sd*150,-62,22);
    star(c,0,-70,16)
    for sd in(-1,1): c.drawPath(path2([(sd*170,-10),(sd*215,30),(sd*205,95)]),P('#6A2C9A',sw=10))
    c.restore()
MASK=lambda c,hl,hr:mask(c)
def MASKMIC(c,hl,hr): mask(c); mic(c,hr[0],hr[1]-20,1.1,-15)
def maskobj(c,x,y,s=1,rot=0):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s); mask(c,0,0,1); c.restore()
def sparkles(c,t,x0,y0,r=300,n=10,col='#FFE9A0'):
    for i in range(n):
        an=i*2*pi/n+t*.8; rr=r*(.7+.3*sin(t*3+i)); a=int(200*(.5+.5*sin(t*5+i*1.7)))
        star(c,x0+rr*cos(an),y0+rr*sin(an),14+6*sin(t*4+i),C(col,a))
def confetti(c,t,t0,n=60,gold=1):
    r=random.Random(7); u=t-t0
    if u<0: return
    for i in range(n):
        x=r.uniform(0,W); sp=r.uniform(260,520); y=-60+((u*sp+r.uniform(0,1900))%2000)
        col=['#FFD23C','#FFE9A0','#E0A010'][i%3] if gold else ['#FF5C8A','#FFD23C','#5AB8F0','#8CC63F','#B86AE6'][i%5]
        c.save(); c.translate(x+30*sin(u*3+i),y); c.rotate(u*200+i*40); c.drawRect(R(-12,-6,24,12),P(col)); c.restore()
def contest_bg(c,_=0):
    stage_bg(c,0)
    fo(c,skia.Path().addRoundRect(R(150,500,780,190),30,30),P(None,sh=lin(0,500,0,690,['#FFE27A','#E0A010'])),8)
    text(c,'LA GRAN VOZ',540,585,'title',84,'#8E0B2E',maxw=720); text(c,'FRUTAL',540,668,'title',70,'#6A2C9A',maxw=720)
    for sd in(-1,1): star(c,540+sd*330,595,34,'#FFFFFF')
def spot(c,x,a=60,col='#FFF6D0'):
    c.drawPath(poly([(x-90,-100),(x+90,-100),(x+330,1700),(x-330,1700)]),P(C(col,a),blur=10))
def desk(c,y=1500,w=1100):
    fo(c,skia.Path().addRect(R(540-w/2,y,w,600)),P(None,sh=lin(0,y,0,y+400,['#6A1E4A','#2A0A1E'])),8)
    fo(c,skia.Path().addRect(R(540-w/2,y-30,w,40)),'#C9A400',6)
def gbutton(c,x,y,s=1,press=0):
    c.save(); c.translate(x,y); c.scale(s,s)
    fo(c,oval(0,10,110,40),'#3A3A4A',6)
    h=40*(1-press); fo(c,skia.Path().addRect(R(-80,-h,160,h+10)),'#C9A400',5)
    fo(c,oval(0,-h,80,30),P(None,sh=rad(-20,-h-10,90,['#FFF6B0','#FFD23C','#C98A00'])),6)
    c.restore()
def poster(c,x,y,s=1,rot=0,t=0):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s)
    c.drawRect(R(-400,-560,800,1120),P(C('#000000',120),blur=24))
    fo(c,skia.Path().addRect(R(-400,-560,800,1120)),P(None,sh=lin(0,-560,0,560,['#3A0A5A','#8A1A5A'])),9,C('#FFE9A8'))
    for i in range(14): ell(c,-360+i*55,-520,9,9,P(C('#FFE9A0',220))); ell(c,-360+i*55,520,9,9,P(C('#FFE9A0',220)))
    text(c,'GRAN CONCURSO',0,-430,'title',64,'#FFE9A8')
    fo(c,skia.Path().addRoundRect(R(-350,-380,700,190),28,28),P(None,sh=lin(0,-380,0,-190,['#FFE27A','#E0A010'])),7)
    text(c,'LA GRAN VOZ',0,-290,'title',88,'#8E0B2E',maxw=640); text(c,'FRUTAL',0,-212,'title',70,'#6A2C9A')
    char(c,'granada',0,240,.55,'smug',0,t,(0,.2),hands=((-230,-150),(200,-420)),front=lambda c,hl,hr:mic(c,hr[0],hr[1]-20,1.1,-15))
    text(c,'JURADO: GIANNA GRANADA',0,320,'title',52,'#FFFFFF',maxw=700)
    fo(c,skia.Path().addRoundRect(R(-330,360,660,120),20,20),'#FFF6DC',6); text(c,'PREMIO: ¡GRABA TU DISCO!',0,438,'title',50,'#C4123F',maxw=620)
    c.restore()
def audience(c,y,t,s=1.2,cheer=0,dark=1): listeners(c,y,t,s,cheer,dark)
def seatbg(c):
    contest_bg(c,0); c.drawRect(R(-800,-800,W+1600,H+1800),P(C('#0A0418',120)))

# ---------- escenas ----------
def hook(c,u,d,t,m,L):
    k=lt(t,L); sh=9*sin(t*40)*max(0,1-k/.7)
    close_bg(c,t,'#4A1A5A','#0A0410')
    glow(c,540,700,800,int(60*min(1,k/.4)),'#B86AE6')
    c.save(); cam(c,540,720,1.0+.05*k,sh,0)
    char(c,'maracuya',540,1540,1.95,'shock' if k<1.8 else 'angry',m('MARACUYÁ'),t,(.2,-.1),hands=((-240,-200),(260,-500)))
    c.restore()
    if k>2.0:
        a=back((k-2.0)/.4); c.save(); c.translate(540,330); c.scale(a,a); maskobj(c,0,0,1.6,-6); c.restore()
    vig(c,200,'#05000F')

def tease(c,u,d,t,m,L):
    k=lt(t,L)
    c.save(); cam(c,540,1050,1.0+.04*k); contest_bg(c,0)
    spot(c,540,70)
    char(c,'mora',540,1450,.82,'love',0,t,(0,-.2),hands=((-200,-150),(200,-420)),front=MASKMIC)
    c.restore(); audience(c,1790,t,1.3,.3)
    musicnotes(c,t,540,1000,5,'#FFE9A0'); vig(c,170,'#05000F')

def title(c,u,d,t,m,L):
    c.save(); cam(c,540,820,1.1); contest_bg(c,0); c.restore(); c.drawRect(R(0,0,W,H),P(C('#0B0620',130)))
    a=back(u/.45); b=back((u-.15)/.45)
    char(c,'maracuya',860+500*(1-a),1390,.95,'evil',0,t,(-.7,0))
    char(c,'granada',225-500*(1-a),1400,.92,'worried',0,t,(.7,0))
    char(c,'mora',545,1450,1.2,'happy',0,t,(0,.2),hands=((-200,-150),(200,-420)),front=MASKMIC)
    bigt(c,400,max(.01,b))
    k=ease((u-.9)/.3)
    if k>0:
        c.save(); c.translate(540,680); c.scale(k,k); fo(c,skia.Path().addRoundRect(R(-420,-52,840,104),52,52),'#6A2C9A',8,C('#FFE9A8')); text(c,'CAP. 3: LA AUDICIÓN',0,24,'title',64,maxw=770); c.restore()

def room(c,u,d,t,m,L):
    k=lt(t,L)
    c.save(); cam(c,540,900,1.05+.04*k); room_bg(c,0)
    fo(c,skia.Path().addRect(R(560,1180,460,140)),'#6B4A2A',7)
    uke(c,880,1150,.8,-20)
    char(c,'mora',360,1600,.9,'sad',0,t,(.3,-.5),hands=((-200,-330),(220,-330)),front=lambda c,hl,hr:paperslip(c,hr[0]-40,hr[1]-40,1.2,-8))
    c.restore(); vig(c,180,'#05000F')

def roomM(c,u,d,t,m,L):
    k=lt(t,L)
    close_bg(c,t,'#5A3A8A','#14082A')
    c.save(); cam(c,540,720,1.0+.04*k)
    char(c,'mora',540,1540,1.95,'worried' if k<2.5 else 'shock',m('MORA'),t,(0,-.2),hands=((-200,-150),(230,-420)),front=lambda c,hl,hr:paperslip(c,hr[0],hr[1]-40,1.3,-8))
    c.restore(); vig(c,200,'#05000F')

def roomT(c,u,d,t,m,L):
    k=lt(t,L); a=ease(k/1.2)
    c.save(); cam(c,540,1180,1.45+.03*k); room_bg(c,0)
    char(c,'mora',330,1600,.85,'worried',0,t,(1,-.1))
    char(c,'tomate',1150-380*a,1600,.88,'happy',m('TOMÁS'),t,(-.8,0),walk=1 if a<1 else 0,variant='audif',hands=((-260,-330),(200,-150)),front=lambda c,hl,hr:fo(c,skia.Path().addRoundRect(R(hl[0]-30,hl[1]-110,60,200),20,20),'#FFE27A',5))
    c.restore(); vig(c,170,'#05000F')

def poster_sc(c,u,d,t,m,L):
    k=lt(t,L); a=ease(k/.6)
    c.drawRect(R(0,0,W,H),P(None,sh=rad(540,900,1200,['#5A3A7A','#120818'])))
    poster(c,540,820,(.82+.12*a)*(1+.02*k/4),-3+3*a,t)
    sparkles(c,t,540,820,560,12)
    vig(c,150,'#05000A')

def roomM2(c,u,d,t,m,L):
    k=lt(t,L)
    close_bg(c,t,'#3A4A6A','#0A0E1A')
    c.save(); cam(c,540,720,1.0+.04*k)
    char(c,'mora',540,1540,1.95,'sad',m('MORA'),t,(.3,.2),hands=((-200,-110),(200,-110)))
    c.restore(); vig(c,200,'#02030F')

def roomT2(c,u,d,t,m,L):
    k=lt(t,L)
    close_bg(c,t,'#E8704A','#4A0A0A')
    c.save(); cam(c,540,720,1.0+.04*k)
    char(c,'tomate',540,1540,1.95,'smug' if k<1 else 'happy',m('TOMÁS'),t,(0,0),variant='audif',hands=((-200,-150),(240,-470)),front=lambda c,hl,hr:maskobj(c,hr[0]+20,hr[1]-80,.75,-10) if k>.9 else None)
    c.restore(); vig(c,200,'#05000A')

def mask_sc(c,u,d,t,m,L):
    k=lt(t,L); a=back(k/.6)
    c.drawRect(R(0,0,W,H),P(None,sh=rad(540,800,1100,['#8A4AC8','#1A0630'])))
    glow(c,540,800,600,70,'#FFE9A0')
    c.save(); c.translate(540,820); c.scale(max(.01,a)*2.6,max(.01,a)*2.6); c.rotate(6*sin(t*1.5)); maskobj(c,0,0,1,0); c.restore()
    sparkles(c,t,540,820,480,14)
    vig(c,150,'#05000A')

def maskM(c,u,d,t,m,L):
    k=lt(t,L)
    close_bg(c,t,'#B86AE6','#2A0A40')
    c.save(); cam(c,540,720,1.0+.04*k)
    char(c,'mora',540,1540,1.95,'happy' if k>.6 else 'neutral',m('MORA'),t,(0,-.1),hands=((-220,-200),(230,-200)),front=MASK)
    c.restore(); sparkles(c,t,540,700,520,12); vig(c,180,'#05000A')

def line(c,u,d,t,m,L):
    k=lt(t,L)
    c.save(); cam(c,540,1050,1.0+.03*k); studio_bg(c,0,0)
    fo(c,skia.Path().addRoundRect(R(300,880,480,90),16,16),'#C4123F',7); text(c,'AUDICIONES HOY',540,942,'title',52,'#FFFFFF',maxw=440)
    c.restore()
    c.save(); c.translate(-((k*90)%85),0); audience(c,1640,t,1.15,.2,0); c.restore()
    c.save(); c.translate(-((k*60)%85)-40,0); audience(c,1820,t+.5,1.3,.2,0); c.restore()
    vig(c,130,'#1A0A04')

def lineT(c,u,d,t,m,L):
    k=lt(t,L)
    c.save(); cam(c,560,1120,1.45+.03*k); studio_bg(c,0,0)
    char(c,'mora',380,1600,.85,'worried',0,t,(.8,-.1),front=MASK)
    char(c,'tomate',750,1600,.88,'happy',m('TOMÁS'),t,(-.8,0),variant='audif',hands=((-260,-300),(200,-150)),front=lambda c,hl,hr:recorder(c,hr[0],hr[1]-40,.9,1,t))
    c.restore(); vig(c,170,'#1A0A04')

def judges(c,u,d,t,m,L):
    k=lt(t,L); z=1.0+.04*k
    c.save(); cam(c,540,1100,z); seatbg(c)
    char(c,'granada',350,1640,.95,'worried',0,t,(.2,.3),hands=((-230,-150),(200,-150)))
    char(c,'maracuya',740,1640,.95,'smug',0,t,(-.6,0),hands=((-230,-150),(200,-150)))
    desk(c,1480)
    gbutton(c,350,1445,.9)
    c.restore(); vig(c,170,'#05000F')

def judgesM(c,u,d,t,m,L):
    k=lt(t,L)
    c.save(); cam(c,700,1180,1.45+.03*k); seatbg(c)
    char(c,'granada',350,1640,.95,'sad',0,t,(.6,.3))
    char(c,'maracuya',740,1640,.95,'smug',m('MARACUYÁ'),t,(.2,.3),hands=((-200,-150),(240,-330)))
    desk(c,1480)
    c.restore(); vig(c,170,'#05000F')

def stageM(c,u,d,t,m,L):
    k=lt(t,L); a=ease(k/1.0)
    c.save(); cam(c,540,1100,1.15+.05*k); contest_bg(c,0)
    spot(c,540,int(30+50*a))
    char(c,'mora',540,1500,.85,'worried' if k<2.4 else 'happy',m('MORA'),t,(0,-.1),hands=((-200,-150),(200,-420)),front=MASKMIC)
    c.restore(); audience(c,1800,t,1.3,0); vig(c,180,'#05000F')

def singing(c,u,d,t,m,L):
    k=lt(t,L)
    close_bg(c,t,'#FFB8E0','#6A2C9A')
    spot(c,540,40)
    c.save(); cam(c,540,760,1.0+.04*k)
    char(c,'mora',540,1560,1.55,'love' if (k%3)<1.5 else 'happy',m('MORA'),t,(0,-.2),hands=((-200,-150),(200,-420)),front=MASKMIC)
    c.restore(); musicnotes(c,t,540,1000,7,'#FFFFFF'); petals(c,t,10,'#FFE0F4'); vig(c,140,'#2A0A3A')

def crowd(c,u,d,t,m,L):
    k=lt(t,L); ch=1 if k>2.0 else 0
    c.save(); cam(c,540,1100,1.0); contest_bg(c,0); spot(c,540,60)
    char(c,'mora',540,1440,.7,'happy' if ch else 'worried',0,t,(0,.1),hands=((-200,-150),(200,-420)),front=MASKMIC)
    c.restore()
    audience(c,1640,t,1.15,ch); audience(c,1820,t+.4,1.35,ch)
    if ch: confetti(c,t,L['t0']+2.0,40,0)
    vig(c,160,'#05000F')

def giannaJ(c,u,d,t,m,L):
    k=lt(t,L)
    close_bg(c,t,'#FFD27A','#7A3A10')
    c.save(); cam(c,540,720,1.0+.04*k)
    char(c,'granada',540,1540,1.95,'shock' if k<1.4 else 'cry',m('GIANNA'),t,(0,-.1),hands=((-230,-150),(200,-150)))
    c.restore(); vig(c,190,'#1A0A04')

def golden(c,u,d,t,m,L):
    k=lt(t,L); pr=1 if k>.6 else ease(k/.6)
    c.save(); cam(c,540,1180,1.2); seatbg(c)
    char(c,'granada',540,1640,.95,'happy',m('GIANNA'),t,(0,.3),hands=((-230,-150),(60,-40-60*(1-pr))))
    desk(c,1480); gbutton(c,560,1445,1.1,pr)
    c.restore()
    if k>.6:
        glow(c,540,900,900,int(60*max(.3,1-(k-.6)/1.5)),'#FFD23C'); confetti(c,t,L['t0']+.6,70,1)
        a=back((k-.7)/.4); c.save(); c.translate(540,330); c.rotate(-4); c.scale(a,a)
        fo(c,skia.Path().addRoundRect(R(-400,-80,800,150),75,75),P(None,sh=lin(0,-80,0,70,['#FFE27A','#E0A010'])),9)
        text(c,'¡PASE DORADO!',0,30,'title',104,'#8E0B2E',maxw=740); c.restore()
    vig(c,160,'#05000F')

def maracJ(c,u,d,t,m,L):
    k=lt(t,L)
    close_bg(c,t,'#4A1A5A','#0A0410')
    c.save(); cam(c,540,720,1.0+.05*k)
    char(c,'maracuya',540,1540,1.95,'smug' if k<1.5 else 'evil',m('MARACUYÁ'),t,(.7,-.2),hands=((-230,-200),(100,-470)))
    c.restore(); confetti(c,t,L['t0']-3,25,1); vig(c,200,'#05000F')

def hallsign(c):
    fo(c,skia.Path().addRoundRect(R(390,590,300,90),12,12),'#14141F',5); text(c,'CAMERINOS',540,650,'title',42,'#FFD23C',maxw=270)
def backstage(c,u,d,t,m,L):
    k=lt(t,L); a=ease(k/2.6)
    c.save(); cam(c,540,1180,1.0+.04*k); hall_bg(c,0); hallsign(c)
    char(c,'mora',320+60*a,1700,.74,'happy',0,t,(.6,-.2),walk=1 if a<1 else 0,front=MASK)
    char(c,'granada',1150-380*a,1700,.76,'worried',0,t,(-.8,-.1),walk=1 if a<1 else 0)
    c.restore(); glow(c,540,800,700,40,'#FFF6C0'); vig(c,170,'#05000F')

def backG(c,u,d,t,m,L):
    k=lt(t,L)
    c.save(); cam(c,560,1050,1.35+.03*k); hall_bg(c,0); hallsign(c)
    char(c,'mora',380,1600,.82,'shock',0,t,(.8,-.1),front=MASK)
    char(c,'granada',760,1600,.86,'worried' if k<2.5 else 'happy',m('GIANNA'),t,(-.8,0),hands=((-260,-260),(200,-150)))
    c.restore(); vig(c,170,'#05000F')

def backM(c,u,d,t,m,L):
    k=lt(t,L)
    close_bg(c,t,'#5A3A8A','#14082A')
    c.save(); cam(c,540,720,1.0+.04*k)
    char(c,'mora',540,1540,1.95,'worried',m('MORA'),t,(.3,-.1),hands=((-200,-150),(230,-330)),front=MASK)
    c.restore(); vig(c,200,'#05000F')

def backG2(c,u,d,t,m,L):
    k=lt(t,L)
    close_bg(c,t,'#C4507A','#3A0418')
    c.save(); cam(c,540,720,1.0+.04*k)
    char(c,'granada',540,1540,1.95,'worried',m('GIANNA'),t,(-.6+1.2*(k%2>1),0),hands=((-230,-150),(120,-470)))
    c.restore(); vig(c,200,'#05000A')
    if k>.5:
        for sd in(-1,1):
            text(c,'?',540+sd*400,500+20*sin(t*3+sd),'title',120,C('#FFFFFF',150))

def office_sc(c,u,d,t,m,L):
    k=lt(t,L)
    c.save(); cam(c,820,1050,1.15+.04*k); office_bg(c,1)
    machine(c,900,1250,1.0,t,1)
    char(c,'maracuya',560,1520,.92,'evil',0,t,(1,-.3),hands=((-200,-150),(250,-450)),front=lambda c,hl,hr:tape(c,hr[0]+20,hr[1]-40,.35,'MORA',10))
    c.restore()
    dark(c,800,900,700,150); glow(c,880,700,500,50,'#5AFF8A')

def tapeplay(c,u,d,t,m,L):
    k=lt(t,L)
    c.drawRect(R(0,0,W,H),P(None,sh=rad(540,700,1100,['#1A3A2A','#020806'])))
    c.save(); c.translate(540,700); c.scale(1.0+.03*k/3,1.0+.03*k/3)
    fo(c,skia.Path().addRoundRect(R(-470,-380,940,700),30,30),'#3A3A4A',10)
    fo(c,skia.Path().addRoundRect(R(-420,-330,840,600),16,16),'#04140A',6)
    text(c,'MORA - MERCADO',0,-250,'title',56,'#5AB8F0',maxw=760)
    wavef(c,-380,-150,760,60,t,'#5AB8F0',1)
    if k>1.6:
        text(c,'ENMASCARADA',0,20,'title',56,'#FF5C9A',maxw=760)
        wavef(c,-380,120,760,60,t,'#FF5C9A',1)
    c.restore()
    reel(c,230,1200,90,t,1); reel(c,850,1200,90,t,1)
    char(c,'maracuya',540,2180,1.3,'smug',m('MARACUYÁ'),t,(0,-.8))
    vig(c,170,'#020806')

def compare(c,u,d,t,m,L):
    k=lt(t,L); a=ease(k/1.2)
    c.drawRect(R(0,0,W,H),P(None,sh=rad(540,760,1100,['#1A3A2A','#020806'])))
    c.save(); c.translate(540,760)
    fo(c,skia.Path().addRoundRect(R(-470,-300,940,600),30,30),'#04140A',8)
    wavef(c,-400,-90+90*a,800,80,t,'#5AB8F0',1); wavef(c,-400,90-90*a,800,80,t,'#FF5C9A',1)
    c.restore()
    if k>1.2:
        b=back((k-1.2)/.4); c.save(); c.translate(540,1250); c.scale(b,b)
        fo(c,skia.Path().addRoundRect(R(-380,-80,760,150),40,40),'#C4123F',9); text(c,'¡IDÉNTICAS!',0,30,'title',100,'#FFFFFF',maxw=700); c.restore()
    vig(c,170,'#020806')

def evil(c,u,d,t,m,L):
    k=lt(t,L)
    close_bg(c,t,'#2A5A3A','#020A06')
    c.save(); cam(c,540,720,1.0+.05*k)
    char(c,'maracuya',540,1540,1.95,'evil' if k<2.6 else 'laugh',m('MARACUYÁ'),t,(0,0),hands=((-230,-200),(230,-360)),front=lambda c,hl,hr:maskobj(c,hr[0]-10,hr[1]-80,.6,12) if k>1.0 else None)
    c.restore()
    glow(c,540,1500,700,60,'#5AFF8A'); vig(c,210,'#020A06')

def end(c,u,d,t,m,L):
    c.save(); cam(c,540,1050,1.0+.03*u); contest_bg(c,0); spot(c,540,40)
    char(c,'mora',300,1640,.9,'worried',0,t,(.6,-.4),front=MASK)
    char(c,'maracuya',790,1640,.92,'evil',0,t,(-.6,-.2))
    c.restore(); c.drawRect(R(0,0,W,H),P(C('#0A0A20',110)))
    vig(c,200,'#02030F')
    k=back(u/.4); c.save(); c.translate(540,330); c.scale(k,k); text(c,'¿QUÉ HARÁ',0,0,'title',100,'#FFFFFF','#1A0614',24,maxw=980); text(c,'MARACUYÁ?',0,130,'title',126,'#FFD23C','#1A0614',30,maxw=980); c.restore()
    w=u-1.5
    if w>0:
        k=back(w/.4)*(1+.03*sin(t*6)); c.save(); c.translate(540,1395); c.scale(k,k); fo(c,skia.Path().addRoundRect(R(-440,-78,880,156),78,78),P(None,sh=lin(0,-78,0,78,['#B86AE6','#6A2C9A'])),10,C('#FFFFFF')); text(c,'Comenta ANTIFAZ',0,32,'title',96,'#FFFFFF','#2A0A40',12,maxw=800); c.restore()
        text(c,'para el CAPÍTULO 4',540,1555,'title',78,'#FFE9A8','#1A0614',20)

S=dict(hook=hook,tease=tease,title=title,room=room,roomM=roomM,roomT=roomT,poster=poster_sc,roomM2=roomM2,roomT2=roomT2,mask=mask_sc,maskM=maskM,
       line=line,lineT=lineT,judges=judges,judgesM=judgesM,stageM=stageM,singing=singing,crowd=crowd,giannaJ=giannaJ,golden=golden,maracJ=maracJ,
       backstage=backstage,backG=backG,backM=backM,backG2=backG2,office=office_sc,tapeplay=tapeplay,compare=compare,evil=evil,end=end)
