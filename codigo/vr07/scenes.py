# Escenas de La Voz Robada - Capítulo 7: El gran final. Reutiliza todo lo de vr06 (que trae vr05 ... vr01).
# Nuevos: trofeo (trophy), escoba (broom), taquilla de boletos (ticketbooth), sello ANULADO (annul_stamp),
# corazones (heart/hearts), letrero de la cinta del mercado (tapeT), escena FIN con frutas para elegir.
from base import *
import importlib.util, os
_d=os.path.dirname(os.path.abspath(__file__))
def _load(n,p):
    sp=importlib.util.spec_from_file_location(n,os.path.join(_d,'..',p,'scenes.py')); m=importlib.util.module_from_spec(sp); sp.loader.exec_module(m); return m
v6=_load('vr06_scenes','vr06')
globals().update({k:v for k,v in vars(v6).items() if not k.startswith('__') and k not in('S',)})

# ---------- utilería ----------
def heart(c,x,y,s,col='#FF3B6B'):
    q=skia.Path(); q.moveTo(x,y+30*s); q.cubicTo(x-60*s,y-10*s,x-30*s,y-55*s,x,y-25*s); q.cubicTo(x+30*s,y-55*s,x+60*s,y-10*s,x,y+30*s); q.close()
    c.drawPath(q,P(col)); c.drawPath(q,P(OUT,sw=4*s))
def hearts(c,t,n=6,x0=540,y0=1000):
    for i in range(n):
        y=(t*90+i*170)%900; heart(c,x0-250+(i*97)%500+30*sin(t*2+i),y0-y,1+.3*(i%2),C('#FF3B6B',int(230*(1-y/900))))
def trophy(c,x,y,s=1,t=0):
    c.save(); c.translate(x,y); c.scale(s,s)
    c.drawRect(R(-160,-260,320,320),P(C('#FFE27A',60),blur=30))
    fo(c,skia.Path().addRoundRect(R(-90,80,180,50),8,8),'#6A3A10',5)
    fo(c,skia.Path().addRect(R(-24,10,48,72)),'#E0A010',5)
    q=skia.Path(); q.moveTo(-120,-200); q.lineTo(120,-200); q.cubicTo(120,-40,60,20,0,20); q.cubicTo(-60,20,-120,-40,-120,-200); q.close()
    fo(c,q,P(None,sh=lin(-120,0,120,0,['#FFE27A','#E0A010','#FFF3B0'])),6)
    for sd in(-1,1): c.drawArc(skia.Rect(sd*120-50,-180,sd*120+50,-90),0,360,False,P(OUT,sw=16)); c.drawArc(skia.Rect(sd*120-50,-180,sd*120+50,-90),0,360,False,P('#E0A010',sw=9))
    star(c,0,-110,40,'#FFFFFF',t*30)
    c.restore()
def broom(c,x,y,s=1,rot=0):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s)
    c.drawLine(0,-320,0,120,P(OUT,sw=22)); c.drawLine(0,-320,0,120,P('#B07A3A',sw=13))
    fo(c,poly([(-30,110),(30,110),(90,260),(-90,260)]),'#E8C450',6)
    for i in range(7): c.drawLine(-70+i*23,170,-80+i*27,255,P('#B08A20',sw=4))
    fo(c,skia.Path().addRect(R(-34,100,68,26)),'#C4123F',4)
    c.restore()
def ticketbooth(c,x,y,s=1):
    c.save(); c.translate(x,y); c.scale(s,s)
    fo(c,skia.Path().addRect(R(-260,-300,520,420)),P(None,sh=lin(0,-300,0,120,['#C4123F','#7A0A20'])),8)
    fo(c,skia.Path().addRoundRect(R(-290,-400,580,120),20,20),'#FFD23C',8); text(c,'BOLETOS',0,-318,'title',78,'#8E0B2E',maxw=520)
    fo(c,skia.Path().addRect(R(-200,-250,400,220)),'#1A0A20',6)
    c.restore()
def ticket(c,x,y,s=1,rot=0):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s)
    fo(c,skia.Path().addRoundRect(R(-90,-45,180,90),10,10),'#FFE9A8',5); text(c,'BOLETO',0,14,'title',38,'#C4123F'); c.restore()
def annul_stamp(c,x,y,s=1,rot=-12):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s)
    fo(c,skia.Path().addRoundRect(R(-330,-80,660,160),18,18),C('#FFFFFF',0),14,C('#E0102A'))
    text(c,'ANULADO',0,40,'title',124,'#E0102A',maxw=600); c.restore()
def tangle(c,x,y,s=1,t=0):
    # cable enredado en los pies
    c.save(); c.translate(x,y); c.scale(s,s)
    for i in range(4):
        q=skia.Path(); q.moveTo(-260,20+i*8); q.cubicTo(-100,-80+i*20,100,110-i*25,260,-10+i*12)
        c.drawPath(q,P(OUT,sw=20)); c.drawPath(q,P('#22222E',sw=12))
    c.restore()
def stars_hit(c,t,x,y,r=120):
    for i in range(5):
        a=t*3+i*2*pi/5; star(c,x+r*cos(a),y+.4*r*sin(a),26,'#FFE24A',t*90)
def fruitpick(c,t,k,y=1010):
    cols=[('#FF8A2A','#C45A10'),('#E8343A','#9A1218'),('#8A4AC0','#4A1A72'),('#F5D230','#C49A10'),('#7AC04A','#3A7A1A')]
    for i,(a,b) in enumerate(cols):
        x=180+i*180; yy=y-abs(sin(t*4+i))*20
        c.save(); c.translate(x,yy); c.scale(k,k); ell(c,0,0,66,70,P(OUT)); ell(c,0,0,60,64,P(None,sh=rad(-15,-20,80,[a,b])))
        for sd in(-1,1): ell(c,sd*20,-8,9,12,P('#FFFFFF')); ell(c,sd*20,-6,5,7,P('#1A1206'))
        q=skia.Path(); q.moveTo(-18,22); q.quadTo(0,38,18,22); c.drawPath(q,P(OUT,sw=5))
        ell(c,0,-66,10,16,P('#4A8A1A')); c.restore()
GMIC=lambda c,hl,hr:mic(c,hl[0],hl[1]-20,1.1,15)
GH=((-230,-420),(200,-150))

# ---------- escenas ----------
def hook(c,u,d,t,m,L):
    k=lt(t,L)
    close_bg(c,t,'#FFD27A','#7A3A10'); spot(c,540,40)
    c.save(); cam(c,540,720,1.0+.05*k,0,0)
    char(c,'granada',540,1540,1.95,'sad' if k<2.2 else 'cry',m('GIANNA'),t,(0,-.1),hands=((-230,-470),(230,-150)),front=GMIC)
    c.restore(); onair(c,860,330,t,.9); vig(c,190,'#1A0A04')

def tease(c,u,d,t,m,L):
    k=lt(t,L)
    c.save(); cam(c,540,1050,1.0+.03*k); contest_bg(c,0); final_banner(c); spot(c,540,40)
    tvcam(c,150,1250,.8); tvcam(c,930,1250,.8,-1)
    c.restore()
    audience(c,1640,t,1.15,0); audience(c,1820,t+.4,1.35,0)
    onair(c,540,700,t,1.2); vig(c,160,'#05000F')

def title(c,u,d,t,m,L):
    c.save(); cam(c,540,1300,1.05); contest_bg(c,0); c.restore(); c.drawRect(R(0,0,W,H),P(C('#0B0620',140)))
    a=back(u/.45); b=back((u-.15)/.45)
    char(c,'granada',860+500*(1-a),1390,.95,'happy',0,t,(-.7,0))
    char(c,'tomate',225-500*(1-a),1400,.9,'smug',0,t,(.7,0),variant='audif')
    char(c,'mora',545,1450,1.2,'love',0,t,(0,.2),hands=((-260,-420),(260,-420)))
    bigt(c,400,max(.01,b))
    k=ease((u-.9)/.3)
    if k>0:
        c.save(); c.translate(540,680); c.scale(k,k); fo(c,skia.Path().addRoundRect(R(-420,-52,840,104),52,52),'#6A2C9A',8,C('#FFE9A8')); text(c,'CAP. 7: EL GRAN FINAL',0,24,'title',64,maxw=770); c.restore()

def confess(c,u,d,t,m,L):
    k=lt(t,L)
    c.save(); cam(c,540,1300,1.2+.05*k); seatbg(c)
    char(c,'granada',350,1550,.95,'sad',m('GIANNA'),t,(.2,-.2),hands=GH,front=GMIC)
    char(c,'maracuya',760,1640,.95,'shock',0,t,(-.8,-.3),hands=((-230,-150),(240,-480)),front=lambda c,hl,hr:regdoc(c,hr[0]+20,hr[1]-140,.3,8))
    desk(c,1480)
    c.restore(); spot(c,350,50)
    if k>1.5: machine(c,540,560,.55,t,1)
    vig(c,170,'#05000F')

def maracL(c,u,d,t,m,L):
    k=lt(t,L)
    c.save(); cam(c,700,1180,1.45+.03*k,5*sin(t*35)*(k<.5),0); seatbg(c)
    char(c,'granada',350,1560,.95,'sad',0,t,(.6,.3),hands=GH,front=GMIC)
    char(c,'maracuya',740,1640,.95,'angry',m('MARACUYÁ'),t,(-.4,-.3),hands=((-230,-480),(240,-480)))
    desk(c,1480)
    c.restore(); vig(c,170,'#05000F')

def giannaS(c,u,d,t,m,L):
    k=lt(t,L)
    close_bg(c,t,'#FFD27A','#7A3A10')
    c.save(); cam(c,540,720,1.0+.05*k)
    char(c,'granada',540,1540,1.95,'angry' if k<2 else 'happy',m('GIANNA'),t,(0,-.1),hands=((-230,-470),(230,-150)),front=GMIC)
    c.restore()
    if k>1.0:
        a=ease((k-1)/1.2); cage(c,140,330,940,1700,1-a)
    vig(c,190,'#1A0A04')

def tomasR(c,u,d,t,m,L):
    k=lt(t,L); a=back((k-.4)/.5)
    c.save(); cam(c,560,1500,1.0+.02*k); booth_bg(c,0)
    console(c,720,1650,.72,t,1)
    char(c,'tomate',260,1800,.88,'smug',m('TOMÁS'),t,(.3,.1),variant='audif',hands=((-200,-150),(230,-380)),front=(lambda c,hl,hr:recorder(c,hr[0],hr[1]-40,1.1*max(.4,min(1,a)),1,t)))
    c.restore()
    if k>.4: glow(c,420,900,300,int(60*min(1,a)),'#FF2A2A')
    vig(c,180,'#02030F')

def plug(c,u,d,t,m,L):
    k=lt(t,L); a=ease(k/1.4); on=k>3.0
    c.drawRect(R(0,0,W,H),P(None,sh=rad(540,900,1100,['#2A2A40','#08080F'])))
    speaker(c,240,520,1.3,t,on,'#FFD23C'); speaker(c,840,520,1.3,t,on,'#FFD23C')
    q=skia.Path(); q.moveTo(540,1300); q.cubicTo(540,1000,240,950,240,700); c.drawPath(q,P(OUT,sw=20)); c.drawPath(q,P('#22222E',sw=12))
    recorder(c,540,1300+300*(1-a),2.4,1,t)
    if k>2.4:
        b=back((k-2.4)/.4); c.save(); c.translate(540,1000); c.scale(b,b); fo(c,skia.Path().addRoundRect(R(-150,-55,300,110),55,55),'#E8343A',6); text(c,'PLAY',0,20,'title',60,'#FFFFFF'); c.restore()
    vig(c,170,'#05000F')

def flashM(c,u,d,t,m,L):
    k=lt(t,L)
    ground(c); c.save(); cam(c,540,1000,1.0+.02*k); market_bg(c,0)
    hatc(c,330,1720,.9,2)
    char(c,'mora',540,1650,.85,'love',0,t,(0,-.2),hands=ukehands(t),front=UKE(t))
    char(c,'tomate',880,1660,.75,'love',0,t,(-.8,0),hands=((-200,-150),(230,-380)),front=(lambda c,hl,hr:recorder(c,hr[0],hr[1]-40,.9,1,t)))
    c.restore(); musicnotes(c,t,540,1000,5); sepia5(c,.8)
    fo(c,skia.Path().addRoundRect(R(240,270,600,100),20,20),C('#1A0A04',170),0)
    text(c,'GRABACIÓN: EL MERCADO',540,340,'title',54,'#FFF3D0','#3A1A0A',12,maxw=560)

def tapeT(c,u,d,t,m,L):
    k=lt(t,L)
    c.save(); cam(c,540,1400,1.25+.02*k); contest_bg(c,0); spot(c,300,50)
    char(c,'tomate',300,1560,.85,'smug',m('TOMÁS'),t,(.6,0),variant='audif',hands=((-200,-150),(230,-420)),front=(lambda c,hl,hr:recorder(c,hr[0],hr[1]-40,.9,1,t)))
    char(c,'mora',760,1580,.8,'happy',0,t,(-.7,0))
    c.restore()
    a=back((k-.8)/.4)
    if a>0: c.save(); c.translate(540,390); c.scale(a,a); tape(c,0,0,1.1,'MORA - MERCADO',-4,1); c.restore()
    vig(c,170,'#05000F')

def maracP(c,u,d,t,m,L):
    k=lt(t,L)
    close_bg(c,t,'#5A2A6A','#14041A')
    c.save(); cam(c,540,720,1.0+.04*k)
    char(c,'maracuya',540,1540,1.95,'angry' if k<1.6 else 'smug',m('MARACUYÁ'),t,(0,.1),hands=((-230,-200),(240,-470)))
    c.restore(); vig(c,190,'#05000F')

def tomasR2(c,u,d,t,m,L):
    k=lt(t,L)
    close_bg(c,t,'#E8704A','#4A0A0A')
    c.save(); cam(c,540,720,1.0+.05*k)
    char(c,'tomate',540,1540,1.95,'smug',m('TOMÁS'),t,(0,-.1),variant='audif',hands=((-200,-150),(240,-470)),front=(lambda c,hl,hr:recorder(c,hr[0],hr[1]-40,1.6,1,t)))
    c.restore(); vig(c,200,'#05000A')

def playM(c,u,d,t,m,L):
    k=lt(t,L)
    # recuerdo de anoche (azul) mientras suena la grabación
    c.save(); cam(c,540,1000,1.0); booth_bg(c,0)
    char(c,'maracuya',540,1300,.95,'evil',m('MARACUYÁ'),t,(0,.2),hands=((-230,-200),(230,-480)))
    console(c,540,1300,1.0,t,0)
    c.restore(); c.drawRect(R(0,0,W,H),P(C('#1A3A8A',90)))
    speaker(c,130,520,.9,t,1,'#FFD23C'); speaker(c,950,520,.9,t,1,'#FFD23C')
    fo(c,skia.Path().addRoundRect(R(290,270,500,100),20,20),C('#05050C',190),0)
    text(c,'GRABACIÓN: ANOCHE',540,340,'title',54,'#CFE4FF','#05050C',12,maxw=460)
    vig(c,190,'#02030F')

def shockM(c,u,d,t,m,L):
    k=lt(t,L)
    close_bg(c,t,'#5A2A6A','#14041A')
    c.save(); cam(c,540,720,1.0+.08*k,6*sin(t*40)*(k<.7),0)
    char(c,'maracuya',540,1540,1.95,'shock',0,t,(.2,-.3),hands=((-300,-470),(300,-470)))
    c.restore(); onair(c,860,330,t,.9); lines(c,t,'#FFFFFF',50); vig(c,200,'#05000F')

def boo7(c,u,d,t,m,L):
    k=lt(t,L)
    c.save(); cam(c,700,1180,1.45); seatbg(c)
    char(c,'granada',350,1560,.95,'smug',0,t,(.6,.3),hands=GH,front=GMIC)
    char(c,'maracuya',740,1640,.95,'cry',0,t,(-.4,-.3),hands=((-120,-330),(120,-330)))
    desk(c,1480)
    c.restore(); boo(c,t,k,8); vig(c,170,'#05000F')

def maracR(c,u,d,t,m,L):
    k=lt(t,L)
    c.save(); cam(c,540,1100,1.0); contest_bg(c,0); final_banner(c)
    char(c,'maracuya',540,1500,.9,'angry',m('MARACUYÁ'),t,(.6,-.2),hands=((-230,-150),(240,-480)),front=lambda c,hl,hr:regdoc(c,hr[0]+20,hr[1]-140,.3,8))
    c.restore(); audience(c,1800,t,1.3,1); vig(c,170,'#05000F')

def trip(c,u,d,t,m,L):
    k=lt(t,L); a=ease(k/2.2); f=ease((k-2.4)/.4)
    c.save(); cam(c,540,1100,1.0); contest_bg(c,0); final_banner(c)
    tangle(c,760,1690,1.0,t)
    if f<=0:
        char(c,'maracuya',150+560*a,1600,.85,'angry',0,t,(1,0),walk=1,hands=((-230,-150),(240,-480)),front=lambda c,hl,hr:regdoc(c,hr[0]+20,hr[1]-140,.3,8))
    else:
        c.save(); c.translate(760,1700); c.rotate(80*f); char(c,'maracuya',0,-100*(1-f),.85,'shock',0,t,(0,0)); c.restore()
        regdoc(c,760-240*f,1300-500*f+800*f*f,.32,200*f)
        stars_hit(c,t,860,1360)
    for i,x in enumerate((980,1080)): char(c,'coco',x,1700,.75,'shock' if f<=0 else 'angry',0,t,(-1,0))
    c.restore(); audience(c,1820,t,1.3,f>0); vig(c,170,'#05000F')

def tear(c,u,d,t,m,L):
    k=lt(t,L); a=ease((k-.3)/.6)
    c.save(); cam(c,540,1450,1.25); contest_bg(c,0); spot(c,540,60)
    char(c,'granada',380,1600,.9,'angry',m('GIANNA'),t,(.4,-.1),hands=((-230,-420),(240,-420)),front=lambda c,hl,hr:regdoc(c,hr[0]+20,hr[1]-140,.32*a+.01,4))
    char(c,'mora',780,1610,.82,'love',0,t,(-.7,-.1),hands=((-200,-150),(130,-330)),front=lambda c,hl,hr:notebook(c,hr[0]+30,hr[1]-40,.8,-10))
    c.restore(); vig(c,170,'#05000F')

def anul(c,u,d,t,m,L):
    k=lt(t,L)
    c.drawRect(R(0,0,W,H),P(None,sh=rad(540,800,1100,['#4A2A10','#0A0402'])))
    regdoc(c,540,700,1.0+.02*k,-3,1)
    b=back((k-.6)/.35)
    if b>0: c.save(); c.translate(540,720); c.scale(b,b); annul_stamp(c,0,0,1.0); c.restore()
    if k>2.2:
        a=ease((k-2.2)/.6); c.save(); c.translate(540,1250); c.scale(.6,.6); machine(c,0,0,1,t,0); c.restore()
        c.drawRect(R(0,1050,W,420),P(C('#000000',int(150*a))))
    vig(c,180,'#0A0402')

def sweep(c,u,d,t,m,L):
    k=lt(t,L); sw=sin(t*6)*18
    c.save(); cam(c,540,1100,1.0); contest_bg(c,0)
    c.save(); c.translate(0,0); char(c,'maracuya',480,1560,.85,'sad',0,t,(.4,.3),hands=((-150,-350),(150,-300)),front=lambda c,hl,hr:broom(c,hl[0]+40,hl[1]+120,1.0,sw)); c.restore()
    for i in range(10): ell(c,700+(i*53)%250,1740+(i*17)%40,8,5,P('#C9A400'))
    c.restore()
    if k>2.4:
        a=ease((k-2.4)/.5); c.save(); c.translate(860,1180); c.scale(.55*a+.01,.55*a+.01); ticketbooth(c,0,0,1); c.restore()
        ticket(c,860,1060,.8*a+.01,-8)
    vig(c,160,'#05000F')

def sweepM(c,u,d,t,m,L):
    k=lt(t,L)
    close_bg(c,t,'#B87AE6','#3A1A44')
    c.save(); cam(c,540,720,1.0+.04*k)
    char(c,'maracuya',540,1540,1.95,'cry' if k<1.6 else 'angry',m('MARACUYÁ'),t,(0,-.1),hands=((-150,-350),(150,-300)),front=lambda c,hl,hr:broom(c,hl[0]+40,hl[1]+130,1.6,-10))
    c.restore(); vig(c,190,'#05000F')

def announce7(c,u,d,t,m,L):
    k=lt(t,L)
    c.save(); cam(c,540,1380,1.25); seatbg(c)
    char(c,'granada',540,1600,.95,'happy',m('GIANNA'),t,(0,.2),hands=GH,front=GMIC)
    desk(c,1480)
    c.restore(); onair(c,880,330,t,.9)
    if k>2.0: confetti(c,t,L['t0']+2.0,60,1)
    vig(c,170,'#05000F')

def win(c,u,d,t,m,L):
    k=lt(t,L)
    c.save(); cam(c,540,1100,1.0+.02*k); contest_bg(c,0); final_banner(c); spot(c,540,80,'#FFE9A0')
    char(c,'mora',540,1540,.95,'love',0,t,(0,-.3),hands=((-200,-330),(230,-480)),front=lambda c,hl,hr:(trophy(c,hr[0],hr[1]-60,.75,t),notebook(c,hl[0]-20,hl[1]-20,.7,10)))
    c.restore(); audience(c,1820,t,1.35,1,0); confetti(c,t,L['t0']-4,70,1); vig(c,150,'#05000F')

def moraW(c,u,d,t,m,L):
    k=lt(t,L)
    close_bg(c,t,'#FFD27A','#6A2C9A'); spot(c,540,50)
    c.save(); cam(c,540,720,1.0+.05*k)
    char(c,'mora',540,1540,1.95,'happy' if k<2 else 'love',m('MORA'),t,(0,-.1),hands=((-200,-150),(240,-470)),front=lambda c,hl,hr:trophy(c,hr[0]-90,hr[1]-60,.7,t))
    c.restore(); sparkles(c,t,540,700,560,12); vig(c,150,'#2A0A3A')

def duo(c,u,d,t,m,L):
    k=lt(t,L); a=ease(k/1.6)
    c.save(); cam(c,540,1100,1.0+.04*k); contest_bg(c,0); final_banner(c); spot(c,380,70); spot(c,700,70)
    char(c,'mora',380,1500,.85,'love',0,t,(.6,-.2),hands=MH,front=MICM)
    char(c,'granada',1200-500*a,1500,.88,'happy',0,t,(-.7,-.2),walk=1 if 0<a<1 else 0,hands=GH,front=GMIC)
    c.restore(); audience(c,1820,t,1.35,1,0); vig(c,160,'#05000F')

def duet(c,u,d,t,m,L):
    k=t
    close_bg(c,t,'#FFB8E0','#6A2C9A'); spot(c,540,50)
    c.save(); cam(c,540,900,1.0+.02*u)
    char(c,'mora',330,1560,1.15,'love' if L['who']=='MORA' else 'happy',m('MORA'),t,(.5,-.2),hands=MH,front=MICM)
    char(c,'granada',760,1560,1.15,'love' if L['who']=='GIANNA' else 'happy',m('GIANNA'),t,(-.5,-.2),hands=GH,front=GMIC)
    c.restore(); musicnotes(c,t,540,900,9,'#FFFFFF'); petals(c,t,14,'#FFE0F4'); sparkles(c,t,540,700,560,10); vig(c,140,'#2A0A3A')

def back7(c,u,d,t,m,L):
    k=lt(t,L); a=ease(k/2.0)
    c.save(); cam(c,560,1150,1.4); dressroom(c)
    char(c,'tomate',380,1700,.84,'worried',0,t,(.7,0),variant='audif',hands=((-150,-330),(150,-330)))
    char(c,'mora',1200-400*a,1700,.8,'happy',0,t,(-.8,0),walk=1 if 0<a<1 else 0,hands=((-200,-150),(230,-420)),front=lambda c,hl,hr:trophy(c,hr[0],hr[1]-50,.45,t))
    c.restore(); vig(c,170,'#14040F')

def tomasL(c,u,d,t,m,L):
    k=lt(t,L)
    close_bg(c,t,'#FF8AC8','#8A1A4A')
    c.save(); cam(c,540,720,1.0+.05*k)
    char(c,'tomate',540,1540,1.95,'worried' if k<1.8 else 'love',m('TOMÁS'),t,(0,-.1),variant='audif',hands=((-150,-330),(150,-330)))
    c.restore(); hearts(c,t,4,540,1100); vig(c,180,'#2A0414')

def moraL(c,u,d,t,m,L):
    k=lt(t,L)
    c.save(); cam(c,560,1150,1.4+.04*k); dressroom(c)
    char(c,'tomate',420,1700,.84,'love',0,t,(.7,0),variant='audif',hands=((-150,-330),(200,-380)))
    char(c,'mora',700,1700,.8,'love',m('MORA'),t,(-.8,0),hands=((-200,-380),(230,-420)))
    c.restore()
    hearts(c,t,7,540,1300); petals(c,t,10,'#FFE0F4')
    if k>2.6:
        b=back((k-2.6)/.4); c.save(); c.translate(560,700); c.scale(b,b); heart(c,0,0,2.4); c.restore()
    vig(c,160,'#2A0414')

def end(c,u,d,t,m,L):
    c.save(); cam(c,540,1300,1.0+.03*u); contest_bg(c,0)
    char(c,'tomate',230,1640,.82,'love',0,t,(.6,-.2),variant='audif')
    char(c,'mora',540,1640,.9,'happy',0,t,(0,-.2),hands=((-200,-150),(230,-480)),front=lambda c,hl,hr:trophy(c,hr[0],hr[1]-60,.55,t))
    char(c,'granada',850,1640,.86,'happy',0,t,(-.6,-.2))
    c.restore(); c.drawRect(R(0,0,W,H),P(C('#0A0A20',180)))
    confetti(c,t,L['t0'],40,1); vig(c,200,'#02030F')
    k=back(u/.45); c.save(); c.translate(540,420); c.scale(k,k); text(c,'FIN',0,40,'title',260,'#FFD23C','#1A0614',40); c.restore()
    k=back((u-.8)/.4)
    if k>0:
        c.save(); c.translate(540,640); c.scale(k,k); text(c,'¿QUÉ FRUTA QUIERES',0,0,'title',86,'#FFFFFF','#1A0614',24,maxw=980); text(c,'DE PROTAGONISTA?',0,110,'title',96,'#E6C4FF','#1A0614',26,maxw=980); c.restore()
    k=ease((u-1.2)/.5)
    if k>0: fruitpick(c,t,k,1010)
    w=u-2.0
    if w>0:
        k=back(w/.4)*(1+.03*sin(t*6)); c.save(); c.translate(540,1250); c.scale(k,k); fo(c,skia.Path().addRoundRect(R(-430,-78,860,156),78,78),P(None,sh=lin(0,-78,0,78,['#B86AE6','#6A2C9A'])),10,C('#FFFFFF')); text(c,'¡Comenta tu fruta!',0,32,'title',92,'#FFFFFF','#2A0A40',12,maxw=780); c.restore()

S=dict(hook=hook,tease=tease,title=title,confess=confess,maracL=maracL,giannaS=giannaS,tomasR=tomasR,plug=plug,flashM=flashM,tapeT=tapeT,
       maracP=maracP,tomasR2=tomasR2,playM=playM,shockM=shockM,boo=boo7,maracR=maracR,trip=trip,tear=tear,anul=anul,sweep=sweep,sweepM=sweepM,
       announce=announce7,win=win,moraW=moraW,duo=duo,duet=duet,back=back7,tomasL=tomasL,moraL=moraL,end=end)
