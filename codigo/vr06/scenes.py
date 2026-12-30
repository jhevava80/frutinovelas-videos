# Escenas de La Voz Robada - Capítulo 6: La final. Reutiliza todo lo de vr05 (que trae vr04, vr03, vr02 y vr01).
# Nuevos: letrero GRAN FINAL (final_banner), luz EN VIVO (onair), cámara de TV (tvcam), consola de sonido (console, con
# palanca del micrófono y cable cortado), parlante (speaker), cabina (booth_bg), micrófono apagado (micoff), notas del público (crowdnotes).
from base import *
import importlib.util, os
_d=os.path.dirname(os.path.abspath(__file__))
def _load(n,p):
    sp=importlib.util.spec_from_file_location(n,os.path.join(_d,'..',p,'scenes.py')); m=importlib.util.module_from_spec(sp); sp.loader.exec_module(m); return m
v5=_load('vr05_scenes','vr05')
globals().update({k:v for k,v in vars(v5).items() if not k.startswith('__') and k not in('S',)})

# ---------- utilería ----------
def final_banner(c):
    fo(c,skia.Path().addRoundRect(R(310,745,460,86),22,22),P(None,sh=lin(0,745,0,831,['#FF4A6A','#C4123F'])),6); text(c,'GRAN FINAL',540,806,'title',58,'#FFFFFF',maxw=420)
def onair(c,x,y,t,s=1):
    c.save(); c.translate(x,y); c.scale(s,s)
    on=(t*1.5)%1<.7
    fo(c,skia.Path().addRoundRect(R(-120,-40,240,80),18,18),'#E8343A' if on else '#7A1A1E',6)
    if on: c.drawRect(R(-130,-50,260,100),P(C('#FF2A2A',70),blur=18))
    text(c,'EN VIVO',0,18,'title',48,'#FFFFFF' if on else '#E8A0A0'); c.restore()
def tvcam(c,x,y,s=1,flip=1):
    c.save(); c.translate(x,y); c.scale(s*flip,s)
    for a in(-60,0,60): c.drawLine(0,40,a*1.6,300,P(OUT,sw=12))
    fo(c,skia.Path().addRoundRect(R(-130,-80,220,150),18,18),'#3A3A4A',6)
    fo(c,skia.Path().addRect(R(90,-50,80,90)),'#2A2A34',6); ell(c,175,-5,30,40,P('#5AB8F0')); ell(c,170,-15,10,12,P(C('#FFFFFF',180)))
    ell(c,-100,-56,10,10,P('#FF2A2A')); c.restore()
def speaker(c,x,y,s=1,t=0,on=1,col='#FF5C5C'):
    c.save(); c.translate(x,y); c.scale(s,s)
    fo(c,skia.Path().addRoundRect(R(-80,-130,160,260),14,14),'#2A2A34',6)
    for yy,r in((-60,40),(55,55)): ell(c,0,yy,r,r,P('#14141A')); ell(c,0,yy,r*.45,r*.45,P('#4A4A5A'))
    if on:
        for i in range(3):
            u=(t*1.6+i/3)%1; rr=110+u*170
            c.drawArc(skia.Rect(-rr,-rr,rr,rr),-40,80,False,P(C(col,int(230*(1-u))),sw=12))
    c.restore()
def console(c,x,y,s=1,t=0,lever=1,cut=0,track=0,lit=1):
    # consola de sonido: perillas, deslizadores, palanca roja del MIC y el cable del micrófono
    c.save(); c.translate(x,y); c.scale(s,s)
    fo(c,poly([(-430,-120),(430,-120),(480,140),(-480,140)]),P(None,sh=lin(0,-120,0,140,['#4A4A5E','#22222E'])),8)
    for i in range(10):
        xx=-380+i*76
        for k in range(2): ell(c,xx,-82+k*44,14,14,P(['#FFD23C','#5AB8F0','#8CC63F','#FF8AC8'][(i+k)%4]))
        c.drawLine(xx,-10,xx,110,P('#14141A',sw=10))
        h=40+30*sin(t*2+i) if lit else 60
        fo(c,skia.Path().addRect(R(xx-16,110-h-10,32,20)),'#D8D8E0',3)
        if lit:
            lv=int(4+3*abs(sin(t*5+i*1.3)))
            for q in range(lv): c.drawRect(R(xx+22,100-q*14,8,10),P('#5AFF8A' if q<4 else '#FFD23C'))
    # palanca del micrófono
    fo(c,skia.Path().addRoundRect(R(330,-110,90,200),12,12),'#14141A',5)
    ly=-60 if lever>=.5 else 50; ly=-60+110*(1-lever)
    fo(c,skia.Path().addRoundRect(R(345,ly-20,60,40),10,10),'#E8343A',4)
    text(c,'MIC',375,130,'title',34,'#FFFFFF')
    ell(c,375,-140,14,14,P('#5AFF8A' if lever>.5 else '#FF2A2A'))
    if track:
        fo(c,skia.Path().addRoundRect(R(-430,-210,260,70),14,14),'#C4123F',5); text(c,'PISTA',-300,-160,'title',44,'#FFFFFF')
        ell(c,-200,-175,10,10,P('#FFD23C' if (t*3)%1<.6 else '#7A5A10'))
    # cable
    q=skia.Path(); q.moveTo(-480,100); q.cubicTo(-620,160,-560,300,-760,280)
    c.drawPath(q,P(OUT,sw=20)); c.drawPath(q,P('#22222E',sw=12))
    c.restore()
def cutcable(c,x,y,s=1,t=0):
    c.save(); c.translate(x,y); c.scale(s,s)
    for sd in(-1,1):
        c.drawLine(sd*60,0,sd*300,sd*30,P(OUT,sw=26)); c.drawLine(sd*60,0,sd*300,sd*30,P('#22222E',sw=16))
        for k in range(3): c.drawLine(sd*60,0,sd*(20+k*6),-20+k*20,P('#E8A040',sw=5))
    if (t*4)%1<.5:
        for i in range(6): an=i*60+t*200; c.drawLine(0,0,60*cos(an*pi/180),60*sin(an*pi/180),P('#FFE24A',sw=6))
    c.restore()
def micoff(c,x,y,s=1):
    c.save(); c.translate(x,y); c.scale(s,s)
    ell(c,0,0,120,120,P(C('#14141A',200)))
    mic(c,0,10,1.4,0)
    c.drawLine(-90,-90,90,90,P('#FF2A2A',sw=22)); c.drawOval(skia.Rect(-110,-110,110,110),P('#FF2A2A',sw=18))
    c.restore()
def crowdnotes(c,t,n=12,col='#FFE9A0'):
    for i,(x,y) in enumerate(((200,1250),(880,1250),(540,1700),(150,1800),(930,1800),(360,1000),(720,1000))[:max(1,n//2)]):
        musicnotes(c,t+i*.7,x,y,3,col)
@cached
def booth_bg(c,_=0):
    c.drawRect(R(-100,-100,W+200,H+200),P(None,sh=lin(0,0,0,1300,['#1A1A2E','#0C0C18'])))
    fo(c,skia.Path().addRect(R(90,330,900,560)),'#05050C',10)          # ventana a la sala
    c.save(); c.clipRect(R(100,340,880,540)); c.translate(100,340); c.scale(.82,.82)
    c.translate(-100,-200); stage_bg.__wrapped__(c,0); c.restore()
    c.drawRect(R(100,340,880,540),P(C('#0C0C18',90)))
    for i in range(5): c.drawLine(100+i*220,340,100+i*220,880,P(C('#2A2A3E',200),sw=6))
    c.drawRect(R(-100,1150,W+200,900),P(None,sh=lin(0,1150,0,1900,['#2A2A3A','#121218'])))
def MICM(c,hl,hr): mic(c,hr[0],hr[1]-20,1.1,-15)
MH=((-200,-150),(200,-420))

# ---------- escenas ----------
def hook(c,u,d,t,m,L):
    k=lt(t,L); sh=8*sin(t*40)*max(0,1-k/.6)
    c.save(); cam(c,540,1000,1.25+.05*k,sh,0); contest_bg(c,0); final_banner(c); spot(c,540,60)
    char(c,'mora',540,1500,.85,'shock',0,t,(0,.1),hands=MH,front=MICM)
    c.restore(); boo(c,t,k,5); micoff(c,190,860,.8)
    c.save(); c.translate(860,1520); c.scale(.62,.62); char(c,'maracuya',0,0,1,'angry',m('MARACUYÁ'),t,(-.7,-.3),hands=((-230,-200),(230,-480))); c.restore()
    vig(c,190,'#05000F')

def tease(c,u,d,t,m,L):
    k=lt(t,L)
    close_bg(c,t,'#3A1A5A','#0A0418')
    c.save(); cam(c,540,720,1.0+.04*k)
    char(c,'maracuya',540,1540,1.95,'smug' if k<2 else 'evil',0,t,(.4,.1),hands=((-230,-200),(230,-150)))
    c.restore()
    if k>1.5:
        a=back((k-1.5)/.5); c.save(); c.translate(540,420); c.rotate(-4); c.scale(a,a); glove(c,0,0,1.6,20); c.restore()
    vig(c,190,'#05000F')

def title(c,u,d,t,m,L):
    c.save(); cam(c,540,1300,1.05); contest_bg(c,0); c.restore(); c.drawRect(R(0,0,W,H),P(C('#0B0620',140)))
    a=back(u/.45); b=back((u-.15)/.45)
    char(c,'granada',860+500*(1-a),1390,.95,'smug',0,t,(-.7,0))
    char(c,'tomate',225-500*(1-a),1400,.9,'angry',0,t,(.7,0),variant='audif')
    char(c,'mora',545,1450,1.2,'angry',0,t,(0,.2),hands=MH,front=MICM)
    bigt(c,400,max(.01,b))
    k=ease((u-.9)/.3)
    if k>0:
        c.save(); c.translate(540,680); c.scale(k,k); fo(c,skia.Path().addRoundRect(R(-400,-52,800,104),52,52),'#6A2C9A',8,C('#FFE9A8')); text(c,'CAP. 6: LA FINAL',0,24,'title',64,maxw=740); c.restore()

def arrive(c,u,d,t,m,L):
    k=lt(t,L)
    c.save(); cam(c,540,1050,1.0+.03*k); contest_bg(c,0); final_banner(c); spot(c,540,40)
    tvcam(c,150,1250,.8); tvcam(c,930,1250,.8,-1)
    c.restore()
    audience(c,1640,t,1.15,1,0); audience(c,1820,t+.4,1.35,1,0)
    onair(c,540,700,t,1.2); confetti(c,t,L['t0'],30,0)
    vig(c,160,'#05000F')

def backT(c,u,d,t,m,L):
    k=lt(t,L)
    c.save(); cam(c,560,1150,1.4+.03*k); dressroom(c)
    char(c,'tomate',380,1700,.84,'smug',m('TOMÁS'),t,(.7,0),variant='audif',hands=((-200,-150),(230,-420)))
    char(c,'mora',800,1700,.8,'worried',0,t,(-.8,0),front=MASK)
    c.restore(); vig(c,170,'#14040F')

def nomask(c,u,d,t,m,L):
    k=lt(t,L); off=k>.8
    close_bg(c,t,'#FF8AC8','#6A2C9A')
    c.save(); cam(c,540,720,1.0+.05*k)
    char(c,'mora',540,1540,1.95,'worried' if not off else ('angry' if k<2.6 else 'happy'),m('MORA'),t,(0,0),
         hands=((-200,-150),(230,-470)) if off else ((-200,-150),(120,-360)),
         front=(lambda c,hl,hr:maskobj(c,hr[0]+20,hr[1]-40,.5,15)) if off else MASK)
    c.restore(); sparkles(c,t,540,700,560,10); vig(c,160,'#2A0A3A')

def guard(c,u,d,t,m,L):
    k=lt(t,L); a=ease(k/1.6); b=ease((k-2.2)/1.0)
    c.save(); cam(c,540,1050,1.0); hall_bg(c,0)
    char(c,'tomate',-100+520*a,1700,.8,'shock' if b>0 else 'worried',0,t,(1,0),walk=1 if 0<a<1 else 0,variant='audif')
    for i,x in enumerate((700,900)):
        char(c,'coco',x+400*(1-b),1700,.82,'angry',0,t,(-1,0),walk=1 if 0<b<1 else 0,hands=((-200,-150),(230,-150)))
    c.restore(); vig(c,170,'#05000F')

def consoleM(c,u,d,t,m,L):
    k=lt(t,L)
    c.save(); cam(c,540,1000,1.0+.03*k); booth_bg(c,0)
    char(c,'maracuya',540,1500,.9,'evil' if k>1.4 else 'smug',m('MARACUYÁ'),t,(0,.2),hands=((-230,-200),(230,-200)))
    console(c,540,1300,1.0,t,1)
    c.restore(); dark(c,540,1000,650,150); vig(c,180,'#02030F')

def announce6(c,u,d,t,m,L):
    k=lt(t,L)
    c.save(); cam(c,540,1380,1.25); seatbg(c)
    char(c,'granada',350,1640,.95,'happy',m('GIANNA'),t,(.2,.2),hands=((-230,-420),(200,-150)),front=lambda c,hl,hr:mic(c,hl[0],hl[1]-20,1.1,15))
    char(c,'maracuya',740,1640,.95,'smug',0,t,(-.6,0),hands=((-230,-150),(200,-150)))
    desk(c,1480)
    c.restore(); confetti(c,t,L['t0'],40,0); onair(c,880,330,t,.9); vig(c,170,'#05000F')

def stage6(c,u,d,t,m,L):
    k=lt(t,L); a=ease(k/2.2)
    c.save(); cam(c,540,1100,1.0+.05*k); contest_bg(c,0); final_banner(c)
    spot(c,540,int(30+50*a))
    char(c,'mora',-150+690*a,1500,.85,'happy',0,t,(1 if a<1 else 0,-.1),walk=1 if 0<a<1 else 0,hands=MH,front=MICM)
    c.restore(); audience(c,1800,t,1.3,0); vig(c,180,'#05000F')

def sing6(c,u,d,t,m,L):
    k=lt(t,L)
    close_bg(c,t,'#FFB8E0','#6A2C9A')
    spot(c,540,40)
    c.save(); cam(c,540,760,1.0+.04*k)
    char(c,'mora',540,1560,1.55,'love' if (k%3)<1.5 else 'happy',m('MORA'),t,(0,-.2),hands=MH,front=MICM)
    c.restore(); musicnotes(c,t,540,1000,7,'#FFFFFF'); petals(c,t,10,'#FFE0F4'); vig(c,140,'#2A0A3A')

def cut(c,u,d,t,m,L):
    k=lt(t,L); lv=1-ease((k-1.6)/.5)
    c.save(); cam(c,700,1250,1.6); booth_bg(c,0)
    console(c,540,1300,1.0,t,lv)
    glove(c,915,1300-60+110*(1-lv)-120,1.1,0)
    c.restore()
    if lv<.5:
        a=back((k-2.1)/.4); c.save(); c.translate(540,520); c.scale(a,a); micoff(c,0,0,1.3); c.restore()
    dark(c,800,900,600,140); vig(c,180,'#02030F')

def track(c,u,d,t,m,L):
    k=lt(t,L)
    c.save(); cam(c,540,1100,1.0); contest_bg(c,0); final_banner(c); spot(c,540,40)
    char(c,'mora',540,1440,.7,'shock',0,t,(0,.1),hands=MH,front=MICM)
    speaker(c,130,1150,.9,t,1); speaker(c,950,1150,.9,t,1)
    c.restore()
    musicnotes(c,t,540,900,5,'#FF7A7A')
    fo(c,skia.Path().addRoundRect(R(290,600,500,100),24,24),'#C4123F',7); text(c,'PISTA FALSA',540,672,'title',62,'#FFFFFF',maxw=460)
    audience(c,1680,t,1.15,0); audience(c,1840,t+.4,1.35,0)
    vig(c,170,'#05000F')

def maracF(c,u,d,t,m,L):
    k=lt(t,L)
    c.save(); cam(c,700,1180,1.45+.03*k); seatbg(c)
    char(c,'granada',350,1640,.95,'shock',0,t,(.6,.3))
    char(c,'maracuya',740,1640,.95,'angry' if k<1.6 else 'laugh',m('MARACUYÁ'),t,(-.4,-.3),hands=((-230,-480),(240,-150)))
    desk(c,1480)
    c.restore(); vig(c,170,'#05000F')

def boo6(c,u,d,t,m,L):
    k=lt(t,L)
    c.save(); cam(c,540,1100,1.0); contest_bg(c,0); final_banner(c); spot(c,540,50)
    char(c,'mora',540,1440,.7,'cry',0,t,(0,.1),hands=((-120,-330),(120,-330)))
    tvcam(c,150,1250,.8); tvcam(c,930,1250,.8,-1)
    c.restore()
    audience(c,1640,t,1.15,1); audience(c,1820,t+.4,1.35,1); boo(c,t,k,7)
    onair(c,540,640,t,1.1)
    vig(c,170,'#05000F')

def moraC(c,u,d,t,m,L):
    k=lt(t,L)
    close_bg(c,t,'#5A3A8A','#14082A')
    c.save(); cam(c,540,720,1.0+.04*k,4*sin(t*30)*(k<.6),0)
    char(c,'mora',540,1540,1.95,'cry' if k<1.6 else 'angry',m('MORA'),t,(0,-.1),hands=((-200,-150),(230,-470)),front=lambda c,hl,hr:mic(c,hr[0],hr[1]-20,1.1,-15))
    c.restore(); vig(c,200,'#05000F')

def run6(c,u,d,t,m,L):
    k=lt(t,L); a=ease(k/2.6)
    c.save(); cam(c,540,1050,1.0); hall_bg(c,0)
    for i,x in enumerate((420,640)): char(c,'coco',x,1700,.82,'shock',0,t,(1,0),hands=((-200,-150),(230,-150)))
    char(c,'tomate',-100+1300*a,1700-180*abs(sin(a*pi)),.8,'angry',0,t,(1,0),walk=1,variant='audif')
    c.restore(); vig(c,170,'#05000F')

def tomasC(c,u,d,t,m,L):
    k=lt(t,L)
    c.save(); cam(c,560,1450,1.0+.02*k); booth_bg(c,0)
    console(c,720,1650,.72,t,0,0,1)
    char(c,'tomate',260,1800,.88,'angry',m('TOMÁS'),t,(.6,.3),variant='audif',hands=((-200,-150),(240,-420)))
    c.restore(); vig(c,180,'#02030F')

def fix(c,u,d,t,m,L):
    k=lt(t,L); b=ease((k-2.0)/.6)
    c.save(); cam(c,540,1350,1.5); booth_bg(c,0)
    console(c,540,1300,1.0,t,0,0,1 if k<1.4 else 0)
    if k<1.4: glow(c,-300+540,1130,140,int(120),'#FF2A2A')
    c.restore()
    if b>0:
        c.drawRect(R(0,0,W,H),P(C('#05050C',int(160*b))))
        c.save(); c.translate(540,850); c.scale(b,b); cutcable(c,0,0,2.2,t); c.restore()
        a=back((k-2.5)/.4)
        if a>0: c.save(); c.translate(540,420); c.scale(a,a); text(c,'¡CABLE CORTADO!',0,0,'title',96,'#FF5C3A','#1A0614',24,maxw=980); c.restore()
    vig(c,180,'#02030F')

def shout(c,u,d,t,m,L):
    k=lt(t,L)
    close_bg(c,t,'#E8704A','#4A0A0A')
    c.save(); cam(c,540,720,1.0+.05*k)
    char(c,'tomate',540,1540,1.95,'angry' if k<1.5 else 'happy',m('TOMÁS'),t,(0,-.2),variant='audif',hands=((-300,-470),(300,-470)))
    c.restore(); lines(c,t,'#FFFFFF',60); vig(c,200,'#05000A')

def breath(c,u,d,t,m,L):
    k=lt(t,L); drop_=ease((k-.6)/.8)
    c.save(); cam(c,540,1090,1.0+.02*k); contest_bg(c,0); final_banner(c); spot(c,540,70)
    if drop_<1: mic(c,640,1180+300*drop_,1.0,40*drop_)
    else: mic(c,660,1480,1.0,90)
    char(c,'mora',540,1500,.85,'worried' if k<2 else 'love',0,t,(0,-.3),hands=MH if drop_<=0 else ((-120,-330),(120,-330)),front=MICM if drop_<=0 else None)
    c.restore(); audience(c,1800,t,1.3,0)
    if k>2.6: musicnotes(c,t,540,900,int(min(6,(k-2.6)*4)),'#FFF6C0')
    vig(c,170,'#05000F')

def sing2(c,u,d,t,m,L):
    k=lt(t,L)
    close_bg(c,t,'#FFD27A','#6A2C9A')
    spot(c,540,50)
    c.save(); cam(c,540,760,1.0+.04*k)
    char(c,'mora',540,1560,1.55,'love' if (k%3)<1.5 else 'happy',m('MORA'),t,(0,-.3),hands=((-260,-420),(260,-420)))
    c.restore(); musicnotes(c,t,540,1000,8,'#FFFFFF'); sparkles(c,t,540,820,560,12); vig(c,140,'#2A0A3A')

def crowd6(c,u,d,t,m,L):
    k=lt(t,L); n=min(1,k/3.4)
    c.save(); cam(c,540,1100,1.0); contest_bg(c,0); final_banner(c); spot(c,540,70)
    char(c,'mora',540,1440,.7,'happy',0,t,(0,.1),hands=((-260,-420),(260,-420)))
    c.restore()
    audience(c,1640,t,1.15,n>.5,0); audience(c,1820,t+.4,1.35,1,0)
    crowdnotes(c,t,int(4+10*n)); confetti(c,t,L['t0']+3.2,50,0)
    vig(c,160,'#05000F')

def giannaJ6(c,u,d,t,m,L):
    k=lt(t,L)
    close_bg(c,t,'#FFD27A','#7A3A10')
    c.save(); cam(c,540,720,1.0+.04*k)
    char(c,'granada',540,1540,1.95,'cry' if k<1.5 else 'love',m('GIANNA'),t,(0,-.1),hands=((-120,-330),(120,-330)))
    c.restore(); crowdnotes(c,t,6); vig(c,190,'#1A0A04')

def paper(c,u,d,t,m,L):
    k=lt(t,L); a=ease(k/.8)
    c.save(); cam(c,700,1180,1.45); seatbg(c)
    char(c,'granada',350,1640,.95,'shock',0,t,(.6,.3))
    char(c,'maracuya',740,1640-60*a,.95,'angry',m('MARACUYÁ'),t,(-.3,-.2),hands=((-230,-150),(240,-480)),front=lambda c,hl,hr:regdoc(c,hr[0]+20,hr[1]-140,.3,8))
    desk(c,1480)
    c.restore(); vig(c,170,'#05000F')

def paper2(c,u,d,t,m,L):
    k=lt(t,L)
    c.drawRect(R(0,0,W,H),P(None,sh=rad(540,800,1100,['#4A2A10','#0A0402'])))
    regdoc(c,540,760,1.1+.03*k,-3,1)
    if k>.8:
        b=back((k-.8)/.35); c.save(); c.translate(540,1150); c.rotate(-8); c.scale(b,b)
        fo(c,skia.Path().addRoundRect(R(-380,-64,760,128),14,14),C('#FFFFFF',0),12,C('#C4123F')); text(c,'¡DESCALIFICADA!',0,30,'title',84,'#C4123F',maxw=720); c.restore()
    c.save(); c.translate(870,1340); c.scale(.55,.55); char(c,'maracuya',0,0,1,'evil',m('MARACUYÁ'),t,(-.7,-.3),hands=((-230,-200),(230,-480))); c.restore()
    vig(c,180,'#0A0402')

def moraS(c,u,d,t,m,L):
    k=lt(t,L)
    close_bg(c,t,'#5A3A8A','#14082A')
    c.save(); cam(c,540,720,1.0+.04*k)
    char(c,'mora',540,1540,1.95,'shock' if k<1.0 else 'angry',m('MORA'),t,(0,-.1),hands=((-200,-150),(130,-330)),front=lambda c,hl,hr:notebook(c,hr[0]+30,hr[1]-40,.9,-10))
    c.restore(); vig(c,200,'#05000F')

def rec(c,u,d,t,m,L):
    k=lt(t,L); a=back((k-1.2)/.5)
    c.save(); cam(c,560,1450,1.0+.02*k); booth_bg(c,0)
    console(c,720,1650,.72,t,0)
    char(c,'tomate',260,1800,.88,'smug',m('TOMÁS'),t,(.3,.1),variant='audif',hands=((-200,-150),(230,-380)),front=(lambda c,hl,hr:recorder(c,hr[0],hr[1]-40,1.1*max(.4,min(1,a)),1,t)))
    c.restore()
    if k>1.2: glow(c,420,900,300,int(60*min(1,a)),'#FF2A2A')
    vig(c,180,'#02030F')

def stand(c,u,d,t,m,L):
    k=lt(t,L); a=ease(k/1.4)
    c.save(); cam(c,540,1300,1.2+.05*k); seatbg(c)
    char(c,'granada',350,1640-90*a,.95,'worried' if k<2 else 'angry',0,t,(.2,-.2),hands=((-230,-420),(200,-150)) if a>.6 else ((-230,-150),(200,-150)),front=(lambda c,hl,hr:mic(c,hl[0],hl[1]-20,1.1,15)) if a>.6 else None)
    char(c,'maracuya',760,1640,.95,'shock',0,t,(-.8,-.3),hands=((-230,-150),(240,-480)),front=lambda c,hl,hr:regdoc(c,hr[0]+20,hr[1]-140,.3,8))
    desk(c,1480)
    c.restore(); spot(c,350,50); vig(c,170,'#05000F')

def confess(c,u,d,t,m,L):
    k=lt(t,L)
    close_bg(c,t,'#FFD27A','#7A3A10')
    spot(c,540,40)
    c.save(); cam(c,540,720,1.0+.05*k)
    char(c,'granada',540,1540,1.95,'sad' if k<1.8 else 'angry',m('GIANNA'),t,(0,-.1),hands=((-230,-470),(230,-150)),front=lambda c,hl,hr:mic(c,hl[0],hl[1]-20,1.1,15))
    c.restore(); onair(c,860,330,t,.9); vig(c,190,'#1A0A04')

def end(c,u,d,t,m,L):
    c.save(); cam(c,540,1300,1.0+.03*u); contest_bg(c,0)
    char(c,'mora',230,1640,.82,'shock',0,t,(.6,-.2))
    char(c,'granada',540,1640,.9,'angry',0,t,(0,-.2),hands=((-230,-420),(200,-150)),front=lambda c,hl,hr:mic(c,hl[0],hl[1]-20,1.1,15))
    char(c,'maracuya',850,1640,.86,'shock',0,t,(-.6,-.2))
    c.restore(); c.drawRect(R(0,0,W,H),P(C('#0A0A20',110)))
    vig(c,200,'#02030F')
    k=back(u/.4); c.save(); c.translate(540,330); c.scale(k,k); text(c,'¿QUÉ CONFESARÁ',0,0,'title',96,'#FFFFFF','#1A0614',24,maxw=980); text(c,'GIANNA?',0,130,'title',126,'#FFD23C','#1A0614',30,maxw=980); c.restore()
    w=u-1.5
    if w>0:
        k=back(w/.4)*(1+.03*sin(t*6)); c.save(); c.translate(540,1395); c.scale(k,k); fo(c,skia.Path().addRoundRect(R(-420,-78,840,156),78,78),P(None,sh=lin(0,-78,0,78,['#B86AE6','#6A2C9A'])),10,C('#FFFFFF')); text(c,'Comenta FINAL',0,32,'title',96,'#FFFFFF','#2A0A40',12,maxw=760); c.restore()
        text(c,'para el CAPÍTULO 7',540,1555,'title',78,'#FFE9A8','#1A0614',20)

S=dict(hook=hook,tease=tease,title=title,arrive=arrive,backT=backT,nomask=nomask,guard=guard,consoleM=consoleM,announce=announce6,stage=stage6,
       sing=sing6,cut=cut,track=track,maracF=maracF,boo=boo6,moraC=moraC,run=run6,tomasC=tomasC,fix=fix,shout=shout,breath=breath,sing2=sing2,
       crowd=crowd6,giannaJ=giannaJ6,paper=paper,paper2=paper2,moraS=moraS,rec=rec,stand=stand,confess=confess,end=end)
