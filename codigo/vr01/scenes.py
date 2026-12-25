# Escenas de La Voz Robada - Capítulo 1: La canción. Cada escena: f(c, u=tiempo en escena, d=duración, t=tiempo global, m=boca(personaje), L=línea)
# Fondos nuevos de la serie (mercado, cuarto de Mora, escenario, Estudios Granada); los guardias coco y el pueblo vienen del motor común.
from base import *
import importlib.util, os
_d=os.path.dirname(os.path.abspath(__file__))
def _load(n,p):
    sp=importlib.util.spec_from_file_location(n,os.path.join(_d,'..',p,'scenes.py')); m=importlib.util.module_from_spec(sp); sp.loader.exec_module(m); return m
c3=_load('cap03_scenes','cap03')
town_bg,ground=c3.town_bg,c3.ground
def lt(t,L): return t-L['t0']
def glow(c,x,y,r,a=60,col='#FF7A1A'):
    c.drawRect(R(0,0,W,H),P(None,sh=rad(x,y,r,[C(col,a),C(col,0)])))
def bigt(c,y,k=1): bigtitle(c,y,'LA VOZ','ROBADA',k)

# ---------- utilería ----------
def uke(c,x,y,s=1,rot=-32):
    # ukelele de Mora (en coordenadas del cuerpo)
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s)
    fo(c,skia.Path().addRoundRect(R(-14,-300,28,230),8,8),'#7A4A22',5)
    fo(c,skia.Path().addRoundRect(R(-24,-340,48,50),10,10),'#5A3416',5)
    for i in range(4): c.drawLine(-6+4*i,-300,-6+4*i,40,P(C('#F2F2F2',200),sw=2))
    q=smooth([(0,-90),(58,-70),(62,-20),(40,10),(78,50),(70,110),(0,130),(-70,110),(-78,50),(-40,10),(-62,-20),(-58,-70)])
    fo(c,q,P(None,sh=lin(-70,-90,70,130,['#F2B866','#C8822E'])),6); ell(c,0,10,20,20,P('#3A1F0E')); c.drawLine(-30,80,30,80,P('#5A3416',sw=8))
    c.restore()
def UKE(t,strum=1):
    return lambda c,hl,hr:uke(c,20,-190,.95,-58)
def ukehands(t,strum=1): return ((-235,-330),(50+18*sin(t*14)*strum,-160))
def hatc(c,x,y,s=1,coins=3):
    c.save(); c.translate(x,y); c.scale(s,s)
    fo(c,oval(0,0,110,26),'#6B4A2A',6); fo(c,smooth([(-62,-4),(-56,-60),(0,-74),(56,-60),(62,-4),(0,6)]),'#8A6236',6)
    for i in range(coins): ell(c,-40+i*30,-70-(i%2)*10,16,10,P('#FFD23C')); c.drawOval(skia.Rect(-56+i*30,-80-(i%2)*10,-24+i*30,-60-(i%2)*10),P(OUT,sw=3))
    c.restore()
def notebook(c,x,y,s=1,rot=0,open_=0):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s)
    if not open_:
        fo(c,skia.Path().addRoundRect(R(-80,-100,160,200),10,10),P(None,sh=lin(0,-100,0,100,['#FF7AAE','#C4307A'])),6)
        for i in range(6): ell(c,-80,-80+i*32,8,8,P('#E0E0E8')); c.drawCircle(-80,-80+i*32,8,P(OUT,sw=3))
        q=skia.Path(); q.moveTo(0,-10); q.cubicTo(-40,-40,-20,-70,0,-45); q.cubicTo(20,-70,40,-40,0,-10); c.drawPath(q,P('#FFFFFF'))
        ell(c,18,40,9,7,P('#FFFFFF')); c.drawLine(26,40,26,10,P('#FFFFFF',sw=4))
    c.restore()
def mic(c,x,y,s=1,rot=0):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s)
    fo(c,skia.Path().addRoundRect(R(-14,-10,28,120),10,10),'#2A2A34',5); fo(c,oval(0,-40,38,44),P(None,sh=lin(0,-84,0,4,['#F2F2F8','#9A9AB0'])),5)
    for i in range(4): c.drawLine(-30,-62+i*14,30,-62+i*14,P(C('#5A5A6A',140),sw=3))
    c.restore()
def recorder(c,x,y,s=1,on=1,t=0):
    c.save(); c.translate(x,y); c.scale(s,s)
    fo(c,skia.Path().addRoundRect(R(-50,-70,100,140),14,14),'#3A3A4A',5); ell(c,0,-20,28,28,P('#1A1A22')); ell(c,0,-20,12,12,P('#5A5A6A'))
    if on and (t*2)%1<.6: ell(c,30,40,10,10,P('#FF2A2A')); ell(c,30,40,22,22,P(C('#FF2A2A',80),blur=8))
    c.restore()
def coin(c,x,y,s=1):
    ell(c,x,y,22*s,22*s,P(OUT)); ell(c,x,y,17*s,17*s,P('#FFD23C')); text(c,'$',x,y+9*s,'title',26*s,'#C98A00')
def musicnotes(c,t,x0=540,y0=900,n=6,col='#FFFFFF'):
    for i in range(n):
        u=(t*.45+i/n)%1; x=x0-300+(i*137)%600+40*sin(t*2+i); y=y0-u*520; a=int(235*(1-u))
        ell(c,x,y,20,15,P(C(col,a))); c.drawLine(x+18,y,x+18,y-60,P(C(col,a),sw=6))
        if i%2: c.drawLine(x+18,y-60,x+44,y-46,P(C(col,a),sw=6))
def limo2(c,x,y,s=1):
    c.save(); c.translate(x,y); c.scale(s,s)
    q=skia.Path(); q.moveTo(-460,0); q.lineTo(-460,-120); q.cubicTo(-440,-160,-360,-170,-290,-170); q.lineTo(-200,-262); q.lineTo(200,-262); q.lineTo(280,-170); q.cubicTo(390,-170,450,-150,460,-100); q.lineTo(460,0); q.close()
    fo(c,q,P(None,sh=lin(0,-262,0,0,['#4A4A5A','#0E0E16'])),8)
    for x0,x1 in((-180,-20),(0,180)): fo(c,poly([(x0,-170),(x0+(20 if x0<0 else 0),-242),(x1-(20 if x1>0 else 0),-242),(x1,-170)]),'#1C2638',6)
    c.drawLine(-460,-90,460,-90,P('#FFD23C',sw=8)); text(c,'G',0,-112,'title',60,'#FFD23C')
    for wx in(-290,300): ell(c,wx,0,72,72,P(OUT)); ell(c,wx,0,54,54,P('#2A2A34')); ell(c,wx,0,22,22,P('#D0D0E0'))
    ell(c,440,-110,18,14,P('#FFF3B0')); c.restore()
def tvset(c,x,y,s,inner,t):
    c.save(); c.translate(x,y); c.scale(s,s)
    fo(c,skia.Path().addRoundRect(R(-300,-220,600,420),30,30),'#3A2A2A',8)
    c.save(); c.clipPath(skia.Path().addRoundRect(R(-260,-185,520,350),20,20),True); c.translate(-260,-185); c.scale(520/W,350/H*1.6); c.translate(0,-H*.18); inner(c,t); c.restore()
    c.drawPath(skia.Path().addRoundRect(R(-260,-185,520,350),20,20),P(OUT,sw=6))
    c.drawRect(R(-260,-185,520,350),P(None,sh=lin(0,-185,0,165,[C('#FFFFFF',40),C('#FFFFFF',0)])))
    for sd in(-1,1): c.drawLine(sd*60,-220,sd*150,-340,P(OUT,sw=8))
    fo(c,skia.Path().addRect(R(-120,200,240,40)),'#2A1A1A',6); c.restore()

# ---------- fondos ----------
def awning(c,x,y,w,c1,c2):
    q=skia.Path(); q.moveTo(x,y); q.lineTo(x+w,y); q.lineTo(x+w,y+70)
    n=5
    for i in range(n): q.quadTo(x+w-w*(i+.5)/n,y+110,x+w-w*(i+1)/n,y+70)
    q.close(); c.drawPath(q,P(c1))
    for i in range(n):
        if i%2: c.drawRect(R(x+w*i/n,y,w/n,72),P(c2))
    c.drawPath(q,P(OUT,sw=6))
@cached
def market_bg(c,_=0):
    town_bg.__wrapped__(c,0)
    for x,w,a,b,fr in((-60,360,'#FF5C5C','#FFFFFF','#FF8A2A'),(330,420,'#3FA64A','#FFF3C0','#E8343A'),(780,360,'#5AB8F0','#FFFFFF','#F5D230')):
        for k in(0,1): c.drawLine(x+20+k*(w-40),900,x+20+k*(w-40),1260,P('#6B4520',sw=16))
        awning(c,x,880,w,a,b)
        fo(c,skia.Path().addRect(R(x+10,1120,w-20,140)),'#B07A4A',7)
        for i in range(int(w/50)): ell(c,x+40+i*48,1110-(i%2)*14,26,26,P(OUT)); ell(c,x+40+i*48,1110-(i%2)*14,21,21,P(fr))
    for i in range(10):
        x=40+i*110; y=560+18*sin(i*.9)
        fo(c,poly([(x,y),(x+50,y),(x+25,y+62)]),['#FF5C8A','#FFD23C','#5AB8F0','#8CC63F'][i%4],3)
    fo(c,skia.Path().addRoundRect(R(270,640,540,86),16,16),'#FFF0C8',7); text(c,'MERCADO VILLA JUGOSA',540,700,'title',46,'#7A1E34')
def listeners(c,y,t,s=1,cheer=0,dark=0):
    cols=[('#FF8A2A','#C45A10'),('#F5D230','#C49A10'),('#7AC04A','#3A7A1A'),('#FF9AB8','#C45A7A'),('#E8343A','#9A1218'),('#5AB8F0','#2A78B0')]
    r=random.Random(5)
    for i in range(14):
        x=-30+i*85+r.uniform(-15,15); yy=y+(i%2)*55; a,b=cols[i%len(cols)]
        if dark: a,b='#2A2A40','#14141F'
        jump=abs(sin(t*6+i))*22*cheer
        c.save(); c.translate(x,yy-jump); c.scale(s,s)
        ell(c,0,0,62,66,P(OUT)); ell(c,0,0,56,60,P(None,sh=rad(-15,-20,80,[a,b])))
        if dark: ell(c,-18,-8,10,6,P('#FFF6C0')); ell(c,18,-8,10,6,P('#FFF6C0'))
        else:
            for sd in(-1,1): ell(c,sd*20,-8,9,12,P('#FFFFFF')); ell(c,sd*20,-6,5,7,P('#1A1206'))
            c.drawPath(path2([(-16,18),(0,30),(16,18)]),P(OUT,sw=5))
        c.restore()
@cached
def room_bg(c,_=0):
    c.drawRect(R(-100,-100,W+200,H+200),P(None,sh=lin(0,0,0,1300,['#3A2A5A','#22183A'])))
    for i in range(12): c.drawLine(-100+i*110,-100,-100+i*110,1300,P(C('#4A3A6A',140),sw=30))
    fo(c,skia.Path().addRect(R(120,340,340,380)),'#0A0E2A',9)
    for a,b in((180,420),(300,390),(380,520),(220,600),(420,640)): ell(c,a,b,5,5,P('#FFF6C0'))
    ell(c,360,450,50,50,P('#FFF3C0')); ell(c,380,440,46,46,P('#0A0E2A'))
    c.drawLine(290,340,290,720,P(OUT,sw=10)); c.drawLine(120,530,460,530,P(OUT,sw=10))
    fo(c,skia.Path().addRect(R(640,420,300,220)),'#F2E6C8',7); text(c,'SUEÑA',790,520,'title',56,'#6A2C9A'); text(c,'EN GRANDE',790,590,'title',44,'#E8343A')
    c.drawRect(R(-100,1300,W+200,800),P(None,sh=lin(0,1300,0,1900,['#6B4A3A','#3A2418'])))
    for i in range(7): c.drawLine(-100,1330+i*90,W+100,1330+i*90,P(C('#2A1A10',120),sw=4))
@cached
def stage_bg(c,_=0):
    c.drawRect(R(-100,-100,W+200,H+200),P(None,sh=lin(0,0,0,1400,['#1A0630','#4A0A4A','#8A1A5A'])))
    for i in range(7):
        x=-60+i*200; c.drawPath(poly([(x,-100),(x-180,1400),(x+180,1400)]),P(C('#FFD0F0',22)))
    for i in range(22): ell(c,40+i*48,300+40*sin(i),8,8,P(C('#FFE9A0',200)))
    for sd in(-1,1):
        q=skia.Path(); q.moveTo(540+sd*620,-100); q.lineTo(540+sd*380,-100)
        for i in range(6): q.quadTo(540+sd*(400+i*40),200+i*220,540+sd*(380+i*40),300+i*220)
        q.lineTo(540+sd*620,1500); q.close(); c.drawPath(q,P(None,sh=lin(0,0,0,1500,['#C4123F','#5A0A26'])))
    fo(c,skia.Path().addRoundRect(R(240,520,600,150),30,30),P(None,sh=lin(0,520,0,670,['#FFE27A','#E0A010'])),8)
    text(c,'GIANNA',540,630,'title',104,'#8E0B2E')
    c.drawRect(R(-100,1300,W+200,800),P(None,sh=lin(0,1300,0,1900,['#3A1A3A','#120412'])))
    ell(c,540,1330,560,70,P(C('#FFD0F0',70),blur=20))
@cached
def studio_bg(c,dark=0,sign=1):
    c.drawRect(R(-100,-100,W+200,H+200),P(None,sh=lin(0,0,0,1250,['#7A8AA8','#C8CCD8'] if dark else ['#FFB27A','#FFE2B0'])))
    fo(c,skia.Path().addRect(R(110,320,860,940)),P(None,sh=lin(110,0,970,0,['#4A4A64','#2A2A3E'])),9)
    for i in range(4):
        for k in range(5): fo(c,skia.Path().addRect(R(160+k*165,530+i*120,120,85)),'#9AC8E8' if not dark else '#5A6A88',5)
    if sign:
        fo(c,skia.Path().addRoundRect(R(180,370,720,120),20,20),P(None,sh=lin(0,370,0,490,['#FFE27A','#E0A010'])),8)
        text(c,'ESTUDIOS GRANADA',540,454,'title',70,'#8E0B2E',maxw=680)
    fo(c,skia.Path().addRect(R(410,1000,260,260)),'#1A1A26',8); c.drawLine(540,1000,540,1260,P('#4A4A64',sw=6))
    for sd in(-1,1): ell(c,540+sd*40,1140,8,8,P('#FFD23C'))
    c.drawRect(R(-100,1250,W+200,800),P(None,sh=lin(0,1250,0,1900,['#8A8A98','#4A4A58'] if not dark else ['#4A4A5A','#22222E'])))
    fo(c,skia.Path().addRect(R(380,1250,320,40)),'#C4123F',5)

# ---------- escenas ----------
def tvinner(c,t):
    stage_bg(c,0)
    char(c,'granada',540,1500,.95,'smug',0,t,(0,.1),hands=((-230,-150),(200,-420)),front=lambda c,hl,hr:mic(c,hr[0],hr[1]-20,1.1,-15))

def hook(c,u,d,t,m,L):
    k=lt(t,L); sh=8*sin(t*40)*max(0,1-k/.6)
    close_bg(c,t,'#7A2AAA','#14042A')
    glow(c,540,700,900,70,'#5AB8F0')
    c.save(); cam(c,540,720,1.0+.05*k,sh,0)
    char(c,'mora',540,1540,1.95,'angry' if k<1.2 else 'cry',m('MORA'),t,(0,-.1),hands=((-260,-560),(260,-560)))
    c.restore(); vig(c,190,'#05000F')
    if k<.35: lines(c,t,'#FFFFFF',int(90*(1-k/.35)))

def tease(c,u,d,t,m,L):
    k=lt(t,L)
    c.save(); cam(c,540,1000,1.0+.03*k); stage_bg(c,0)
    char(c,'granada',540,1400,.8,'smug',0,t,(0,.1),hands=((-230,-150),(200,-420)),front=lambda c,hl,hr:mic(c,hr[0],hr[1]-20,1.1,-15))
    c.restore()
    listeners(c,1760,t,1.3,1,dark=1)
    c.save(); cam(c,540,1000,1.0+.03*k)
    char(c,'maracuya',900,1900,1.3,'evil',0,t,(-.6,-.3),hands=((-200,-150),(240,-300)))
    c.restore(); musicnotes(c,t,540,900,5,'#FFE9A0'); vig(c,190,'#05000F')

def title(c,u,d,t,m,L):
    c.save(); cam(c,540,820,1.1); stage_bg(c,0); c.restore(); c.drawRect(R(0,0,W,H),P(C('#0B0620',140)))
    a=back(u/.45); b=back((u-.15)/.45)
    char(c,'maracuya',860+500*(1-a),1390,.95,'evil',0,t,(-.7,0))
    char(c,'granada',225-500*(1-a),1400,.95,'smug',0,t,(.7,0),hands=((-230,-150),(200,-420)),front=lambda c,hl,hr:mic(c,hr[0],hr[1]-20,1.1,-15))
    char(c,'mora',545,1450,1.2,'angry',0,t,(0,.2))
    bigt(c,400,max(.01,b))
    k=ease((u-.9)/.3)
    if k>0:
        c.save(); c.translate(540,680); c.scale(k,k); fo(c,skia.Path().addRoundRect(R(-420,-52,840,104),52,52),'#6A2C9A',8,C('#FFE9A8')); text(c,'CAP. 1: LA CANCIÓN',0,24,'title',64,maxw=770); c.restore()

def market(c,u,d,t,m,L):
    k=lt(t,L)
    ground(c); c.save(); cam(c,540+40*k,1000,1.0+.03*k); market_bg(c,0)
    char(c,'mora',540,1560,.85,'happy',0,t,(0,0),hands=ukehands(t),front=UKE(t))
    hatc(c,760,1600,.9,3+int(k))
    c.restore(); listeners(c,1790,t,1.25,.4); musicnotes(c,t,540,1100,5,'#6A2C9A'); vig(c,110,'#1A0A04')

def sing(c,u,d,t,m,L):
    k=lt(t,L)
    close_bg(c,t,'#FFB8E0','#6A2C9A')
    c.save(); cam(c,540,760,1.0+.04*k)
    char(c,'mora',540,1560,1.55,'love' if (k%3)<1.5 else 'happy',m('MORA'),t,(0,-.2),hands=ukehands(t),front=UKE(t))
    c.restore(); musicnotes(c,t,540,1000,7,'#FFFFFF'); petals(c,t,10,'#FFE0F4'); vig(c,140,'#2A0A3A')

def meetT(c,u,d,t,m,L):
    k=lt(t,L); j=L['id']
    ground(c); c.save(); cam(c,540,1000,1.35+.03*k); market_bg(c,0)
    if j=='m3':
        a=ease(k/1.0); char(c,'tomate',1100-300*a,1580,.9,'shock' if k<1.2 else 'happy',m('TOMÁS'),t,(-.8,0),walk=1 if a<1 else 0,variant='audif',hands=((-200,-150),(160,-300)),front=lambda c,hl,hr:recorder(c,hr[0],hr[1]-40,1.0,0,t))
    else:
        char(c,'tomate',800,1580,.9,'happy',0,t,(-.8,0),variant='audif',hands=((-200,-150),(160,-300)),front=lambda c,hl,hr:recorder(c,hr[0],hr[1]-40,1.0,0,t))
    if j=='m4':
        char(c,'mora',330,1580,.88,'happy',m('MORA'),t,(.8,0),hands=((-200,-150),(240,-330)),front=lambda c,hl,hr:notebook(c,hr[0]+10,hr[1]-60,1.1,8))
    else:
        char(c,'mora',330,1580,.88,'happy' if j!='m3' else 'shock',0,t,(.8,0),hands=ukehands(t,0),front=UKE(t))
    c.restore(); vig(c,120,'#1A0A04')

def meetT2(c,u,d,t,m,L):
    k=lt(t,L)
    ground(c); c.save(); cam(c,620,1000,1.45+.03*k); market_bg(c,0)
    char(c,'mora',330,1580,.88,'love',0,t,(.8,0),hands=((-200,-150),(240,-330)),front=lambda c,hl,hr:notebook(c,hr[0]+10,hr[1]-60,1.1,8))
    char(c,'tomate',800,1580,.9,'happy',m('TOMÁS'),t,(-.8,0),variant='audif',hands=((-200,-150),(-60,-360)),front=lambda c,hl,hr:recorder(c,hr[0],hr[1]-40,1.0,1,t))
    c.restore(); vig(c,120,'#1A0A04')

def book(c,u,d,t,m,L):
    k=lt(t,L)
    c.drawRect(R(0,0,W,H),P(None,sh=rad(540,760,1200,['#FFE0F0','#8A3A9A'])))
    c.save(); c.translate(540,760); s=.95+.04*ease(k/2); c.scale(s,s); c.rotate(-3)
    c.drawRect(R(-400,-470,820,900),P(C('#000000',120),blur=20))
    for sd in(-1,1): fo(c,skia.Path().addRect(R(0 if sd>0 else -400,-470,400,900)),P(None,sh=lin(-400,0,400,0,['#FFFFFF','#F0E8F8'])),7)
    for i in range(14): c.drawLine(-370,-380+i*58,-30,-380+i*58,P(C('#8AB0E8',140),sw=3)); c.drawLine(30,-380+i*58,370,-380+i*58,P(C('#8AB0E8',140),sw=3))
    text(c,'Corazón de mora',-200,-300,'hand',72,'#6A2C9A')
    for i,l in enumerate(('dulce y escondido,','canta en el mercado','lo que nadie','ha oído...')): text(c,l,-200,-170+i*90,'hand',58,'#3A2A5A')
    text(c,'Mis canciones',200,-300,'hand',72,'#E8343A')
    for i,l in enumerate(('1. Corazón de mora','2. Lluvia de verano','3. Volveré a cantar','4. Mi voz es mía')): text(c,l,200,-170+i*90,'hand',54,'#3A2A5A')
    text(c,'- Mora',230,330,'hand',70,'#6A2C9A')
    c.restore()
    char(c,'mora',930,2000,1.2,'love',m('MORA'),t,(-.5,-.4))
    vig(c,140,'#2A0A3A')

def spy(c,u,d,t,m,L):
    k=lt(t,L)
    ground(c); c.save(); cam(c,540,1000,1.0+.02*k); market_bg(c,0)
    char(c,'mora',300,1500,.6,'happy',0,t,(0,0),hands=ukehands(t),front=UKE(t))
    limo2(c,640,1700,1.0)
    c.save(); c.clipPath(skia.Path().addRect(R(462,1460,156,70)),True); c.drawRect(R(462,1460,156,70),P('#1C2638'))
    char(c,'maracuya',545,1640,.4,'evil',0,t,(-1,0)); c.restore()
    c.restore()
    vig(c,140,'#1A0A04')

def spyM(c,u,d,t,m,L):
    k=lt(t,L)
    close_bg(c,t,'#4A1A5A','#0A0410')
    c.save(); cam(c,540,720,1.0+.05*k)
    char(c,'maracuya',540,1540,1.95,'evil' if k<2 else 'laugh',m('MARACUYÁ'),t,(-.4,0),hands=((-230,-200),(250,-430)))
    c.restore(); musicnotes(c,t,540,600,3,'#C9A400'); vig(c,200,'#05000A')

def meetM(c,u,d,t,m,L):
    k=lt(t,L); j=L['id']
    ground(c); c.save(); cam(c,540,1000,1.35+.03*k); market_bg(c,0)
    give=j=='v4' and k>.6
    if give:
        a=ease((k-.6)/.6); x=300+400*a*.5
        char(c,'mora',330,1580,.88,'happy',m('MORA'),t,(.8,0),hands=((-200,-150),(240+120*a,-330)),front=lambda c,hl,hr:notebook(c,hr[0]+10,hr[1]-60,1.1,8))
    else:
        char(c,'mora',330,1580,.88,'shock' if j=='v3' else 'happy',m('MORA'),t,(.8,0),hands=ukehands(t,0),front=UKE(t))
    char(c,'maracuya',780,1580,.92,'smug',m('MARACUYÁ'),t,(-.8,0),hands=((-200,-150),(150,-300)))
    c.restore(); vig(c,120,'#1A0A04')

def meetM2(c,u,d,t,m,L):
    k=lt(t,L)
    ground(c); c.save(); cam(c,600,1000,1.4+.03*k); market_bg(c,0)
    char(c,'mora',330,1580,.88,'sad' if k>2.5 else 'happy',0,t,(.8,0),hands=((-200,-150),(240,-300)))
    char(c,'maracuya',780,1580,.92,'evil',m('MARACUYÁ'),t,(-.8,0),hands=((-200,-330),(160,-300)),front=lambda c,hl,hr:notebook(c,hl[0]-10,hl[1]-60,1.0,-8))
    if k>3:
        a=min(1,(k-3)/.6); x=780-220*.92+(-160)*a; y=1580-330*.92-300*sin(pi*a)+ (240*a)
        coin(c,x,y,1.4)
    c.restore(); vig(c,120,'#1A0A04')

def limo(c,u,d,t,m,L):
    k=lt(t,L); a=ease(k/2.4)
    ground(c); c.save(); cam(c,540,1000,1.0); market_bg(c,0)
    limo2(c,640+900*a,1700,1.0)
    char(c,'mora',300+80*a,1620,.75,'shock',0,t,(1,0),walk=1 if a>.3 else 0,hands=((-200,-150),(260,-400)))
    c.restore()
    if k<.6: pass
    vig(c,140,'#1A0A04')

def gone(c,u,d,t,m,L):
    k=lt(t,L)
    close_bg(c,t,'#5AB8F0','#14223A')
    c.save(); cam(c,540,720,1.0+.05*k)
    char(c,'mora',540,1540,1.95,'cry',m('MORA'),t,(.4,-.2),hands=((-260,-200),(290,-560)))
    c.restore(); vig(c,190,'#02030F')

def tv(c,u,d,t,m,L):
    k=lt(t,L)
    c.save(); cam(c,540,1000,1.0+.04*k); room_bg(c,0)
    fo(c,skia.Path().addRect(R(560,1130,460,190)),'#6B4A2A',7)
    tvset(c,790,890,.75,tvinner,t)
    char(c,'mora',300,1600,.85,'neutral',0,t,(.8,-.2),hands=((-200,-150),(240,-330)))
    c.restore(); glow(c,790,890,600,60,'#FF7AC0'); vig(c,180,'#05000F')

def tvG(c,u,d,t,m,L):
    k=lt(t,L)
    c.save(); cam(c,540,1000,1.25+.03*k); stage_bg(c,0)
    char(c,'granada',540,1500,.95,'smug' if k<1.5 else 'happy',m('GIANNA'),t,(0,.1),hands=((-230,-420),(200,-420)),front=lambda c,hl,hr:mic(c,hr[0],hr[1]-20,1.1,-15))
    c.restore(); listeners(c,1790,t,1.3,1,dark=1)
    for i in range(10):
        r=random.Random(i+int(t*3));
        if r.random()<.4: ell(c,r.uniform(0,W),r.uniform(1600,1900),20,20,P(C('#FFFFFF',150),blur=6))
    vig(c,170,'#05000F')
    # marco de TV encima
    c.drawRect(R(0,0,W,40),P('#3A2A2A')); c.drawRect(R(0,H-40,W,40),P('#3A2A2A'))
    text(c,'EN VIVO',150,250,'title',56,'#FFFFFF','#C4123F',14); ell(c,60,232,14,14,P('#FF2A2A'))

def tvsing(c,u,d,t,m,L):
    k=lt(t,L)
    c.save(); cam(c,540,1000,1.0+.06*k); room_bg(c,0)
    fo(c,skia.Path().addRect(R(560,1130,460,190)),'#6B4A2A',7)
    tvset(c,790,890,.75,tvinner,t)
    char(c,'mora',300,1600,.85,'shock',0,t,(.8,-.2),hands=((-200,-480),(240,-480)))
    c.restore(); glow(c,790,890,600,60,'#FF7AC0'); musicnotes(c,t,790,900,4,'#FFE9A0'); vig(c,180,'#05000F')

def studio(c,u,d,t,m,L):
    k=lt(t,L); a=ease(k/2)
    c.save(); cam(c,540,950,1.0+.03*k); studio_bg(c,0)
    char(c,'mora',150+250*a,1640,.75,'angry',0,t,(1,0),walk=1 if a<1 else 0)
    c.restore(); vig(c,120,'#1A0A04')

def door(c,u,d,t,m,L):
    k=lt(t,L)
    c.save(); cam(c,540,1000,1.3+.03*k); studio_bg(c,0,0)
    char(c,'coco',380,1520,.7,'angry',0,t,(1,0)); char(c,'coco',720,1520,.7,'angry',0,t,(-1,0))
    char(c,'mora',540,1660,.85,'angry',m('MORA'),t,(0,-.2),hands=((-200,-150),(250,-450)))
    c.restore(); vig(c,120,'#1A0A04')

def doorM(c,u,d,t,m,L):
    k=lt(t,L)
    c.save(); cam(c,560,1000,1.4+.03*k); studio_bg(c,0,0)
    char(c,'coco',330,1520,.7,'angry',0,t,(1,0))
    char(c,'maracuya',560,1510,.75,'laugh' if k>3 else 'smug',m('MARACUYÁ'),t,(0,.2),hands=((-200,-150),(250,-450 if k>3 else -300)))
    char(c,'coco',790,1520,.7,'angry',0,t,(-1,0))
    char(c,'mora',560,1700,.9,'shock',0,t,(0,-.6),flip=-1)
    c.restore(); vig(c,120,'#1A0A04')

def thrown(c,u,d,t,m,L):
    k=lt(t,L); a=ease(k/1.2)
    c.save(); cam(c,540,1000,1.15); studio_bg(c,1,0)
    char(c,'coco',440,1560,.75,'angry',0,t,(1,0),hands=((-180,-150),(260,-300)))
    char(c,'coco',760,1560,.75,'angry',0,t,(-1,0),flip=-1,hands=((-180,-150),(260,-300)))
    char(c,'mora',600-260*a,1680+20*a,.85,'cry',0,t,(1,-.3),tilt=-25*a*(1-a)*4,hands=((-260,-400),(260,-400)))
    c.restore(); rain(c,t,110,120); vig(c,170,'#02030F')

def alone(c,u,d,t,m,L):
    k=lt(t,L)
    close_bg(c,t,'#3A4A6A','#0A0E1A')
    c.save(); cam(c,540,720,1.0+.04*k)
    char(c,'mora',540,1540,1.95,'cry',m('MORA'),t,(0,.3),hands=((-200,-150),(200,-150)))
    c.restore(); rain(c,t,120,140); vig(c,200,'#02030F')

def tomas(c,u,d,t,m,L):
    k=lt(t,L); j=L['id']; a=ease(k/1.2) if j=='e1' else 1
    c.save(); cam(c,540,1000,1.3+.02*k); studio_bg(c,1,0)
    char(c,'mora',340,1600,.85,'cry' if j=='e1' and k<2 else 'shock',0,t,(.8,-.2))
    tx=1000-210*a
    char(c,'tomate',tx,1600,.88,'sad' if j=='e1' else 'angry',m('TOMÁS'),t,(-.8,0),walk=1 if a<1 else 0,variant='audif',hands=((-200,-150),(-120,-330)),front=lambda c,hl,hr:None)
    c.restore()
    c.save(); cam(c,540,1000,1.3+.02*k)
    umb(c,tx-140*.88-40,1600-300*.88)
    c.restore()
    rain(c,t,110,120); vig(c,170,'#02030F')

def tomas2(c,u,d,t,m,L):
    k=lt(t,L)
    c.save(); cam(c,560,1000,1.5+.03*k); studio_bg(c,1,0)
    char(c,'mora',380,1600,.85,'shock',m('MORA'),t,(.8,-.1),hands=((-200,-150),(240,-420)))
    char(c,'tomate',750,1600,.88,'sad',0,t,(-.8,0),variant='audif')
    umb(c,620,1330)
    c.restore(); rain(c,t,110,120); vig(c,170,'#02030F')

def reveal(c,u,d,t,m,L):
    k=lt(t,L)
    if k<1.2:
        close_bg(c,t,'#C4231C','#1A0204'); c.save(); cam(c,540,720,1.0+.05*k)
        char(c,'tomate',540,1540,1.95,'angry',m('TOMÁS'),t,(0,0),variant='audif'); c.restore(); vig(c,200,'#05000A'); return
    close_bg(c,t,'#D0105A','#1A0010'); s=1.0+.08*ease((k-1.2)/1.5)
    c.save(); cam(c,540,720,s,6*sin(t*40)*max(0,1-(k-1.2)/.5),0)
    char(c,'granada',540,1540,1.95,'shock',0,t,(0,0),hands=((-230,-150),(200,-420)),front=lambda c,hl,hr:mic(c,hr[0],hr[1]-20,1.1,-15))
    c.restore(); vig(c,200,'#05000A')
    if k<1.5: lines(c,t,'#FFFFFF',int(100*(1-(k-1.2)/.3)))
    if k>1.5:
        a=back((k-1.5)/.35)
        c.save(); c.translate(540,330); c.rotate(-8); c.scale(a,a); fo(c,skia.Path().addRoundRect(R(-330,-70,660,130),20,20),C('#FFFFFF',0),12,C('#FFD23C')); text(c,'¿PLAYBACK?',0,40,'title',110,'#FFD23C','#1A0614',20); c.restore()

def end(c,u,d,t,m,L):
    c.save(); cam(c,540,1000,1.0+.03*u); stage_bg(c,0)
    char(c,'granada',540,1300,.55,'worried',0,t,(0,0),front=lambda c,hl,hr:mic(c,hr[0],hr[1]-20,1.1,-15))
    char(c,'mora',250,1640,.9,'angry',0,t,(.6,-.3))
    char(c,'tomate',830,1640,.9,'angry',0,t,(-.6,-.3),variant='audif')
    c.restore(); c.drawRect(R(0,0,W,H),P(C('#0A0A20',120)))
    vig(c,200,'#02030F')
    k=back(u/.4); c.save(); c.translate(540,330); c.scale(k,k); text(c,'¿QUIÉN CANTA',0,0,'title',110,'#FFFFFF','#1A0614',26,maxw=980); text(c,'DE VERDAD?',0,135,'title',126,'#FFD23C','#1A0614',30,maxw=980); c.restore()
    w=u-1.5
    if w>0:
        k=back(w/.4)*(1+.03*sin(t*6)); c.save(); c.translate(540,1395); c.scale(k,k); fo(c,skia.Path().addRoundRect(R(-420,-78,840,156),78,78),P(None,sh=lin(0,-78,0,78,['#B86AE6','#6A2C9A'])),10,C('#FFFFFF')); text(c,'Comenta VOZ',0,32,'title',100,'#FFFFFF','#2A0A40',12,maxw=760); c.restore()
        text(c,'para el CAPÍTULO 2',540,1555,'title',78,'#FFE9A8','#1A0614',20)

S=dict(hook=hook,tease=tease,title=title,market=market,sing=sing,meetT=meetT,meetT2=meetT2,book=book,spy=spy,spyM=spyM,meetM=meetM,meetM2=meetM2,
       limo=limo,gone=gone,tv=tv,tvG=tvG,tvsing=tvsing,shock=hook,studio=studio,door=door,doorM=doorM,thrown=thrown,alone=alone,
       tomas=tomas,tomas2=tomas2,reveal=reveal,end=end)
