# Escenas de La Voz Robada - Capítulo 4: La trampa. Reutiliza todo lo de vr03 (que trae vr02 y vr01).
# Nuevos: camerino (dress_bg), taza de té (teacup), maletín de monedas (case), frasco de ají (ajijar), guante (glove), gotas.
from base import *
import importlib.util, os
_d=os.path.dirname(os.path.abspath(__file__))
def _load(n,p):
    sp=importlib.util.spec_from_file_location(n,os.path.join(_d,'..',p,'scenes.py')); m=importlib.util.module_from_spec(sp); sp.loader.exec_module(m); return m
v3=_load('vr03_scenes','vr03')
globals().update({k:v for k,v in vars(v3).items() if not k.startswith('__') and k not in('S',)})

# ---------- utilería ----------
def teacup(c,x,y,s=1,t=0,steam=1,red=0):
    c.save(); c.translate(x,y); c.scale(s,s)
    fo(c,oval(0,52,105,22),'#F2F2F8',5)
    q=skia.Path(); q.moveTo(-80,-30); q.lineTo(80,-30); q.cubicTo(80,30,50,55,0,55); q.cubicTo(-50,55,-80,30,-80,-30); q.close()
    fo(c,q,P(None,sh=lin(-80,0,80,0,['#FFFFFF','#E6D8F0'])),5)
    c.drawPath(path2([(78,-14),(125,0),(72,30)]),P(OUT,sw=14)); c.drawPath(path2([(78,-14),(125,0),(72,30)]),P('#FFFFFF',sw=7))
    fo(c,oval(0,-30,78,14),'#D9A040' if not red else '#C4321A',4)
    for i in range(3): ell(c,-40+i*40,-6,9,9,P('#B86AE6'))
    if steam:
        for i in range(3):
            u=(t*.6+i/3)%1; a=int(150*(1-u))
            c.drawPath(path2([(-30+i*30,-50-u*120),(-10+i*30+20*sin(t*3+i),-90-u*120),(-30+i*30,-130-u*120)]),P(C('#FFFFFF',a),sw=8))
    c.restore()
def case(c,x,y,s=1,open_=1,t=0):
    c.save(); c.translate(x,y); c.scale(s,s)
    if open_:
        fo(c,poly([(-230,-20),(230,-20),(200,-230),(-200,-230)]),'#2A1A10',7)
        fo(c,poly([(-210,-35),(210,-35),(185,-210),(-185,-210)]),'#7A1E34',4)
    fo(c,skia.Path().addRoundRect(R(-240,-20,480,200),18,18),P(None,sh=lin(0,-20,0,180,['#4A2A18','#2A140A'])),7)
    fo(c,skia.Path().addRoundRect(R(-60,-50,120,40),12,12),'#C9A400',5)
    if open_:
        r=random.Random(2)
        for i in range(26):
            cx=-180+(i%9)*45+r.uniform(-8,8); cy=-10-(i//9)*26+r.uniform(-6,6)
            ell(c,cx,cy,24,14,P(OUT)); ell(c,cx,cy-2,20,11,P('#FFD23C'))
        for i in range(5): star(c,-160+i*80,-90+20*sin(t*4+i),14+5*sin(t*5+i),C('#FFF6C0',int(160+90*sin(t*6+i))))
    c.restore()
def ajijar(c,x,y,s=1,rot=0):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s)
    fo(c,skia.Path().addRoundRect(R(-55,-110,110,180),26,26),P(None,sh=lin(-55,0,55,0,['#FF4A2A','#A0120A'])),6)
    fo(c,skia.Path().addRoundRect(R(-38,-150,76,46),10,10),'#1A1A1A',5)
    fo(c,skia.Path().addRoundRect(R(-48,-55,96,70),8,8),'#FFF3D0',4)
    text(c,'AJÍ',0,-4,'title',40,'#C4123F',maxw=86)
    q=skia.Path(); q.moveTo(-14,48); q.cubicTo(-30,20,-8,10,6,14); q.cubicTo(20,18,24,40,-14,48); c.drawPath(q,P('#FFE27A'))
    c.restore()
def glove(c,x,y,s=1,rot=0):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s)
    fo(c,skia.Path().addRoundRect(R(-260,-45,220,90),20,20),'#2A1030',6)
    fo(c,skia.Path().addRoundRect(R(-60,-55,30,110),12,12),'#F2F2F2',5)
    fo(c,smooth([(-40,-50),(40,-60),(80,-40),(90,0),(70,45),(-40,50)]),'#FFFFFF',6)
    for i in range(3): fo(c,skia.Path().addRoundRect(R(60,-52+i*30,70,26),13,13),'#FFFFFF',5)
    fo(c,skia.Path().addRoundRect(R(10,-82,26,60),13,13),'#FFFFFF',5)
    c.restore()
def drop(c,x,y,s=1):
    q=skia.Path(); q.moveTo(x,y-26*s); q.cubicTo(x+18*s,y,x+16*s,y+18*s,x,y+18*s); q.cubicTo(x-16*s,y+18*s,x-18*s,y,x,y-26*s)
    fo(c,q,'#E8201A',4)
def fire(c,t,x,y,s=1):
    for i in range(5):
        u=(t*1.4+i/5)%1; a=int(220*(1-u)); xx=x+(i-2)*30*s+12*sin(t*9+i); yy=y-u*160*s
        q=skia.Path(); q.moveTo(xx,yy-36*s); q.cubicTo(xx+22*s,yy,xx+16*s,yy+24*s,xx,yy+24*s); q.cubicTo(xx-16*s,yy+24*s,xx-22*s,yy,xx,yy-36*s)
        c.drawPath(q,P(C('#FF7A1A' if i%2 else '#FFD23C',a)))
def tocador(c):
    fo(c,skia.Path().addRect(R(140,1150,800,60)),'#8A5A3A',7)
    fo(c,skia.Path().addRect(R(170,1210,740,140)),'#6B4A2A',7)
    for x in(200,860): fo(c,skia.Path().addRect(R(x,1210,24,280)),'#5A3A1A',5)
@cached
def dress_bg(c,_=0):
    c.drawRect(R(-100,-100,W+200,H+200),P(None,sh=lin(0,0,0,1300,['#6A2C5A','#3A1430'])))
    for i in range(14): c.drawLine(-100+i*95,-100,-100+i*95,1300,P(C('#7A3A6A',110),sw=20))
    fo(c,skia.Path().addRoundRect(R(290,500,500,560),30,30),'#C9A400',8)
    c.drawRect(R(320,530,440,500),P(None,sh=lin(320,530,760,1030,['#B8D8F0','#5A7A9A'])))
    c.drawLine(380,600,480,560,P(C('#FFFFFF',120),sw=14)); c.drawLine(400,660,520,600,P(C('#FFFFFF',90),sw=10))
    for i in range(6):
        for sd in(-1,1): ell(c,540+sd*270,540+i*95,20,20,P('#FFF6C0')); ell(c,540+sd*270,540+i*95,34,34,P(C('#FFF6C0',70),blur=10))
    fo(c,skia.Path().addRect(R(-100,440,180,820)),'#4A1A3A',7)        # puerta
    ell(c,50,880,12,12,P('#FFD23C'))
    star(c,-10,560,40,'#FFD23C')
    c.drawRect(R(-100,1300,W+200,800),P(None,sh=lin(0,1300,0,1900,['#5A3A3A','#2A1414'])))
def dressroom(c): dress_bg(c,0); tocador(c)
def semi_banner(c):
    fo(c,skia.Path().addRoundRect(R(330,750,420,80),20,20),'#C4123F',6); text(c,'SEMIFINAL',540,808,'title',52,'#FFFFFF',maxw=380)
def boo(c,t,k,n=6):
    for i in range(n):
        u=(k*.7+i/n)%1; x=120+(i*173)%840; y=1650-u*400; a=int(230*(1-u))
        text(c,'¡BUU!',x,y,'title',54,C('#FF5C5C',a),C('#1A0614',a),10)

# ---------- escenas ----------
def hook(c,u,d,t,m,L):
    k=lt(t,L); sh=8*sin(t*40)*max(0,1-k/.6)
    c.save(); cam(c,540,1000,1.25+.05*k,sh,0); contest_bg(c,0); semi_banner(c); spot(c,540,60)
    char(c,'mora',540,1500,.85,'cry',0,t,(0,.2),hands=((-120,-330),(120,-330)),front=MASK)
    c.restore(); boo(c,t,k,5)
    c.save(); c.translate(870,1500); c.scale(.62,.62); char(c,'maracuya',0,0,1,'laugh',m('MARACUYÁ'),t,(-.7,-.3),hands=((-230,-200),(230,-360))); c.restore()
    vig(c,190,'#05000F')

def tease(c,u,d,t,m,L):
    k=lt(t,L)
    close_bg(c,t,'#5A1A1A','#0A0204')
    c.save(); cam(c,540,820,1.0+.04*k)
    teacup(c,540,900,2.4,t,1,1)
    c.restore()
    if k>1.2:
        for i in range(3): drop(c,520+i*20,420+((k-1.2)*500+i*120)%380,2.2)
    vig(c,200,'#0A0204')

def title(c,u,d,t,m,L):
    c.save(); cam(c,540,820,1.1); dressroom(c); c.restore(); c.drawRect(R(0,0,W,H),P(C('#0B0620',130)))
    a=back(u/.45); b=back((u-.15)/.45)
    char(c,'maracuya',860+500*(1-a),1390,.95,'evil',0,t,(-.7,0),hands=((-230,-150),(230,-330)),front=lambda c,hl,hr:ajijar(c,hr[0],hr[1]-40,.9,10))
    char(c,'tomate',225-500*(1-a),1400,.9,'worried',0,t,(.7,0),variant='audif')
    char(c,'mora',545,1450,1.2,'sad',0,t,(0,.2),hands=((-200,-150),(200,-420)),front=MASKMIC)
    bigt(c,400,max(.01,b))
    k=ease((u-.9)/.3)
    if k>0:
        c.save(); c.translate(540,680); c.scale(k,k); fo(c,skia.Path().addRoundRect(R(-420,-52,840,104),52,52),'#6A2C9A',8,C('#FFE9A8')); text(c,'CAP. 4: LA TRAMPA',0,24,'title',64,maxw=770); c.restore()

def market_sc(c,u,d,t,m,L):
    k=lt(t,L); a=ease((k-2.2)/1.8)
    ground(c); c.save(); cam(c,540,1000,1.0+.02*k); market_bg(c,0)
    char(c,'mora',330,1640,.78,'happy' if k<2.6 else 'worried',0,t,(.6 if k>2.4 else -.3,-.2),hands=ukehands(t,0),front=UKE(t,0))
    if k>2.2: limo2(c,1600-700*a,1760,1.0)
    c.restore(); vig(c,130,'#1A0A04')

def offerM(c,u,d,t,m,L):
    k=lt(t,L)
    c.save(); cam(c,620,1300,1.45+.03*k); market_bg(c,0)
    limo2(c,980,1760,.9)
    char(c,'mora',410,1640,.8,'shock' if k<2 else 'worried',0,t,(.8,-.1),hands=ukehands(t,0),front=UKE(t,0))
    char(c,'maracuya',760,1640,.86,'smug',m('MARACUYÁ'),t,(-.8,-.1),hands=((-240,-300),(230,-150)))
    c.restore(); vig(c,150,'#1A0A04')

def moraS(c,u,d,t,m,L):
    k=lt(t,L)
    close_bg(c,t,'#5A3A8A','#14082A')
    c.save(); cam(c,540,720,1.0+.04*k)
    char(c,'mora',540,1540,1.95,'angry',m('MORA'),t,(.3,-.1),hands=((-200,-150),(230,-200)))
    c.restore(); vig(c,200,'#05000F')

def case_sc(c,u,d,t,m,L):
    k=lt(t,L); a=ease(k/.8)
    c.drawRect(R(0,0,W,H),P(None,sh=rad(540,900,1100,['#6A4A1A','#140A02'])))
    glow(c,540,900,700,int(90*a),'#FFD23C')
    c.save(); c.translate(540,1000); c.scale(1.6+.08*k/3,1.6+.08*k/3); case(c,0,0,1,1 if k>.5 else 0,t); c.restore()
    if k>.5:
        for i in range(8): coin(c,540+330*cos(i*.8+t),850+200*sin(i*1.3+t*1.2),1.3)
    vig(c,170,'#140A02')

def offerM2(c,u,d,t,m,L):
    k=lt(t,L)
    close_bg(c,t,'#4A1A5A','#0A0410')
    c.save(); cam(c,540,720,1.0+.04*k)
    char(c,'maracuya',540,1540,1.95,'smug' if k<2 else 'evil',m('MARACUYÁ'),t,(.2,-.1),hands=((-240,-200),(240,-200)))
    c.restore()
    for i in range(6): coin(c,540+420*cos(i*1.05+t*.8),760+320*sin(i*1.05+t*.8),1.6)
    vig(c,200,'#05000F')

def moraS2(c,u,d,t,m,L):
    k=lt(t,L)
    c.save(); cam(c,560,1300,1.45+.03*k); market_bg(c,0)
    char(c,'mora',400,1640,.82,'shock' if k<2.2 else 'sad',m('MORA'),t,(.8,-.1),hands=ukehands(t,0),front=UKE(t,0))
    char(c,'maracuya',760,1640,.86,'smug',0,t,(-.8,0),hands=((-240,-150),(230,-150)))
    case(c,760,1660,.45,1,t)
    c.restore(); vig(c,150,'#1A0A04')

def refuse(c,u,d,t,m,L):
    k=lt(t,L)
    close_bg(c,t,'#FF8AC8','#6A2C9A')
    c.save(); cam(c,540,720,1.0+.05*k)
    char(c,'mora',540,1540,1.95,'angry' if k<2.5 else 'happy',m('MORA'),t,(0,0),hands=((-300,-470),(230,-200)))
    c.restore(); sparkles(c,t,540,700,560,10); vig(c,160,'#2A0A3A')

def offerM3(c,u,d,t,m,L):
    k=lt(t,L); a=ease((k-1.8)/1.0)
    c.save(); cam(c,620,1300,1.45+.03*k); market_bg(c,0)
    limo2(c,980,1760,.9)
    char(c,'mora',410,1640,.8,'angry',0,t,(.8,-.1),hands=ukehands(t,0),front=UKE(t,0))
    char(c,'maracuya',760+260*a,1640,.86,'evil',m('MARACUYÁ'),t,(-.8,-.1),walk=1 if 0<a<1 else 0,hands=((-240,-150),(230,-150)))
    c.restore(); vig(c,170,'#1A0A04')

def dressing(c,u,d,t,m,L):
    k=lt(t,L)
    c.save(); cam(c,540,1050,1.0+.03*k); dressroom(c)
    teacup(c,700,1120,.8,t)
    char(c,'mora',330,1700,.8,'happy',0,t,(.6,-.2),front=MASK)
    char(c,'tomate',760,1700,.84,'happy',0,t,(-.6,0),variant='audif',hands=((-200,-330),(200,-150)))
    c.restore(); vig(c,170,'#14040F')

def dressT(c,u,d,t,m,L):
    k=lt(t,L); a=ease((k-2.8)/1.0)
    c.save(); cam(c,600,1150,1.4+.03*k); dressroom(c)
    teacup(c,600,1120,.8,t)
    char(c,'tomate',760+500*a,1700,.86,'happy',m('TOMÁS'),t,(-.8,0),walk=1 if 0<a<1 else 0,variant='audif',hands=((-200,-330),(230,-150)))
    c.restore(); vig(c,170,'#14040F')

def sneak(c,u,d,t,m,L):
    k=lt(t,L); a=ease(k/1.6)
    c.save(); cam(c,540,1050,1.0+.03*k); dressroom(c)
    teacup(c,640,1120,.8,t)
    c.restore()
    c.drawRect(R(0,0,W,H),P(C('#05020F',140)))
    c.drawPath(poly([(0,400),(int(240*a),300),(int(240*a),1700),(0,1600)]),P(C('#FFF6C0',int(70*a))))
    if k>1.0:
        b=ease((k-1.0)/1.2); glove(c,-120+380*b,1000,1.5,0)
    vig(c,200,'#05020F')

def drops(c,u,d,t,m,L):
    k=lt(t,L)
    c.drawRect(R(0,0,W,H),P(None,sh=rad(540,1000,1100,['#3A1A2A','#05020A'])))
    teacup(c,540,1120,2.4,t,1,k>1.5)
    c.save(); c.translate(560,460); c.rotate(160); ajijar(c,0,0,1.6); c.restore()
    glove(c,860,500,1.2,200)
    for i in range(3):
        y=610+((k*2.2-i*.45)%1.4)*400
        if k*2.2>i*.45 and y<1020: drop(c,560,y,2)
    vig(c,190,'#05020A')

def drink(c,u,d,t,m,L):
    k=lt(t,L)
    close_bg(c,t,'#B86AE6','#2A0A40')
    c.save(); cam(c,540,720,1.0+.04*k)
    sip=1 if k<1.6 else 0
    char(c,'mora',540,1540,1.95,'happy' if sip else 'shock',0,t,(0,-.3) if sip else (0,0),hands=((-200,-150),(60,-300)) if sip else ((-200,-150),(230,-200)),
         front=(lambda c,hl,hr:teacup(c,hr[0],hr[1]-60,1.1,t,0,1)) if sip else MASK)
    c.restore()
    if not sip: fire(c,t,540,820,2)
    vig(c,180,'#05000A')

def announce(c,u,d,t,m,L):
    k=lt(t,L)
    c.save(); cam(c,540,1380,1.25); seatbg(c)
    char(c,'granada',350,1640,.95,'happy',m('GIANNA'),t,(.2,.2),hands=((-230,-420),(200,-150)),front=lambda c,hl,hr:mic(c,hl[0],hl[1]-20,1.1,15))
    char(c,'maracuya',740,1640,.95,'evil',0,t,(-.6,0),hands=((-230,-150),(200,-150)))
    desk(c,1480)
    c.restore(); confetti(c,t,L['t0'],40,0); vig(c,170,'#05000F')

def fail(c,u,d,t,m,L):
    k=lt(t,L)
    close_bg(c,t,'#5A3A8A','#14082A')
    spot(c,540,30)
    c.save(); cam(c,540,760,1.0+.04*k,4*sin(t*30)*(k>1),0)
    char(c,'mora',540,1560,1.55,'happy' if k<.8 else 'shock',m('MORA'),t,(0,-.2),hands=((-200,-150),(200,-420)) if k<1.2 else ((-200,-150),(60,-300)),front=MASKMIC if k<1.2 else MASK)
    c.restore()
    if k>.8: fire(c,t,540,1000,1.5)
    vig(c,160,'#05000F')

def failC(c,u,d,t,m,L):
    k=lt(t,L)
    c.save(); cam(c,540,1100,1.0); contest_bg(c,0); semi_banner(c); spot(c,540,50)
    char(c,'mora',540,1440,.7,'cry',0,t,(0,.1),hands=((-120,-330),(120,-330)),front=MASK)
    c.restore()
    audience(c,1640,t,1.15,0); audience(c,1820,t+.4,1.35,0)
    for i in range(4): text(c,'?',150+i*260,1520-30*sin(t*3+i),'title',90,C('#FFFFFF',170))
    vig(c,170,'#05000F')

def booM(c,u,d,t,m,L):
    k=lt(t,L)
    close_bg(c,t,'#2A5A3A','#020A06')
    c.save(); cam(c,540,720,1.0+.05*k)
    char(c,'maracuya',540,1540,1.95,'laugh' if k<1.4 else 'evil',m('MARACUYÁ'),t,(0,0),hands=((-260,-480),(230,-200)))
    c.restore(); vig(c,200,'#020A06')

def booG(c,u,d,t,m,L):
    k=lt(t,L)
    close_bg(c,t,'#FFD27A','#7A3A10')
    c.save(); cam(c,540,720,1.0+.04*k)
    char(c,'granada',540,1540,1.95,'worried',m('GIANNA'),t,(-.4,0),hands=((-300,-470),(230,-150)))
    c.restore(); vig(c,190,'#1A0A04')

def run(c,u,d,t,m,L):
    k=lt(t,L); a=ease(k/3.2)
    c.save(); cam(c,540,1100,1.0); contest_bg(c,0); semi_banner(c)
    char(c,'mora',540-720*a,1440,.7,'cry',0,t,(-1,0),walk=1,flip=-1,front=MASK)
    c.restore()
    audience(c,1640,t,1.15,1); audience(c,1820,t+.4,1.35,1); boo(c,t,k,7)
    vig(c,170,'#05000F')

def cup(c,u,d,t,m,L):
    k=lt(t,L)
    c.save(); cam(c,560,1150,1.4+.03*k); dressroom(c)
    char(c,'mora',330,1700,.8,'cry',0,t,(.6,0),hands=((-120,-330),(120,-330)),front=MASK)
    char(c,'tomate',740,1700,.86,'shock' if k<1 else 'angry',m('TOMÁS'),t,(-.4,-.2),variant='audif',hands=((-200,-150),(80,-330)),front=lambda c,hl,hr:teacup(c,hr[0],hr[1]-50,.6,t,0,1))
    c.restore()
    if k>.9: fire(c,t,700,880,1.2)
    vig(c,170,'#14040F')

def jar(c,u,d,t,m,L):
    k=lt(t,L); a=back((k-1.6)/.5)
    c.drawRect(R(0,0,W,H),P(None,sh=rad(540,900,1100,['#4A2A1A','#0A0402'])))
    c.save(); cam(c,540,1150,1.6); tocador(c); c.restore()
    c.drawRect(R(0,1250,W,700),P(C('#000000',120)))
    if k>1.6:
        glow(c,540,1000,600,80,'#FF4A2A')
        c.save(); c.translate(540,1000); c.scale(max(.01,a)*2.4,max(.01,a)*2.4); c.rotate(5*sin(t*2)); ajijar(c,0,0,1); c.restore()
    vig(c,170,'#0A0402')

def jarT(c,u,d,t,m,L):
    k=lt(t,L)
    close_bg(c,t,'#E8704A','#4A0A0A')
    c.save(); cam(c,540,720,1.0+.04*k)
    char(c,'tomate',540,1540,1.95,'angry',m('TOMÁS'),t,(0,0),variant='audif',hands=((-200,-150),(210,-330)),front=lambda c,hl,hr:ajijar(c,hr[0]-20,hr[1]-70,.85,-10))
    c.restore(); vig(c,200,'#05000A')

def whisper(c,u,d,t,m,L):
    k=lt(t,L)
    close_bg(c,t,'#3A4A6A','#0A0E1A')
    c.save(); cam(c,540,720,1.0+.04*k)
    char(c,'mora',540,1540,1.95,'cry',m('MORA'),t,(.3,0),hands=((-120,-330),(120,-330)),front=MASK)
    c.restore(); vig(c,200,'#02030F')

def evil_sc(c,u,d,t,m,L):
    k=lt(t,L)
    c.save(); cam(c,820,1050,1.15+.04*k); office_bg(c,1)
    machine(c,900,1250,1.0,t,1)
    char(c,'maracuya',560,1520,.92,'evil' if k<3 else 'laugh',m('MARACUYÁ'),t,(1,-.3),hands=((-200,-150),(250,-450)),front=lambda c,hl,hr:maskobj(c,hr[0]-10,hr[1]-80,.45,12))
    c.restore()
    dark(c,800,900,700,150); glow(c,880,700,500,50,'#5AFF8A')

def knock(c,u,d,t,m,L):
    k=lt(t,L)
    c.save(); cam(c,420,1050,1.25+.03*k,(6*sin(t*50) if (k%1.2)<.15 and k>.3 else 0),0); dressroom(c)
    char(c,'mora',290,1700,.8,'shock',0,t,(-1,0),front=MASK)
    char(c,'tomate',650,1700,.84,'shock',0,t,(-1,0),variant='audif')
    c.restore()
    if k>.3:
        for i in range(3): text(c,'¡TOC!',200+i*40,700+i*110,'title',70,C('#FFE9A8',int(220*(1-((k-.3)%1.2)/1.2))),C('#1A0614',200),12)
    vig(c,180,'#05000F')

def end(c,u,d,t,m,L):
    c.save(); cam(c,540,1050,1.0+.03*u); dressroom(c)
    char(c,'mora',300,1640,.9,'cry',0,t,(.6,-.4),front=MASK)
    char(c,'maracuya',790,1640,.92,'evil',0,t,(-.6,-.2),hands=((-230,-150),(230,-330)),front=lambda c,hl,hr:ajijar(c,hr[0],hr[1]-40,.9,10))
    c.restore(); c.drawRect(R(0,0,W,H),P(C('#0A0A20',110)))
    vig(c,200,'#02030F')
    k=back(u/.4); c.save(); c.translate(540,330); c.scale(k,k); text(c,'¿RECUPERARÁ',0,0,'title',100,'#FFFFFF','#1A0614',24,maxw=980); text(c,'SU VOZ?',0,130,'title',126,'#FFD23C','#1A0614',30,maxw=980); c.restore()
    w=u-1.5
    if w>0:
        k=back(w/.4)*(1+.03*sin(t*6)); c.save(); c.translate(540,1395); c.scale(k,k); fo(c,skia.Path().addRoundRect(R(-440,-78,880,156),78,78),P(None,sh=lin(0,-78,0,78,['#FF5C3A','#A0120A'])),10,C('#FFFFFF')); text(c,'Comenta AJÍ',0,32,'title',100,'#FFFFFF','#2A0A40',12,maxw=800); c.restore()
        text(c,'para el CAPÍTULO 5',540,1555,'title',78,'#FFE9A8','#1A0614',20)

S=dict(hook=hook,tease=tease,title=title,market=market_sc,offerM=offerM,moraS=moraS,case=case_sc,offerM2=offerM2,moraS2=moraS2,refuse=refuse,offerM3=offerM3,
       dressing=dressing,dressT=dressT,sneak=sneak,drops=drops,drink=drink,announce=announce,fail=fail,failC=failC,booM=booM,booG=booG,run=run,
       cup=cup,jar=jar,jarT=jarT,whisper=whisper,evil=evil_sc,knock=knock,end=end)
