# Escenas de La Voz Robada - Capítulo 5: El secreto de Gianna. Reutiliza todo lo de vr04 (que trae vr03, vr02 y vr01).
# Nuevos: canasta del remedio (basket), guitarrita (guitar), contrato (contract_doc), registro con sello (regdoc, stamp),
# jaula dorada (cage), manos del pacto (handstack), recuerdo en sepia (sepia5). Gianna joven: char('granada',...,variant='calle').
from base import *
import importlib.util, os
_d=os.path.dirname(os.path.abspath(__file__))
def _load(n,p):
    sp=importlib.util.spec_from_file_location(n,os.path.join(_d,'..',p,'scenes.py')); m=importlib.util.module_from_spec(sp); sp.loader.exec_module(m); return m
v4=_load('vr04_scenes','vr04')
globals().update({k:v for k,v in vars(v4).items() if not k.startswith('__') and k not in('S',)})

# ---------- utilería ----------
def remedy(c,x,y,s=1,t=0,steam=1):
    # taza con miel, limón y jengibre (dorada, sin ají)
    teacup(c,x,y,s,t,steam,0)
    c.save(); c.translate(x,y); c.scale(s,s)
    fo(c,smooth([(40,-40),(70,-64),(96,-44),(70,-26)]),'#FFE24A',4); c.drawLine(50,-40,88,-50,P(C('#FFFFFF',180),sw=4))
    c.restore()
def honey(c,x,y,s=1):
    c.save(); c.translate(x,y); c.scale(s,s)
    fo(c,skia.Path().addRoundRect(R(-50,-70,100,120),24,24),P(None,sh=lin(-50,0,50,0,['#FFC23A','#C97A0A'])),5)
    fo(c,skia.Path().addRoundRect(R(-40,-96,80,30),8,8),'#E8343A',4)
    fo(c,skia.Path().addRoundRect(R(-34,-30,68,40),6,6),'#FFF3D0',3); text(c,'MIEL',0,-2,'title',26,'#8A4A0A',maxw=60)
    c.restore()
def lemon(c,x,y,s=1):
    fo(c,oval(x,y,40*s,30*s),P(None,sh=rad(x-10*s,y-10*s,50*s,['#FFF7A0','#F2D21A'])),4)
def basket(c,x,y,s=1):
    c.save(); c.translate(x,y); c.scale(s,s)
    c.drawPath(path2([(-110,-20),(-80,-150),(80,-150),(110,-20)]),P(OUT,sw=14)); c.drawPath(path2([(-110,-20),(-80,-150),(80,-150),(110,-20)]),P('#C8822E',sw=8))
    honey(c,-30,-40,.75); lemon(c,45,-40,1); lemon(c,70,-20,.8)
    fo(c,poly([(-130,-20),(130,-20),(100,90),(-100,90)]),P(None,sh=lin(0,-20,0,90,['#D89A4A','#8A5A22'])),6)
    for i in range(5): c.drawLine(-120+i*10,0+i*20,120-i*10,0+i*20,P(C('#5A3412',150),sw=4))
    c.restore()
def guitar(c,x,y,s=1,rot=-30):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s)
    fo(c,skia.Path().addRoundRect(R(-16,-380,32,300),8,8),'#6B4020',5)
    fo(c,skia.Path().addRoundRect(R(-26,-420,52,50),10,10),'#4A2A10',5)
    q=smooth([(0,-110),(70,-90),(76,-30),(48,0),(96,60),(86,140),(0,160),(-86,140),(-96,60),(-48,0),(-76,-30),(-70,-90)])
    fo(c,q,P(None,sh=lin(-80,-110,80,160,['#E8A85A','#A0602A'])),6); ell(c,0,10,26,26,P('#3A1F0E'))
    for i in range(6): c.drawLine(-10+4*i,-380,-10+4*i,100,P(C('#F2F2F2',190),sw=2))
    fo(c,skia.Path().addRect(R(-40,-60,80,30)),'#E6C88A',3)          # parche de la guitarrita vieja
    c.restore()
def contract_doc(c,x,y,s=1,rot=0,t=0,signed=1,guilty=0,hl=0):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s)
    c.drawRect(R(-250,-330,500,660),P(C('#000000',90),blur=18))
    fo(c,skia.Path().addRect(R(-250,-330,500,660)),'#FFF8E8',7)
    text(c,'CONTRATO',0,-250,'title',70,'#3A1A44')
    for i in range(7): c.drawLine(-200,-180+i*36,200 if i%3 else 120,-180+i*36,P(C('#5A4A5A',170),sw=7))
    if guilty:
        if hl: fo(c,skia.Path().addRoundRect(R(-225,95,450,110),14,14),C('#FFE24A',int(220*hl)),0)
        text(c,'SI DESCUBREN LA MÁQUINA,',0,130,'title',32,'#C4123F',maxw=430)
        text(c,'LA CULPABLE ES GIANNA',0,180,'title',36,'#C4123F',maxw=430)
    else:
        for i in range(4): c.drawLine(-200,90+i*26,200,90+i*26,P(C('#5A4A5A',110),sw=3))   # letra pequeñita
    c.drawLine(-200,270,-20,270,P(OUT,sw=4)); c.drawLine(40,270,210,270,P(OUT,sw=4))
    if signed:
        k=max(0,min(1,signed))
        c.save(); c.clipRect(R(-210,200,int(200*k),80)); text(c,'Gianna',-110,262,'hand',62,'#1A3A8A'); c.restore()
        text(c,'D. Maracuyá',125,262,'hand',50,'#3A1A44',maxw=180)
    c.restore()
def regdoc(c,x,y,s=1,rot=0,seal=1):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s)
    c.drawRect(R(-280,-360,560,720),P(C('#000000',100),blur=20))
    fo(c,skia.Path().addRect(R(-280,-360,560,720)),P(None,sh=lin(0,-360,0,360,['#FFF8E0','#F2E2B8'])),7)
    fo(c,skia.Path().addRect(R(-250,-330,500,660)),C('#FFFFFF',0),4,C('#C9A400'))
    text(c,'REGISTRO',0,-250,'title',74,'#8E0B2E')
    text(c,'CANCIÓN:',0,-150,'title',40,'#3A1A44')
    text(c,'CORAZÓN DE MORA',0,-90,'title',54,'#6A2C9A',maxw=460)
    text(c,'AUTOR:',0,-10,'title',40,'#3A1A44')
    text(c,'DON MARACUYÁ',0,50,'title',56,'#C4123F',maxw=460)
    if seal>0:
        a=min(1,seal); c.save(); c.translate(140,220); c.rotate(-12)
        ell(c,0,0,90,90,P(C('#C9A400',int(255*a)))); ell(c,0,0,72,72,P(C('#FFD23C',int(255*a))))
        star(c,0,0,40,C('#FFF6C0',int(255*a))); c.restore()
    c.restore()
def stampobj(c,x,y,s=1):
    c.save(); c.translate(x,y); c.scale(s,s)
    fo(c,skia.Path().addRoundRect(R(-30,-220,60,150),20,20),'#5A2A1A',6); ell(c,0,-230,50,40,P('#7A3A2A')); c.drawOval(skia.Rect(-50,-270,50,-190),P(OUT,sw=6))
    fo(c,skia.Path().addRoundRect(R(-90,-80,180,70),12,12),'#C9A400',6)
    c.restore()
def cage(c,x0,y0,x1,y1,a=1):
    for i in range(9):
        x=x0+(x1-x0)*i/8; c.drawLine(x,y0,x,y1,P(C('#3A2A00',int(200*a)),sw=30)); c.drawLine(x,y0,x,y1,P(C('#FFD23C',int(255*a)),sw=18))
    for y in(y0,y1): c.drawLine(x0-20,y,x1+20,y,P(C('#C98A10',int(255*a)),sw=40))
def hand(c,x,y,s,col,rot=0):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s)
    fo(c,skia.Path().addRoundRect(R(-260,-40,200,80),20,20),col,6)
    ell(c,40,0,90,80,P(col)); c.drawOval(skia.Rect(-50,-80,130,80),P(OUT,sw=6))   # mano redonda, como en el motor
    c.restore()
def handstack(c,t,k):
    a=back(k/.5); b=back((k-.35)/.5); d=back((k-.7)/.5)
    if a>0: hand(c,360-700*(1-min(1,a)),1060,1.5,'#6A2C9A',0)            # Mora (brazo morado)
    if b>0: hand(c,720+700*(1-min(1,b)),1060,1.5,'#C4231C',180)          # Tomás
    if d>0: hand(c,540,800-700*(1-min(1,d)),1.5,'#D0103A',90)            # Gianna
    if d>=1:
        k2=back((k-1.2)/.4)
        if k2>0: c.save(); c.translate(540,1290); c.scale(k2,k2); text(c,'¡PACTO!',0,0,'title',110,'#FFD23C','#1A0614',28); c.restore()
def sepia5(c,a=.8):
    c.drawRect(R(0,0,W,H),P(C('#7A4A1A',int(120*a)))); c.drawRect(R(0,0,W,H),P(C('#F2E0B8',int(50*a))))
    c.drawRect(R(0,0,W,H),P(None,sh=rad(540,900,1100,[C('#2A1404',0),C('#2A1404',0),C('#2A1404',200)],[0,.6,1])))
GUITAR=lambda c,hl,hr:guitar(c,60,-150,.8,-80)
def laughs(c,t,k,n=6):
    for i in range(n):
        u=(k*.6+i/n)%1; x=120+(i*181)%840; y=1650-u*420; a=int(230*(1-u))
        text(c,'¡JA, JA!',x,y,'title',52,C('#FFE9A8',a),C('#1A0614',a),10)
def bubble(c,x,y,w,h,a=255):
    fo(c,skia.Path().addRoundRect(R(x-w/2,y-h/2,w,h),60,60),C('#FFFFFF',int(a*.92)),6,C('#3A1F1A',a))
    for i,r in enumerate((26,16)): ell(c,x+120+i*50,y+h/2+30+i*40,r,r,P(C('#FFFFFF',int(a*.92))))

# ---------- escenas ----------
def hook(c,u,d,t,m,L):
    k=lt(t,L); sh=8*sin(t*40)*max(0,1-k/.6)
    c.save(); cam(c,560,1080,1.45+.04*k,sh,0); dressroom(c)
    basket(c,900,1150,.7)
    char(c,'granada',700,1700,.9,'cry',m('GIANNA'),t,(-.5,0),hands=((-230,-150),(230,-150)))
    char(c,'mora',380,1700,.82,'shock',0,t,(.8,0),front=MASK)
    c.restore()
    vig(c,190,'#05000F')

def tease(c,u,d,t,m,L):
    k=lt(t,L); a=ease((k-1.4)/1.2)
    c.save(); cam(c,540,1000,1.05+.03*k); stage_bg(c,0)
    char(c,'granada',540,1600,1.0,'happy' if a<.5 else 'sad',0,t,(0,.2),hands=((-230,-420),(200,-150)),front=lambda c,hl,hr:mic(c,hl[0],hl[1]-20,1.1,15))
    c.restore()
    if a>0:
        c.drawRect(R(0,0,W,H),P(C('#05000F',int(150*a))))
        c.save(); c.translate(900,1150); c.scale(.8,.8); machine(c,0,0,1,t,1); c.restore()
        glow(c,880,900,500,int(60*a),'#5AFF8A')
        c.save(); c.translate(540,420); s=back((k-1.8)/.4); c.scale(max(.01,s),max(.01,s)); text(c,'?',0,0,'title',220,'#FFD23C','#1A0614',30); c.restore()
    vig(c,180,'#05000F')

def title(c,u,d,t,m,L):
    c.save(); cam(c,540,820,1.1); dressroom(c); c.restore(); c.drawRect(R(0,0,W,H),P(C('#0B0620',130)))
    a=back(u/.45); b=back((u-.15)/.45)
    char(c,'granada',860+500*(1-a),1390,.95,'sad',0,t,(-.7,0),hands=((-230,-150),(230,-200)),front=lambda c,hl,hr:basket(c,hr[0]+20,hr[1]+40,.55))
    char(c,'tomate',225-500*(1-a),1400,.9,'worried',0,t,(.7,0),variant='audif')
    char(c,'mora',545,1450,1.2,'worried',0,t,(0,.2),front=MASK)
    bigt(c,400,max(.01,b))
    k=ease((u-.9)/.3)
    if k>0:
        c.save(); c.translate(540,680); c.scale(k,k); fo(c,skia.Path().addRoundRect(R(-470,-52,940,104),52,52),'#6A2C9A',8,C('#FFE9A8')); text(c,'CAP. 5: EL SECRETO DE GIANNA',0,24,'title',60,maxw=860); c.restore()

def door(c,u,d,t,m,L):
    k=lt(t,L); a=ease((k-.6)/2.4)
    c.save(); cam(c,540,1050,1.0+.02*k); dressroom(c)
    if k>.4: c.drawPath(poly([(-100,440),(80,440),(80+int(260*min(1,k-.4)),1300),(-100,1300)]),P(C('#FFF6C0',50)))
    char(c,'granada',-160+420*a,1700,.84,'sad',0,t,(1,0),walk=1 if 0<a<1 else 0,hands=((-230,-150),(230,-200)),front=lambda c,hl,hr:basket(c,hr[0]+20,hr[1]+40,.55))
    char(c,'mora',640,1700,.8,'shock',0,t,(-1,0),front=MASK)
    char(c,'tomate',900,1700,.84,'shock',0,t,(-1,0),variant='audif')
    c.restore(); vig(c,170,'#14040F')

def doorT(c,u,d,t,m,L):
    k=lt(t,L)
    close_bg(c,t,'#E8704A','#4A0A0A')
    c.save(); cam(c,540,720,1.0+.04*k)
    char(c,'tomate',540,1540,1.95,'angry',m('TOMÁS'),t,(-.4,0),variant='audif',hands=((-260,-470),(230,-150)))
    c.restore(); vig(c,200,'#05000A')

def doorG(c,u,d,t,m,L):
    k=lt(t,L)
    c.save(); cam(c,520,1150,1.4+.03*k); dressroom(c)
    char(c,'granada',420,1700,.86,'sad' if k<1.5 else 'happy',m('GIANNA'),t,(.6,0),hands=((-230,-150),(230,-200)),front=lambda c,hl,hr:basket(c,hr[0]+20,hr[1]+40,.55))
    char(c,'mora',820,1700,.8,'worried',0,t,(-.8,0),front=MASK)
    c.restore()
    if k>1.5:
        a=back((k-1.5)/.4)
        for i,(f) in enumerate((honey,lemon,None)):
            b=back((k-1.5-i*.35)/.4)
            if b>0 and f: c.save(); c.translate(320+i*220,560); c.scale(b*1.6,b*1.6); f(c,0,0,1); c.restore()
        if k>2.2:
            b=back((k-2.2)/.4); c.save(); c.translate(760,560); c.scale(b*1.6,b*1.6)
            fo(c,smooth([(-40,-20),(0,-40),(40,-26),(50,10),(10,30),(-36,20)]),'#E8C080',4); c.restore()   # jengibre
    vig(c,170,'#14040F')

def brew(c,u,d,t,m,L):
    k=lt(t,L)
    close_bg(c,t,'#FFD27A','#7A3A10')
    c.save(); cam(c,540,720,1.0+.04*k)
    sip=k<2.6
    char(c,'mora',540,1540,1.95,'happy' if sip else 'love',0,t,(0,-.3) if sip else (0,0),hands=((-200,-150),(60,-300)) if sip else ((-200,-150),(230,-200)),
         front=(lambda c,hl,hr:(mask(c),remedy(c,hr[0],hr[1]-60,1.1,t,1))) if sip else MASK)
    c.restore()
    if k>1.6: musicnotes(c,t,540,700,int(min(6,(k-1.6)*3)),'#FFF6C0')
    sparkles(c,t,540,700,560,8); vig(c,170,'#2A0A04')

def why(c,u,d,t,m,L):
    k=lt(t,L)
    c.save(); cam(c,560,1150,1.4+.03*k); dressroom(c)
    remedy(c,640,1120,.7,t)
    char(c,'mora',380,1700,.8,'worried',m('MORA'),t,(.8,0),hands=((-120,-330),(200,-150)),front=MASK)
    char(c,'granada',800,1700,.86,'sad',0,t,(-.8,.2))
    c.restore(); vig(c,170,'#14040F')

def secret(c,u,d,t,m,L):
    k=lt(t,L)
    close_bg(c,t,'#C98A6A','#3A1A0A')
    c.save(); cam(c,540,720,1.0+.04*k)
    char(c,'granada',540,1540,1.95,'sad',m('GIANNA'),t,(.3,.3),hands=((-200,-150),(230,-150)))
    c.restore()
    if k>2: sepia5(c,min(1,(k-2)/2)*.4)
    vig(c,200,'#05000F')

def flash(c,u,d,t,m,L):
    k=lt(t,L); a=ease((k-3.6)/2.0)
    ground(c); c.save(); cam(c,540,1000,1.0+.02*k); market_bg(c,0)
    hatc(c,330,1720,.9,2)
    char(c,'granada',540,1650,.82,'happy',0,t,(-.2,-.2),hands=ukehands(t,1),front=GUITAR,variant='calle')
    if k>3.4: char(c,'maracuya',1300-560*a,1650,.86,'smug',0,t,(-.8,0),walk=1 if 0<a<1 else 0,hands=((-240,-150),(230,-150)))
    c.restore(); musicnotes(c,t,540,1000,4); sepia5(c,.85)
    text(c,'HACE 10 AÑOS',540,330,'title',74,'#FFF3D0','#3A1A0A',18)

def flashM(c,u,d,t,m,L):
    k=lt(t,L)
    ground(c); c.save(); cam(c,600,1300,1.45+.03*k); market_bg(c,0)
    char(c,'granada',360,1650,.82,'shock' if k<1.5 else 'love',0,t,(.8,-.2),hands=ukehands(t,0),front=GUITAR,variant='calle')
    char(c,'maracuya',840,1650,.86,'smug',m('MARACUYÁ'),t,(-.8,0),hands=((-230,-300),(230,-150)),front=lambda c,hl,hr:contract_doc(c,hl[0]-10,hl[1]-60,.26,-8,t,0))
    c.restore(); sepia5(c,.85)
    text(c,'HACE 10 AÑOS',540,330,'title',74,'#FFF3D0','#3A1A0A',18)

def sign(c,u,d,t,m,L):
    k=lt(t,L)
    c.drawRect(R(0,0,W,H),P(None,sh=rad(540,900,1100,['#C8A070','#3A2008'])))
    z=1.5+.25*ease((k-1.6)/1.4); yy=900-180*ease((k-1.6)/1.4)
    contract_doc(c,540,yy,z,-2,t,signed=k/1.4)
    if k<1.5:
        px=540+(-170+200*min(1,k/1.4))*z; c.save(); c.translate(px,yy+260*z); c.rotate(30)
        fo(c,skia.Path().addRoundRect(R(-10,-200,20,200),8,8),'#1A3A8A',4); c.restore()
    if k>1.8:
        c.save(); c.translate(540,yy+(110)*z); ell(c,0,0,240*z/1.5*1.6,70,P(C('#FF2A2A',0),sw=10)); c.restore()
        b=back((k-1.8)/.4); c.save(); c.translate(540,1300); c.scale(b,b); text(c,'LETRA PEQUEÑITA...',0,0,'title',70,'#C4123F','#FFF3D0',16); c.restore()
    sepia5(c,.6)

def stagefail(c,u,d,t,m,L):
    k=lt(t,L)
    c.save(); cam(c,540,1100,1.0,6*sin(t*30)*(k>1.4 and k<2.2),0); stage_bg(c,0); spot(c,540,60)
    char(c,'granada',540,1450,.75,'shock' if k<1.6 else 'cry',m('GIANNA'),t,(0,.1),hands=((-230,-420),(200,-150)),front=lambda c,hl,hr:mic(c,hl[0],hl[1]-20,1.1,15),variant='calle')
    c.restore()
    audience(c,1640,t,1.15,1); audience(c,1820,t+.4,1.35,1)
    if k>2.2: laughs(c,t,k,6)
    sepia5(c,.75)

def secret2(c,u,d,t,m,L):
    k=lt(t,L); a=ease((k-1.4)/1.0)
    c.save(); cam(c,540,1000,1.05); stage_bg(c,0)
    char(c,'granada',420,1600,.9,'sad',0,t,(.3,.2),hands=((-230,-420),(200,-150)),front=lambda c,hl,hr:mic(c,hl[0],hl[1]-20,1.1,15))
    c.restore()
    if a>0:
        c.drawRect(R(0,0,W,H),P(C('#020806',int(120*a))))
        c.save(); c.translate(860,1250+300*(1-a)); c.scale(.85,.85); machine(c,0,0,1,t,1); c.restore()
        glow(c,860,900,500,int(70*a),'#5AFF8A')
        for i in range(3):
            u2=(t*.8+i/3)%1; c.drawPath(path2([(780-u2*260,700-u2*60),(700-u2*260,690-u2*80+20*sin(t*6+i)),(640-u2*260,700-u2*60)]),P(C('#5AFF8A',int(220*(1-u2))),sw=10))
    c.save(); cam(c,540,700,1.0); c.restore()
    vig(c,170,'#05000F')

def tapesG(c,u,d,t,m,L):
    k=lt(t,L)
    c.save(); cam(c,520,1150,1.35); dressroom(c)
    char(c,'granada',540,1700,.9,'sad' if k<3 else 'angry',m('GIANNA'),t,(0,-.3),hands=((-230,-150),(230,-150)))
    c.restore(); c.drawRect(R(0,0,W,H),P(C('#05000F',90)))
    a=back(k/.5)
    if a>0:
        c.save(); c.translate(540,640); c.scale(a,a); bubble(c,0,0,900,520)
        for i,l in enumerate(('LUCÍA','ROSITA','PEPE','LULÚ')):
            tape(c,-210+(i%2)*420,-110+(i//2)*220,.95,l,(-4 if i%2 else 4))
        c.restore()
    if k>2.4:
        for i in range(5): coin(c,540+380*cos(i*1.25+t),640+220*sin(i*1.25+t*1.1),1.3)
    vig(c,170,'#05000F')

def tomasT(c,u,d,t,m,L):
    k=lt(t,L)
    close_bg(c,t,'#5A6A8A','#0A0E1A')
    c.save(); cam(c,540,720,1.0+.04*k)
    char(c,'tomate',540,1540,1.95,'shock' if k<1.6 else 'angry',m('TOMÁS'),t,(0,-.2),variant='audif',hands=((-260,-470),(230,-150)))
    c.restore()
    labs=('LUCÍA','ROSITA','PEPE','LULÚ')
    for i,l in enumerate(labs):
        b=back((k-i*.45)/.35)
        if b>0: c.save(); c.translate(230+(i%2)*620,420+(i//2)*260); c.scale(b*.8,b*.8); tape(c,0,0,1,l,(-6 if i%2 else 6)); c.restore()
    vig(c,190,'#02030F')

def twist(c,u,d,t,m,L):
    k=lt(t,L)
    close_bg(c,t,'#5A3A8A','#14082A')
    c.save(); cam(c,540,720,1.0+.04*k)
    char(c,'mora',540,1540,1.95,'worried',m('MORA'),t,(.3,-.1),hands=((-200,-150),(230,-200)),front=MASK)
    c.restore(); vig(c,200,'#05000F')

def contract(c,u,d,t,m,L):
    k=lt(t,L)
    c.save(); cam(c,540,1150,1.35+.03*k); dressroom(c)
    char(c,'granada',540,1700,.9,'cry' if k>2.5 else 'sad',m('GIANNA'),t,(0,.2),hands=((-260,-420),(260,-420)),front=lambda c,hl,hr:contract_doc(c,0,hl[1]-170,.6,0,t,1,1,ease((k-2)/.6)))
    c.restore(); vig(c,180,'#05000F')

def contract2(c,u,d,t,m,L):
    k=lt(t,L); hl=ease((k-.4)/.6)
    c.drawRect(R(0,0,W,H),P(None,sh=rad(540,900,1100,['#5A1A1A','#0A0204'])))
    z=1.55+.1*k/4
    contract_doc(c,540,880,z,-2,t,1,1,hl)
    if k>1.2:
        c.save(); c.translate(540,880+155*z); c.rotate(-2); c.drawOval(skia.Rect(-260*z/1.5*1.1,-70,260*z/1.5*1.1,70),P('#FF2A2A',sw=12)); c.restore()
    if k>2.6:
        b=back((k-2.6)/.4); c.save(); c.translate(540,330); c.rotate(-5); c.scale(b,b); text(c,'¡UNA TRAMPA!',0,0,'title',100,'#FF5C3A','#1A0614',24); c.restore()
    vig(c,190,'#0A0204')

def gcry(c,u,d,t,m,L):
    k=lt(t,L); a=ease((k-.6)/1.2)
    close_bg(c,t,'#7A5A1A','#1A0E02')
    c.save(); cam(c,540,720,1.0+.04*k)
    char(c,'granada',540,1540,1.95,'cry',m('GIANNA'),t,(0,.3),hands=((-120,-330),(120,-330)))
    c.restore()
    if a>0: cage(c,140,330-400*(1-a),940,1300-400*(1-a),a)
    vig(c,200,'#05000F')

def hands_sc(c,u,d,t,m,L):
    k=lt(t,L); off=k>1.0
    close_bg(c,t,'#FF8AC8','#6A2C9A')
    c.save(); cam(c,540,720,1.0+.05*k)
    char(c,'mora',540,1540,1.95,'worried' if not off else ('happy' if k<3 else 'angry'),m('MORA'),t,(0,0),
         hands=((-200,-150),(230,-470)) if off else ((-200,-150),(120,-360)),
         front=(lambda c,hl,hr:maskobj(c,hr[0]+20,hr[1]-40,.5,15)) if off else MASK)
    c.restore(); sparkles(c,t,540,700,560,10); vig(c,160,'#2A0A3A')

def handsT(c,u,d,t,m,L):
    k=lt(t,L)
    c.save(); cam(c,540,1150,1.25); dressroom(c)
    char(c,'mora',320,1700,.78,'happy',0,t,(.6,0))
    char(c,'granada',560,1700,.82,'happy',0,t,(.6,0))
    char(c,'tomate',830,1700,.84,'worried' if k<1.4 else 'laugh',m('TOMÁS'),t,(-.6,-.2),variant='audif',hands=((-200,-150),(200,-470)))
    c.restore(); vig(c,170,'#14040F')

def plan(c,u,d,t,m,L):
    k=lt(t,L)
    c.save(); cam(c,600,1150,1.4+.03*k); dressroom(c)
    char(c,'granada',450,1700,.86,'smug',m('GIANNA'),t,(.6,0),hands=((-230,-150),(250,-420)))
    char(c,'tomate',830,1700,.84,'happy',0,t,(-.6,0),variant='audif')
    c.restore()
    if k>2.6:
        b=back((k-2.6)/.4); c.save(); c.translate(540,560); c.scale(b,b)
        fo(c,skia.Path().addRoundRect(R(-260,-70,520,140),30,30),'#C4123F',7); text(c,'MAÑANA: LA FINAL',0,20,'title',60,'#FFFFFF',maxw=480); c.restore()
    vig(c,170,'#14040F')

def planT(c,u,d,t,m,L):
    k=lt(t,L)
    close_bg(c,t,'#2F6E8F','#061420')
    c.save(); cam(c,540,720,1.0+.04*k)
    char(c,'tomate',540,1540,1.95,'smug' if k<1.5 else 'happy',m('TOMÁS'),t,(0,0),variant='audif',hands=((-200,-150),(240,-470)))
    c.restore()
    for i in range(4):
        c.drawPath(path2([(-40,400+i*120),(180,380+i*120+30*sin(t*3+i)),(260,420+i*120)]),P(['#E8343A','#FFD23C','#5AB8F0','#8CC63F'][i],sw=14))
    vig(c,190,'#02030F')

def pact(c,u,d,t,m,L):
    k=lt(t,L)
    c.drawRect(R(0,0,W,H),P(None,sh=rad(540,1000,1100,['#6A2C9A','#14082A'])))
    glow(c,540,1000,600,int(90*ease(k/1.5)),'#FFD23C')
    handstack(c,t,k)
    if k>1.4: sparkles(c,t,540,1000,520,12)
    vig(c,170,'#05000F')

def pact2(c,u,d,t,m,L):
    k=lt(t,L)
    close_bg(c,t,'#FF8AC8','#6A2C9A')
    c.save(); cam(c,540,720,1.0+.05*k); char(c,'mora',540,1540,1.95,'happy',m('MORA'),t,(0,0),hands=((-200,-150),(240,-500))); c.restore()
    sparkles(c,t,540,700,560,10); vig(c,160,'#2A0A3A')

def pact3(c,u,d,t,m,L):
    k=lt(t,L)
    close_bg(c,t,'#FFD27A','#7A3A10')
    c.save(); cam(c,540,720,1.0+.05*k); char(c,'granada',540,1540,1.95,'happy',m('GIANNA'),t,(0,0),hands=((-240,-500),(230,-150))); c.restore()
    sparkles(c,t,540,700,560,10); vig(c,160,'#2A0A04')

def sing_sc(c,u,d,t,m,L):
    k=lt(t,L)
    c.save(); cam(c,540,1100,1.15+.02*k); dressroom(c)
    char(c,'granada',230,1700,.8,'love',0,t,(.6,-.2))
    char(c,'mora',540,1700,.86,'happy',m('MORA'),t,(0,-.3),hands=ukehands(t,1),front=UKE(t,1))
    char(c,'tomate',860,1700,.84,'love',0,t,(-.6,-.2),variant='audif')
    c.restore(); musicnotes(c,t,540,900,6,'#FFF6C0'); sparkles(c,t,540,900,500,8)
    vig(c,150,'#14040F')

def office5(c,u,d,t,m,L):
    k=lt(t,L); a=ease((k-1.2)/1.0)
    c.save(); cam(c,700,1050,1.15+.03*k); office_bg(c,1)
    machine(c,900,1250,1.0,t,1)
    char(c,'maracuya',520,1520,.92,'smug' if k<2 else 'evil',0,t,(1,-.3),hands=((-200,-150),(250,-420)),front=lambda c,hl,hr:regdoc(c,hr[0]+40,hr[1]-130,.32*max(.05,a),10))
    c.restore()
    dark(c,640,950,700,160); glow(c,620,800,400,int(70*a),'#FFD23C')

def stamp(c,u,d,t,m,L):
    k=lt(t,L); hit=k>1.6
    c.drawRect(R(0,0,W,H),P(None,sh=rad(540,800,1100,['#4A2A10','#0A0402'])))
    sh=10*sin(t*50)*max(0,1-(k-1.6)/.4) if hit else 0
    c.save(); c.translate(sh,0); regdoc(c,440,760,1.1,-2,1 if hit else 0); c.restore()
    if not hit: stampobj(c,580,800-500*(1-ease(k/1.6)),1.2)
    else:
        b=back((k-1.6)/.3); c.save(); c.translate(460,1010); c.rotate(-14); c.scale(b,b)
        fo(c,skia.Path().addRoundRect(R(-210,-56,420,112),12,12),C('#FFFFFF',0),10,C('#C4123F')); text(c,'APROBADO',0,26,'title',72,'#C4123F'); c.restore()
    c.save(); c.translate(870,1320); c.scale(.6,.6); char(c,'maracuya',0,0,1,'laugh' if hit else 'evil',m('MARACUYÁ'),t,(-.7,-.3),hands=((-230,-200),(230,-360))); c.restore()
    vig(c,180,'#0A0402')

def end(c,u,d,t,m,L):
    c.save(); cam(c,540,1050,1.0+.03*u); dressroom(c)
    char(c,'mora',300,1640,.86,'angry',0,t,(.6,-.2))
    char(c,'granada',560,1640,.88,'angry',0,t,(.6,-.2))
    char(c,'tomate',820,1640,.84,'angry',0,t,(-.6,-.2),variant='audif')
    c.restore(); c.drawRect(R(0,0,W,H),P(C('#0A0A20',110)))
    vig(c,200,'#02030F')
    k=back(u/.4); c.save(); c.translate(540,330); c.scale(k,k); text(c,'¿PODRÁN GANARLE',0,0,'title',96,'#FFFFFF','#1A0614',24,maxw=980); text(c,'JUNTAS?',0,130,'title',126,'#FFD23C','#1A0614',30,maxw=980); c.restore()
    w=u-1.5
    if w>0:
        k=back(w/.4)*(1+.03*sin(t*6)); c.save(); c.translate(540,1395); c.scale(k,k); fo(c,skia.Path().addRoundRect(R(-460,-78,920,156),78,78),P(None,sh=lin(0,-78,0,78,['#B86AE6','#6A2C9A'])),10,C('#FFFFFF')); text(c,'Comenta ALIADAS',0,32,'title',96,'#FFFFFF','#2A0A40',12,maxw=820); c.restore()
        text(c,'para el CAPÍTULO 6',540,1555,'title',78,'#FFE9A8','#1A0614',20)

S=dict(hook=hook,tease=tease,title=title,door=door,doorT=doorT,doorG=doorG,brew=brew,why=why,secret=secret,flash=flash,flashM=flashM,sign=sign,
       stagefail=stagefail,secret2=secret2,tapes=tapesG,tomasT=tomasT,twist=twist,contract=contract,contract2=contract2,gcry=gcry,
       hands=hands_sc,handsT=handsT,plan=plan,planT=planT,pact=pact,pact2=pact2,pact3=pact3,sing=sing_sc,office=office5,stamp=stamp,end=end)
