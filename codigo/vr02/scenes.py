# Escenas de La Voz Robada - Capítulo 2: El cuaderno. Reutiliza fondos y utilería del Cap. 1 (vr01/scenes.py).
# Nuevos: pasillo de noche (hall_bg), oficina de Maracuyá (office_bg), máquina de voces, cintas, nota de Gianna.
from base import *
import importlib.util, os
_d=os.path.dirname(os.path.abspath(__file__))
def _load(n,p):
    sp=importlib.util.spec_from_file_location(n,os.path.join(_d,'..',p,'scenes.py')); m=importlib.util.module_from_spec(sp); sp.loader.exec_module(m); return m
v1=_load('vr01_scenes','vr01')
globals().update({k:v for k,v in vars(v1).items() if not k.startswith('__') and k not in('S',)})

def dark(c,x,y,r,a=225,col='#03040C'):
    # oscuridad con el círculo de la linterna
    c.drawRect(R(0,0,W,H),P(None,sh=rad(x,y,r,[C(col,0),C(col,30),C(col,a)],[0,.55,1])))
def nightsky(c):
    c.drawRect(R(-100,-100,W+200,420),P(None,sh=lin(0,-100,0,320,['#060A24','#1A2250'])))
    for a,b in((90,120),(260,60),(420,180),(610,90),(800,150),(980,70),(150,250),(900,260)): ell(c,a,b,5,5,P('#FFF6C0'))
    ell(c,820,160,62,62,P('#FFF3C0')); ell(c,846,148,56,56,P('#1A2250'))
def ntstudio(c,lit=None,sign=1):
    c.drawRect(R(-800,1700,W+1600,1600),P('#22222E')); studio_bg(c,1,sign); nightsky(c)
    c.drawRect(R(-800,-800,W+1600,H+1800),P(C('#08103A',120)))
    if lit is not None:
        k,i=lit; x,y=160+k*165,530+i*120
        fo(c,skia.Path().addRect(R(x,y,120,85)),P(None,sh=lin(0,y,0,y+85,['#FFE9A0','#FFB24A'])),5)
        glow(c,x+60,y+42,260,60,'#FFD27A')
def gianna_win(c,t,emo='sad'):
    x,y=160+3*165,530
    c.save(); c.clipPath(skia.Path().addRect(R(x,y,120,85)),True)
    char(c,'granada',x+60,y+205,.38,emo,0,t,(0,.6))
    c.restore(); c.drawRect(R(x,y,120,85),P(OUT,sw=5))
def plant(c,x,y,s=1):
    c.save(); c.translate(x,y); c.scale(s,s)
    for a in range(-4,5):
        q=skia.Path(); q.moveTo(0,-160); q.quadTo(a*40,-330,a*70,-300-abs(a)*20); q.quadTo(a*30,-260,0,-160)
        fo(c,q,P(None,sh=lin(0,-400,0,-160,['#4FA64A','#1E5A2A'])),5)
    fo(c,poly([(-110,-170),(110,-170),(80,0),(-80,0)]),P(None,sh=lin(-110,0,110,0,['#D0683A','#8A3A1A'])),7)
    c.restore()
def goldrec(c,x,y,s=1):
    c.save(); c.translate(x,y); c.scale(s,s)
    fo(c,skia.Path().addRect(R(-80,-95,160,190)),'#2A1A12',6); c.drawRect(R(-68,-83,136,166),P('#3A0A2A'))
    ell(c,0,-10,52,52,P(None,sh=rad(-15,-25,70,['#FFF0A0','#E0A010','#8A5A00']))); ell(c,0,-10,14,14,P('#8E0B2E'))
    c.drawRect(R(-50,54,100,16),P('#FFD23C')); c.restore()
def hall_bg(c,_=0):
    c.drawRect(R(-800,1700,W+1600,1600),P('#2A0A14')); _hall_bg(c,_)
@cached
def _hall_bg(c,_=0):
    c.drawRect(R(-100,-100,W+200,H+200),P('#2A2A44'))
    fo(c,skia.Path().addRect(R(340,560,400,560)),'#3A3A5A',8)          # pared del fondo
    fo(c,skia.Path().addRect(R(470,760,140,360)),'#1A1A2A',6)          # puerta del fondo
    fo(c,poly([(-100,-100),(340,560),(340,1120),(-100,1900)]),'#33334F',8)
    fo(c,poly([(W+100,-100),(740,560),(740,1120),(W+100,1900)]),'#2C2C46',8)
    fo(c,poly([(-100,1900),(340,1120),(740,1120),(W+100,1900)]),P(None,sh=lin(0,1120,0,1900,['#5A2030','#2A0A14'])),8)
    for x0,x1 in((60,200),(880,1020)):
        fo(c,poly([(x0,600 if x0<500 else 520),(x1,690 if x0<500 else 470),(x1,1150 if x0<500 else 1220),(x0,1280 if x0<500 else 1160)]),'#4A3A2A',6)
    goldrec(c,260,700,.8); goldrec(c,820,700,.8)
    fo(c,skia.Path().addRoundRect(R(410,600,260,70),12,12),'#14141F',5); text(c,'OFICINA',540,650,'title',40,'#FFD23C')
def office_bg(c,open_=0):
    c.drawRect(R(-800,1700,W+1600,1600),P('#2A1008')); _office_bg(c,open_)
@cached
def _office_bg(c,open_=0):
    c.drawRect(R(-100,-100,W+200,H+200),P(None,sh=lin(0,0,0,1300,['#4A2A4A','#2A1430'])))
    for i in range(12): c.drawLine(-100+i*110,-100,-100+i*110,1300,P(C('#5A3A5A',120),sw=24))
    fo(c,skia.Path().addRect(R(90,420,300,320)),'#0A0E2A',9)
    for a,b in((140,480),(250,520),(330,600),(180,650)): ell(c,a,b,5,5,P('#FFF6C0'))
    c.drawLine(240,420,240,740,P(OUT,sw=9)); c.drawLine(90,580,390,580,P(OUT,sw=9))
    for i,x in enumerate((470,650)): goldrec(c,x,520,.75)
    c.drawRect(R(-100,1240,W+200,800),P(None,sh=lin(0,1240,0,1900,['#5A2A20','#2A1008'])))
    # escritorio
    fo(c,skia.Path().addRect(R(60,1060,560,60)),'#6B3A1A',7); fo(c,skia.Path().addRect(R(90,1120,500,180)),'#4A2410',7)
    fo(c,skia.Path().addRect(R(260,1160,160,60)),'#5A2E14',5); ell(c,340,1190,12,8,P('#FFD23C'))
    fo(c,skia.Path().addRoundRect(R(120,1000,100,62),8,8),'#2A2A34',5); ell(c,460,1040,40,20,P('#E0E0E8')); c.drawCircle(460,1040,20,P(OUT,sw=4))
    # cortina / máquina
    if open_:
        fo(c,skia.Path().addRect(R(700,520,420,780)),'#120A18',7)
        machine(c,900,1250,1.0,0)
        for sd in(0,1): fo(c,skia.Path().addRect(R(670+sd*400,420,90,880)),P(None,sh=lin(0,0,90,0,['#C4123F','#5A0A26'])),6)
    else:
        q=skia.Path(); q.moveTo(680,420); q.lineTo(1180,420); q.lineTo(1180,1300)
        for i in range(6): q.quadTo(1180-83*i-41,1330,1180-83*(i+1),1300)
        q.close(); fo(c,q,P(None,sh=lin(680,0,1180,0,['#C4123F','#8A0A2A','#C4123F','#5A0A26'],[0,.4,.7,1])),7)
        for i in range(6): c.drawLine(720+i*80,440,720+i*80,1290,P(C('#3A0010',140),sw=8))
    fo(c,skia.Path().addRect(R(660,400,540,30)),'#C9A400',6)
def reel(c,x,y,r,t,spin=1):
    ell(c,x,y,r+6,r+6,P(OUT)); ell(c,x,y,r,r,P('#C8C8D8')); ell(c,x,y,r*.75,r*.75,P('#3A2A1A'))
    c.save(); c.translate(x,y); c.rotate(t*200*spin)
    for a in range(3): c.rotate(120); ell(c,0,-r*.42,r*.18,r*.18,P('#C8C8D8'))
    c.restore(); ell(c,x,y,r*.14,r*.14,P('#888898'))
def wavef(c,x,y,w,h,t,col,amp=1):
    q=skia.Path(); q.moveTo(x,y)
    for i in range(41):
        xx=x+w*i/40; yy=y+h*amp*sin(i*1.3+t*9)*sin(i*.37+t*3); q.lineTo(xx,yy)
    c.drawPath(q,P(col,sw=5))
def machine(c,x,y,s=1,t=0,on=0):
    c.save(); c.translate(x,y); c.scale(s,s)
    for i in range(6): c.drawPath(path2([(-180+i*60,-40),(-260+i*30,60),(-330+i*40,40)]),P(['#E8343A','#FFD23C','#5AB8F0','#8CC63F'][i%4],sw=8))
    fo(c,skia.Path().addRoundRect(R(-190,-640,380,640),20,20),P(None,sh=lin(-190,0,190,0,['#5A5A6E','#2A2A3A'])),8)
    reel(c,-90,-540,62,t,on); reel(c,90,-540,62,t,on)
    fo(c,skia.Path().addRoundRect(R(-150,-430,300,170),12,12),'#0A1A12',6)
    wavef(c,-130,-345,260,40,t,'#5AFF8A',1 if on else .15)
    for i in range(5): ell(c,-120+i*60,-200,20,20,P(OUT)); ell(c,-120+i*60,-200,15,15,P(['#E8343A','#FFD23C','#5AB8F0','#8CC63F','#FF8A2A'][i]))
    for i in range(4): fo(c,skia.Path().addRoundRect(R(-150+i*78,-140,58,90),6,6),'#1A1A26',4); c.drawRect(R(-140+i*78,-120,38,20),P('#F2E6C8'))
    if on and (t*2)%1<.6: ell(c,160,-600,10,10,P('#FF2A2A')); ell(c,160,-600,22,22,P(C('#FF2A2A',80),blur=8))
    c.restore()
def tape(c,x,y,s,label,rot=0,hl=0):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s)
    fo(c,skia.Path().addRoundRect(R(-170,-105,340,210),16,16),'#2A2A34',7)
    fo(c,skia.Path().addRoundRect(R(-140,-85,280,80),8,8),'#FFF6DC' if not hl else '#FFE27A',5)
    text(c,label,0,-30,'hand',54,'#3A1A44',maxw=250)
    fo(c,skia.Path().addRoundRect(R(-110,10,220,60),30,30),'#14141C',4)
    for sd in(-1,1): ell(c,sd*60,40,22,22,P('#E8E8F0')); ell(c,sd*60,40,9,9,P('#14141C'))
    c.restore()
def paperslip(c,x,y,s=1,rot=0):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s)
    fo(c,poly([(-60,-40),(60,-46),(64,40),(-56,46)]),'#FFFFFF',5)
    for i in range(3): c.drawLine(-40,-18+i*18,40,-18+i*18,P(C('#8E0B2E',160),sw=4))
    c.restore()
def flashlight(c,x,y,s=1,rot=0):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s)
    fo(c,skia.Path().addRoundRect(R(-18,-10,36,110),8,8),'#3A3A4A',5); fo(c,poly([(-30,-50),(30,-50),(18,-10),(-18,-10)]),'#5A5A6A',5); ell(c,0,-52,28,8,P('#FFF6C0'))
    c.restore()
CARD=lambda c,hl,hr:None

# ---------- escenas ----------
def hook(c,u,d,t,m,L):
    k=lt(t,L); sh=10*sin(t*40)*max(0,1-k/.7)
    close_bg(c,t,'#5A1A6A','#0A0410')
    c.save(); cam(c,540,720,1.0+.05*k,sh,0)
    char(c,'maracuya',540,1540,1.95,'angry',m('MARACUYÁ'),t,(0,.1),hands=((-240,-200),(260,-520)),front=lambda c,hl,hr:flashlight(c,hr[0],hr[1]-30,1.6,-20))
    c.restore()
    glow(c,700,400,700,int(70*min(1,k/.3)),'#FFF6C0'); vig(c,200,'#05000F')

def tease(c,u,d,t,m,L):
    k=lt(t,L)
    c.save(); cam(c,540,1180,1.0+.03*k); ntstudio(c,(3,0),0)
    a=ease(k/3)
    char(c,'tomate',300+150*a,1680,.7,'worried',0,t,(1,-.2),walk=1 if a<1 else 0,variant='audif',hands=((-200,-150),(200,-300)),front=lambda c,hl,hr:flashlight(c,hr[0],hr[1]-20,1.2,-70))
    char(c,'mora',130+150*a,1680,.66,'worried',0,t,(1,-.2),walk=1 if a<1 else 0)
    c.restore(); vig(c,190,'#02030F')

def title(c,u,d,t,m,L):
    c.save(); cam(c,540,820,1.1); ntstudio(c,(3,0)); c.restore(); c.drawRect(R(0,0,W,H),P(C('#0B0620',130)))
    a=back(u/.45); b=back((u-.15)/.45)
    char(c,'maracuya',860+500*(1-a),1390,.95,'evil',0,t,(-.7,0))
    char(c,'tomate',225-500*(1-a),1400,.92,'angry',0,t,(.7,0),variant='audif')
    char(c,'mora',545,1450,1.2,'angry',0,t,(0,.2),hands=((-200,-150),(240,-330)),front=lambda c,hl,hr:notebook(c,hr[0]+10,hr[1]-60,1.1,8))
    bigt(c,400,max(.01,b))
    k=ease((u-.9)/.3)
    if k>0:
        c.save(); c.translate(540,680); c.scale(k,k); fo(c,skia.Path().addRoundRect(R(-420,-52,840,104),52,52),'#6A2C9A',8,C('#FFE9A8')); text(c,'CAP. 2: EL CUADERNO',0,24,'title',64,maxw=770); c.restore()

def recap(c,u,d,t,m,L):
    k=lt(t,L)
    c.save(); cam(c,540,1150,1.25+.02*k); studio_bg(c,1,0)
    char(c,'mora',350,1600,.85,'cry',0,t,(.8,-.2))
    char(c,'tomate',790,1600,.88,'sad',0,t,(-.8,0),variant='audif')
    umb(c,660,1330)
    c.restore(); rain(c,t,110,120); c.drawRect(R(0,0,W,H),P(C('#20103A',60))); vig(c,190,'#02030F')
    text(c,'ANTES...',540,300,'title',70,'#FFE9A8','#1A0614',16)

def recap2(c,u,d,t,m,L):
    k=lt(t,L)
    close_bg(c,t,'#3A4A6A','#0A0E1A')
    c.save(); cam(c,540,720,1.0+.04*k)
    char(c,'mora',540,1540,1.95,'worried' if k<1.5 else 'shock',m('MORA'),t,(.3,-.1),hands=((-200,-150),(240,-400)))
    c.restore(); rain(c,t,120,140); vig(c,200,'#02030F')

def recap3(c,u,d,t,m,L):
    k=lt(t,L)
    c.save(); cam(c,600,1120,1.5+.03*k); studio_bg(c,1,0)
    char(c,'mora',390,1600,.85,'shock' if k<2 else 'happy',0,t,(.8,-.1))
    char(c,'tomate',760,1600,.88,'angry' if k<2.5 else 'happy',m('TOMÁS'),t,(-.8,0),variant='audif',hands=((-200,-150),(-80,-400)))
    umb(c,620,1330)
    c.restore(); rain(c,t,110,120); vig(c,170,'#02030F')

def night(c,u,d,t,m,L):
    k=lt(t,L)
    c.save(); cam(c,540,1200,1.15+.03*k); ntstudio(c,None,0)
    char(c,'mora',330,1640,.72,'worried',0,t,(.8,-.3))
    sw=k>2.2
    char(c,'tomate',560,1640,.74,'happy' if sw else 'worried',0,t,(.6,-.3),variant='audif',hands=((-200,-150),(170,-330)),front=lambda c,hl,hr:fo(c,skia.Path().addRoundRect(R(hr[0]-30,hr[1]-50,60,40),6,6),'#FFFFFF',4))
    fo(c,skia.Path().addRoundRect(R(690,1110,60,90),8,8),'#1A1A26',5); ell(c,720,1135,10,10,P('#2AFF6A' if sw else '#FF2A2A'))
    c.restore(); vig(c,200,'#02030F')

def hall(c,u,d,t,m,L):
    k=lt(t,L); a=ease(k/3)
    c.save(); cam(c,540,1180,1.0+.04*k); hall_bg(c,0)
    plant(c,880,1560,.9)
    char(c,'mora',380,1720-60*a,.72-.05*a,'worried',0,t,(.4,-.2),walk=1)
    char(c,'tomate',640,1720-60*a,.74-.05*a,'worried',m('TOMÁS'),t,(-.4,-.2),walk=1,variant='audif',hands=((-200,-150),(150,-330)),front=lambda c,hl,hr:flashlight(c,hr[0],hr[1]-20,1.2,-15))
    c.restore()
    dark(c,540+120*sin(t*1.3),900,600,175)

def hall2(c,u,d,t,m,L):
    k=lt(t,L)
    c.save(); cam(c,540,1160,1.0); hall_bg(c,0)
    plant(c,880,1560,.9)
    gx=540; gs=.35+.1*min(1,k/2)
    char(c,'coco',gx,1180+120*min(1,k/2),gs,'neutral',0,t,(0,.2),walk=1,hands=((-180,-150),(200,-320)),front=lambda c,hl,hr:flashlight(c,hr[0],hr[1]-20,1.3,0))
    char(c,'mora',380,1660,.67,'shock',m('MORA'),t,(.3,-.4),hands=((-200,-150),(250,-520)))
    char(c,'tomate',640,1660,.69,'shock',0,t,(-.2,-.4),variant='audif')
    c.restore()
    dark(c,540,950,640,165)
    glow(c,540,1050,240,int(50+30*sin(t*8)),'#FFF6C0')

def hide(c,u,d,t,m,L):
    k=lt(t,L); a=ease(k/3.6)
    c.save(); cam(c,620,1240,1.2); hall_bg(c,0)
    char(c,'mora',800,1640,.62,'worried',0,t,(-.4,-.6))
    char(c,'tomate',990,1640,.64,'worried',0,t,(-.6,-.6),variant='audif')
    plant(c,880,1700,1.35)
    char(c,'coco',100+560*a,1700,.72,'neutral',0,t,(1,0),walk=1,hands=((-180,-150),(200,-320)),front=lambda c,hl,hr:flashlight(c,hr[0],hr[1]-20,1.3,40))
    c.restore()
    dark(c,300+560*a,1000,680,165)
    if a>.25:
        for i in range(3):
            uu=(t*.7+i/3)%1; text(c,'mmm',260+560*a+40*i,980-uu*200,'hand',50,C('#FFFFFF',int(200*(1-uu))))

def office(c,u,d,t,m,L):
    k=lt(t,L)
    c.save(); cam(c,540,1000,1.0+.03*k); office_bg(c,0)
    char(c,'mora',420,1720,.78,'worried',0,t,(.3,-.3))
    char(c,'tomate',700,1720,.8,'worried',0,t,(-.3,-.3),variant='audif',hands=((-200,-150),(120,-380)),front=lambda c,hl,hr:flashlight(c,hr[0],hr[1]-20,1.2,-30+20*sin(t*1.5)))
    c.restore()
    dark(c,540+260*sin(t*1.2),900,560,225)

def desk(c,u,d,t,m,L):
    k=lt(t,L); a=ease((k-.3)/.8)
    c.save(); cam(c,400,1120,1.4+.03*k); office_bg(c,0)
    char(c,'mora',380,1560,.82,'happy' if a>.5 else 'shock',m('MORA'),t,(0,-.1),hands=((-220,-150),(250,-180-120*a)),front=lambda c,hl,hr:notebook(c,hr[0]+60,hr[1]-60,1.1,10))
    c.restore()
    dark(c,540,800,760,140)
    if a>.4:
        for i in range(8):
            an=i*pi/4+t; r=150+20*sin(t*5+i); ell(c,540+r*cos(an),760+r*sin(an),8,8,P(C('#FFE9A0',200)))

def curtain(c,u,d,t,m,L):
    k=lt(t,L)
    c.save(); cam(c,640,1130,1.3+.02*k); office_bg(c,0)
    char(c,'mora',380,1620,.78,'happy',0,t,(1,-.1),hands=((-200,-150),(240,-330)),front=lambda c,hl,hr:notebook(c,hr[0]+10,hr[1]-60,1.0,8))
    char(c,'tomate',620,1620,.8,'worried',m('TOMÁS'),t,(1,-.3),variant='audif',hands=((-200,-150),(260,-430)),front=lambda c,hl,hr:flashlight(c,hr[0],hr[1]-20,1.2,60))
    c.restore()
    dark(c,700,850,640,165)

def machine_sc(c,u,d,t,m,L):
    k=lt(t,L); op=ease(k/.8)
    c.save(); cam(c,860,950,1.15+.05*k); office_bg(c,1)
    machine(c,900,1250,1.0,t,1)
    if op<1:
        for sd in(-1,1): fo(c,skia.Path().addRect(R(900-250*(1-op) if sd>0 else 650,420,250*(1-op),880)),'#C4123F',6)
    c.restore()
    char(c,'mora',150,1790,.95,'shock',0,t,(.8,-.5))
    char(c,'tomate',940,1790,.97,'shock',0,t,(.8,-.5),variant='audif')
    dark(c,700,800,700,170)
    glow(c,700,700,500,50,'#5AFF8A')

def tapes(c,u,d,t,m,L):
    k=lt(t,L)
    c.drawRect(R(0,0,W,H),P(None,sh=rad(540,760,1200,['#3A3A54','#0E0E18'])))
    fo(c,skia.Path().addRect(R(40,260,1000,30)),'#6B3A1A',5); fo(c,skia.Path().addRect(R(40,1240,1000,30)),'#6B3A1A',5)
    labs=('LUCÍA - PLAZA','ROSITA - BUS 14','PEPE - PARQUE','LULÚ - METRO')
    for i,l in enumerate(labs):
        x=290+(i%2)*500; y=520+(i//2)*450; z=1.25 if (k/1.6)%len(labs)//1==i else 1.15
        tape(c,x,y,z,l,(-4 if i%2 else 4))
    c.save(); c.translate(0,0); c.restore()
    char(c,'tomate',900,2120,1.15,'angry',m('TOMÁS'),t,(-.5,-.5),variant='audif')
    vig(c,170,'#05000A')

def play(c,u,d,t,m,L):
    k=lt(t,L)
    c.drawRect(R(0,0,W,H),P(None,sh=rad(540,700,1100,['#1A3A2A','#020806'])))
    c.save(); c.translate(540,720); c.scale(1.05+.03*k,1.05+.03*k)
    fo(c,skia.Path().addRoundRect(R(-470,-380,940,640),30,30),'#3A3A4A',10)
    fo(c,skia.Path().addRoundRect(R(-420,-330,840,540),16,16),'#04140A',6)
    text(c,'LUCÍA',-230,-240,'title',60,'#5AB8F0')
    wavef(c,-400,-120,340,60,t,'#5AB8F0',1)
    fo(c,poly([(-40,-150),(40,-120),(-40,-90)]),'#FFD23C',4)
    text(c,'GIANNA',230,-240,'title',60,'#FF5C9A')
    wavef(c,60,-120,340,60,t+.3,'#FF5C9A',1)
    text(c,'MÁQUINA DE VOCES',0,120,'title',62,'#5AFF8A',maxw=760)
    c.restore()
    reel(c,230,1160,90,t,1); reel(c,850,1160,90,t,1)
    musicnotes(c,t,540,1100,4,'#5AFF8A'); vig(c,170,'#020806')

def mytape(c,u,d,t,m,L):
    k=lt(t,L); a=ease(k/1.0)
    c.drawRect(R(0,0,W,H),P(None,sh=rad(540,760,1200,['#5A3A7A','#120818'])))
    char(c,'mora',540,1650,1.3,'shock' if k>2 else 'worried',m('MORA'),t,(0,-.6),hands=((-200,-560),(200,-560)),front=lambda c,hl,hr:None)
    tape(c,540,560+60*(1-a),1.5,'MORA - MERCADO',-3,1)
    if k>2.4:
        b=back((k-2.4)/.35); c.save(); c.translate(540,330); c.rotate(-6); c.scale(b,b); text(c,'¡ES MI VOZ!',0,0,'title',100,'#FFD23C','#1A0614',22); c.restore()
    vig(c,170,'#05000A')

def mytape2(c,u,d,t,m,L):
    k=lt(t,L)
    close_bg(c,t,'#C4231C','#1A0204')
    c.save(); cam(c,540,720,1.0+.05*k,5*sin(t*40)*max(0,1-k/.5),0)
    char(c,'mora',540,1540,1.95,'angry',m('MORA'),t,(0,0),hands=((-260,-560),(260,-560)))
    c.restore(); vig(c,200,'#05000A')

def lights(c,u,d,t,m,L):
    k=lt(t,L); on=k>.9
    c.save(); cam(c,620,1160,1.05); office_bg(c,1)
    char(c,'mora',380,1700,.78,'shock' if on else 'worried',0,t,(-.2,-.3),hands=((-200,-150),(240,-330)),front=lambda c,hl,hr:notebook(c,hr[0]+10,hr[1]-60,1.0,8))
    char(c,'tomate',640,1700,.8,'shock' if on else 'worried',0,t,(-.2,-.3),variant='audif')
    c.restore()
    if not on: dark(c,600,800,650,170)
    else:
        c.drawRect(R(0,0,W,H),P(C('#FFF6C0',int(60*max(0,1-(k-.9)/.5)))))
        lines(c,t,'#FFFFFF',int(60*max(0,1-(k-.9)/.4)))
    vig(c,140,'#05000A')

def caught(c,u,d,t,m,L):
    k=lt(t,L); j=L['id']
    c.save(); cam(c,540,1150,1.25+.02*k); office_bg(c,1)
    char(c,'coco',310,1600,.72,'angry',0,t,(1,0))
    char(c,'maracuya',540,1610,.82,'smug' if j=='c2' else 'evil',m('MARACUYÁ'),t,(0,.2),hands=((-200,-150),(240,-300 if j=='c2' else -440)))
    char(c,'coco',770,1600,.72,'angry',0,t,(-1,0))
    c.restore(); vig(c,150,'#05000A')

def caughtT(c,u,d,t,m,L):
    k=lt(t,L)
    c.save(); cam(c,540,1120,1.4+.03*k); office_bg(c,1)
    char(c,'mora',300,1620,.8,'angry',0,t,(1,-.1),hands=((-200,-150),(240,-330)),front=lambda c,hl,hr:notebook(c,hr[0]+10,hr[1]-60,1.0,8))
    char(c,'tomate',620,1620,.84,'angry',m('TOMÁS'),t,(1,-.1),variant='audif',hands=((-200,-150),(280,-430)))
    c.restore(); vig(c,150,'#05000A')

def caughtM(c,u,d,t,m,L):
    k=lt(t,L)
    close_bg(c,t,'#B86AE6','#2A0A40')
    c.save(); cam(c,540,720,1.0+.04*k)
    char(c,'mora',540,1540,1.95,'angry',m('MORA'),t,(0,-.1),hands=((-220,-200),(200,-560)),front=lambda c,hl,hr:notebook(c,hr[0],hr[1]-80,1.0,10))
    c.restore(); vig(c,190,'#05000A')

def threat(c,u,d,t,m,L):
    k=lt(t,L)
    close_bg(c,t,'#4A1A5A','#0A0410')
    c.save(); cam(c,540,720,1.0+.05*k)
    char(c,'maracuya',540,1540,1.95,'evil' if k<3.5 else 'laugh',m('MARACUYÁ'),t,(0,0),hands=((-230,-200),(250,-430)))
    c.restore()
    if k>2.0:
        a=back((k-2.0)/.4); c.save(); c.translate(540,330); c.rotate(-5); c.scale(a,a)
        fo(c,skia.Path().addRoundRect(R(-330,-70,660,120),20,20),'#FFF6DC',8); text(c,'DENUNCIA',0,30,'title',96,'#C4123F'); c.restore()
    vig(c,200,'#05000A')

def threat2(c,u,d,t,m,L):
    k=lt(t,L); a=ease(k/1.4)
    c.save(); cam(c,540,1150,1.15); office_bg(c,1)
    char(c,'maracuya',820,1640,.8,'evil',m('MARACUYÁ'),t,(-1,0),hands=((-260,-430),(200,-150)))
    char(c,'coco',1100-200*a,1650,.74,'angry',0,t,(-1,0),walk=1 if a<1 else 0)
    char(c,'mora',260,1680,.78,'shock',0,t,(1,-.2),hands=((-200,-150),(240,-330)),front=lambda c,hl,hr:notebook(c,hr[0]+10,hr[1]-60,1.0,8))
    char(c,'tomate',500,1680,.8,'angry',0,t,(1,-.2),variant='audif')
    c.restore(); vig(c,150,'#05000A')

def outside(c,u,d,t,m,L):
    k=lt(t,L); a=ease(k/1.2)
    c.save(); cam(c,540,1200,1.2); ntstudio(c,None,0)
    char(c,'coco',440,1560,.72,'angry',0,t,(1,0))
    char(c,'coco',660,1560,.72,'angry',0,t,(-1,0),flip=-1)
    char(c,'mora',520-250*a,1700,.8,'sad',0,t,(1,-.2),hands=((-200,-120),(200,-120)),front=lambda c,hl,hr:notebook(c,(hl[0]+hr[0])/2,hr[1]-20,.95,0))
    char(c,'tomate',600+260*a,1700,.82,'sad',0,t,(-1,-.2),variant='audif')
    c.restore(); vig(c,190,'#02030F')

def outside2(c,u,d,t,m,L):
    k=lt(t,L)
    close_bg(c,t,'#3A4A6A','#0A0E1A')
    c.save(); cam(c,540,720,1.0+.04*k)
    char(c,'mora',540,1540,1.95,'cry' if k>2 else 'sad',m('MORA'),t,(0,.3),hands=((-200,-110),(200,-110)),front=lambda c,hl,hr:notebook(c,0,hr[1]-20,1.0,0))
    c.restore(); vig(c,200,'#02030F')

def outside3(c,u,d,t,m,L):
    k=lt(t,L)
    c.save(); cam(c,560,1120,1.45+.03*k); ntstudio(c,None,0)
    char(c,'mora',390,1600,.85,'sad' if k<2 else 'happy',0,t,(.8,-.1),hands=((-200,-120),(200,-120)),front=lambda c,hl,hr:notebook(c,(hl[0]+hr[0])/2,hr[1]-20,.95,0))
    char(c,'tomate',740,1600,.88,'sad' if k<2 else 'happy',m('TOMÁS'),t,(-.8,0),variant='audif',hands=((-260,-260),(200,-150)))
    c.restore(); vig(c,180,'#02030F')

def window(c,u,d,t,m,L):
    k=lt(t,L); z=1.0+.5*ease(k/3)
    c.save(); cam(c,540+175*ease(k/3),1000-430*ease(k/3),z); ntstudio(c,(3,0),0)
    gianna_win(c,t)
    char(c,'mora',380,1700,.6,'sad',0,t,(0,0)); char(c,'tomate',600,1700,.62,'sad',0,t,(0,0),variant='audif')
    c.restore(); vig(c,190,'#02030F')

def gianna(c,u,d,t,m,L):
    k=lt(t,L)
    c.drawRect(R(0,0,W,H),P(None,sh=rad(540,760,1000,['#FFD27A','#7A3A10'])))
    c.save(); cam(c,540,720,1.0+.04*k)
    char(c,'granada',540,1540,1.95,'cry',m('GIANNA'),t,(0,.6),hands=((-230,-150),(200,-150)))
    c.restore()
    # marco de la ventana y vidrio
    c.drawRect(R(0,0,W,H),P(C('#BFE0FF',30)))
    for x in(0,W-60): c.drawRect(R(x,0,60,H),P('#2A2A3E'))
    c.drawRect(R(0,0,W,60),P('#2A2A3E')); c.drawRect(R(0,1300,W,60),P('#2A2A3E')); c.drawRect(R(510,0,60,1300),P(C('#2A2A3E',230)))
    vig(c,200,'#05000A')

def paper(c,u,d,t,m,L):
    k=lt(t,L); a=min(1,k/2.6)
    c.save(); cam(c,540,1000,1.15); ntstudio(c,(3,0),0)
    gianna_win(c,t,'worried')
    char(c,'mora',420,1580,.72,'shock' if a>.6 else 'sad',0,t,(.3,-.8),hands=((-200,-150),(220,-300-200*ease((a-.7)/.3))))
    char(c,'tomate',650,1580,.74,'shock' if a>.6 else 'sad',0,t,(-.2,-.8),variant='audif')
    px=715+(480-715)*a+60*sin(k*5); py=600+(1170-600)*ease(a)
    paperslip(c,px,py,.9,30*sin(k*6))
    c.restore(); vig(c,180,'#02030F')

def note(c,u,d,t,m,L):
    k=lt(t,L)
    c.drawRect(R(0,0,W,H),P(None,sh=rad(540,760,1200,['#3A2A5A','#0A0612'])))
    c.save(); c.translate(540,740); s=1+.04*ease(k/2); c.scale(s,s); c.rotate(-4)
    c.drawRect(R(-400,-330,800,640),P(C('#000000',130),blur=20))
    fo(c,poly([(-400,-330),(400,-345),(410,310),(-390,325)]),'#FFFFFF',7)
    text(c,'Ayúdame...',0,-80,'hand',150,'#8E0B2E')
    if k>2.0:
        a=ease((k-2.0)/.6); text(c,'- G',150,140,'hand',120,C('#8E0B2E',int(255*a)))
        c.save(); c.translate(-160,130); c.scale(a,a)
        fo(c,poly([(-70,30),(-80,-40),(-35,0),(0,-55),(35,0),(80,-40),(70,30)]),'#FFD23C',6); c.restore()
    c.restore()
    char(c,'mora',930,2000,1.2,'shock',m('MORA'),t,(-.5,-.4))
    vig(c,150,'#05000A')

def end(c,u,d,t,m,L):
    c.save(); cam(c,540,1000,1.0+.03*u); ntstudio(c,(3,0),0)
    gianna_win(c,t,'worried')
    char(c,'mora',300,1640,.9,'worried',0,t,(.6,-.6),hands=((-200,-330),(220,-330)),front=lambda c,hl,hr:paperslip(c,hr[0],hr[1]-40,1.0,-8))
    char(c,'tomate',780,1640,.9,'worried',0,t,(-.6,-.6),variant='audif')
    c.restore(); c.drawRect(R(0,0,W,H),P(C('#0A0A20',110)))
    vig(c,200,'#02030F')
    k=back(u/.4); c.save(); c.translate(540,330); c.scale(k,k); text(c,'¿POR QUÉ LA ESTRELLA',0,0,'title',92,'#FFFFFF','#1A0614',24,maxw=980); text(c,'PIDE AYUDA?',0,130,'title',126,'#FFD23C','#1A0614',30,maxw=980); c.restore()
    w=u-1.5
    if w>0:
        k=back(w/.4)*(1+.03*sin(t*6)); c.save(); c.translate(540,1395); c.scale(k,k); fo(c,skia.Path().addRoundRect(R(-420,-78,840,156),78,78),P(None,sh=lin(0,-78,0,78,['#B86AE6','#6A2C9A'])),10,C('#FFFFFF')); text(c,'Comenta NOTA',0,32,'title',100,'#FFFFFF','#2A0A40',12,maxw=760); c.restore()
        text(c,'para el CAPÍTULO 3',540,1555,'title',78,'#FFE9A8','#1A0614',20)

S=dict(hook=hook,tease=tease,title=title,recap=recap,recap2=recap2,recap3=recap3,night=night,hall=hall,hall2=hall2,hide=hide,office=office,desk=desk,
       curtain=curtain,machine=machine_sc,tapes=tapes,play=play,mytape=mytape,mytape2=mytape2,lights=lights,caught=caught,caughtT=caughtT,caughtM=caughtM,
       threat=threat,threat2=threat2,outside=outside,outside2=outside2,outside3=outside3,window=window,gianna=gianna,paper=paper,note=note,end=end)
