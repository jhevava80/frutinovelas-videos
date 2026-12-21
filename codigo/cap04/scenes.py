# Escenas del Capítulo 4: La inversionista. Cada escena: f(c, u=tiempo en escena, d=duración, t=tiempo global, m=boca(personaje), L=línea)
# Reutiliza fondos del Cap. 2 y Cap. 3 (cuarto de Kike, hacienda) y agrega el salón de la hacienda con la caja fuerte.
from base import *
import importlib.util, os
_d=os.path.dirname(os.path.abspath(__file__))
def _load(n,p):
    sp=importlib.util.spec_from_file_location(n,os.path.join(_d,'..',p,'scenes.py')); m=importlib.util.module_from_spec(sp); sp.loader.exec_module(m); return m
c2=_load('cap02_scenes','cap02'); c3=_load('cap03_scenes','cap03')
room_bg,rainwin,letterpaper,candlef=c2.room_bg,c2.rainwin,c2.letterpaper,c2.candlef
DAY=''                 # Perla de diario (falda rosada de puntos y flor rosada)
GALA='gala perlas'     # Perla disfrazada de "Esmeralda de Oro"

# ---------- disfraz: sombrero enorme y gafas oscuras (en coordenadas del cuerpo) ----------
def bighat(c,x=0,y=0,rot=0,s=1):
    c.save(); c.translate(x,y-505); c.rotate(rot); c.scale(s,s)
    fo(c,smooth([(-96,0),(-86,-110),(0,-140),(86,-110),(96,0),(0,10)]),P(None,sh=lin(0,-140,0,0,['#A657D8','#5A1E8A'])),7)
    c.drawLine(-94,-28,94,-28,P('#FFD23C',sw=20))
    q=skia.Path(); q.moveTo(60,-40); q.cubicTo(150,-150,230,-170,250,-120); q.cubicTo(200,-110,140,-70,70,-30); fo(c,q,P(None,sh=lin(60,-40,250,-140,['#FF86AE','#FFE0EC'])),5)
    fo(c,oval(0,0,215,40),P(None,sh=lin(0,-40,0,40,['#B86AE6','#5A1E8A'])),7)
    ell(c,-40,-28,14,14,P('#FFD23C')); ell(c,-40,-28,6,6,P('#FF5C8A'))
    c.restore()
def glasses(c):
    fy=-345
    for sd in(-1,1):
        q=skia.Path().addRoundRect(R(sd*62-52,fy-38,104,74),26,26); c.drawPath(q,P(None,sh=lin(0,fy-38,0,fy+36,['#3A2A4A','#0A0610']))); c.drawPath(q,P('#FFD23C',sw=7))
        c.drawLine(sd*62-30,fy-20,sd*62-10,fy-28,P(C('#FFFFFF',150),sw=6))
    c.drawLine(-12,fy-10,12,fy-10,P('#FFD23C',sw=7))
def disguise(hat=1,hx=0,hy=0,hrot=0,gl=1,extra=None):
    def f(c,hl,hr):
        if gl: glasses(c)
        if hat: bighat(c,hx,hy,hrot)
        if extra: extra(c,hl,hr)
    return f
def juice(c,x,y,s=1):
    c.save(); c.translate(x,y); c.scale(s,s)
    q=poly([(-34,-90),(34,-90),(24,40),(-24,40)]); c.drawPath(q,P(C('#FFFFFF',90)))
    c.drawPath(poly([(-30,-60),(30,-60),(24,36),(-24,36)]),P('#FFB830')); c.drawPath(q,P(OUT,sw=5))
    ell(c,30,-90,18,18,P('#F5CF25')); c.drawCircle(30,-90,18,P(OUT,sw=4)); c.restore()
def purse(c,x,y,s=1):
    c.save(); c.translate(x,y); c.scale(s,s); c.drawPath(path2([(-40,-30),(0,-90),(40,-30)]),P('#FFD23C',sw=8))
    fo(c,skia.Path().addRoundRect(R(-70,-35,140,90),18,18),P(None,sh=lin(0,-35,0,55,['#B86AE6','#5A1E8A'])),6); ell(c,0,-10,10,10,P('#FFD23C')); c.restore()
def scroll(c,x,y,s=1,rot=0):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s)
    fo(c,skia.Path().addRoundRect(R(-90,-28,180,56),12,12),P(None,sh=lin(0,-28,0,28,['#FFF9E8','#E6CC94'])),5)
    c.drawLine(-60,-6,60,-6,P(C('#5A4A3A',160),sw=4)); c.drawLine(-60,8,30,8,P(C('#5A4A3A',160),sw=4)); c.drawLine(-14,-28,-14,28,P('#B3122A',sw=9)); c.restore()

# ---------- auto de lujo ----------
def limo(c,x,y,s=1):
    c.save(); c.translate(x,y); c.scale(s,s)
    q=skia.Path(); q.moveTo(-420,0); q.lineTo(-420,-120); q.cubicTo(-400,-160,-320,-170,-250,-170); q.lineTo(-170,-260); q.lineTo(170,-260); q.lineTo(250,-170); q.cubicTo(360,-170,420,-150,430,-100); q.lineTo(430,0); q.close()
    fo(c,q,P(None,sh=lin(0,-260,0,0,['#B86AE6','#5A1E8A'])),8)
    for x0,x1 in((-150,-10),(10,150)): fo(c,poly([(x0,-170),(x0+(20 if x0<0 else 0),-240),(x1-(20 if x1>0 else 0),-240),(x1,-170)]),'#BFE6FF',6)
    c.drawLine(-420,-90,430,-90,P('#FFD23C',sw=8)); text(c,'E',0,-110,'title',60,'#FFD23C')
    for wx in(-260,270): ell(c,wx,0,70,70,P(OUT)); ell(c,wx,0,52,52,P('#3A3A4A')); ell(c,wx,0,22,22,P('#D0D0E0'))
    ell(c,410,-110,18,14,P('#FFF3B0')); c.restore()

def arrive(c,u,d,t,m,L):
    j=L['id']
    if j=='h3':
        u=t-L['t0']; d=L['end']-L['t0']; close_bg(c,t,'#B86AE6','#2A0A40'); z=1.0+.08*ease(u/d)
        c.save(); cam(c,540,760,z); char(c,'perla',540,1560,1.9,'smug',0,t,(0,0),variant=GALA,hands=((-200,-160),(220,-160)),front=disguise()); c.restore()
        # bajo el sombrero, la flor que la puede delatar (brilla un instante)
        k=ease((u-1.2)/.5)*(1-ease((u-2.6)/.5))
        if k>0: ell(c,540-70*1.9,1560-505*1.9+0,70,70,P(C('#FF86AE',int(110*k)),blur=30))
        vig(c,170,'#12001A'); return
    c.save(); cam(c,540,1000,1.0+.03*u); hac_bg(c,0)
    limo(c,250,1520,.8)
    char(c,'kike',90,1560,.75,'neutral',0,t,(.6,0))
    char(c,'perla',520,1600,1.02,'smug' if j=='h2' else 'neutral',m('PERLA'),t,(.6,0),variant=GALA,hands=((-180,-150),(220,-240)),front=disguise())
    char(c,'limon',870,1560,1.0,'shock' if j=='h2' else 'smug',m('LISANDRO'),t,(-.7,0),hands=((-230,-260),(150,-150)) if j=='h1' else None)
    c.restore(); vig(c,140,'#1A0A20')

def title(c,u,d,t,m,L):
    c.save(); cam(c,540,820,1.1); hac_bg(c,0); c.restore(); c.drawRect(R(0,0,W,H),P(C('#0B0620',150)))
    a=back(u/.45); b=back((u-.15)/.45)
    char(c,'limon',860+500*(1-a),1390,1.08,'evil',0,t,(-.7,0))
    char(c,'sandia',225-500*(1-a),1400,1.0,'smug',0,t,(.8,0))
    char(c,'perla',545,1440,1.2,'smug',0,t,(0,.2),variant=GALA,hands=((-90,-130),(90,-130)),front=disguise())
    bigtitle(c,400,k=max(.01,b))
    k=ease((u-.9)/.3)
    if k>0:
        c.save(); c.translate(540,680); c.scale(k,k); fo(c,skia.Path().addRoundRect(R(-400,-52,800,104),52,52),'#D3122E',8,C('#FFE9A8')); text(c,'CAP. 4: LA INVERSIONISTA',0,24,'title',66,maxw=740); c.restore()

def safedraw(c,x,y,s=1,code=0,open_=0):
    c.save(); c.translate(x,y); c.scale(s,s)
    fo(c,skia.Path().addRoundRect(R(-150,-150,300,300),18,18),P(None,sh=lin(-150,-150,150,150,['#9AA0B0','#4A5060'])),8)
    if open_>0:
        c.drawRect(R(-120,-120,240,240),P('#1A1A22'))
        ell(c,0,0,140,140,P(C('#FFD23C',int(90*open_)),blur=30))
        fo(c,skia.Path().addRect(R(-120,-120,240,240)),P(C('#000000',0)),6)
        c.save(); c.translate(-120,0); c.scale(1-1.6*open_ if open_<.6 else -.0-(open_-.6)*1.2,1)
        fo(c,skia.Path().addRoundRect(R(0,-120,240,240),10,10),P(None,sh=lin(0,0,240,0,['#7A808E','#3A404E'])),6); c.restore()
    else:
        fo(c,skia.Path().addRoundRect(R(-120,-120,240,240),10,10),P(None,sh=lin(-120,0,120,0,['#7A808E','#3A404E'])),6)
        ell(c,0,0,62,62,P('#2A2E38')); ell(c,0,0,56,56,P(None,sh=lin(0,-56,0,56,['#D0D4DE','#8A90A0'])))
        c.save(); c.rotate(code*120)
        for i in range(12): c.drawLine(0,-50,0,-40,P(OUT,sw=4)); c.rotate(30)
        c.restore(); c.drawPath(poly([(0,-72),(-10,-88),(10,-88)]),P('#D3122E'))
        c.drawLine(80,-20,80,20,P('#2A2E38',sw=14))
    c.restore()

def plan(c,u,d,t,m,L):
    j=L['id']; foc={'b1':(540,1000),'b2':(330,980),'b3':(330,980),'b4':(560,980)}[j]; z=1.12 if j=='b1' else 1.38
    c.save(); cam(c,*foc,z+.03*u); room_bg(c,0); rainwin(c,t)
    char(c,'sandia',270,1260,1.0,'smug' if j in('b2','b3') else 'neutral',m('SANDRA'),t,(.6,.4),hands=((-180,-140),(240,-300)) if j=='b2' else ((-180,-140),(240,-110)))
    char(c,'perla',540,1260,1.02,'sad' if j=='b4' else 'worried',m('PERLA'),t,(0,.6),variant=DAY)
    char(c,'kike',810,1260,.96,'worried',m('KIKE'),t,(-.6,.4),hands=((-200,-130),(130,-130)))
    c.drawRect(R(-100,1200,W+200,900),P(None,sh=lin(0,1200,0,1500,['#8A5A32','#4A2A14']))); c.drawLine(-100,1202,W+100,1202,P(OUT,sw=8))
    # dibujo del plan sobre la mesa: la caja fuerte y la hacienda
    c.save(); c.translate(560,1300); c.rotate(-4)
    fo(c,skia.Path().addRect(R(-170,-70,340,150)),P(None,sh=lin(0,-70,0,80,['#FFF9E8','#EEDDB4'])),6)
    c.drawRect(R(-140,-40,80,80),P('#5A6070',sw=6)); c.drawCircle(-100,0,18,P('#5A6070',sw=5))
    text(c,'CAJA',40,-6,'title',40,'#B3122A'); text(c,'FUERTE',40,36,'title',40,'#B3122A'); c.restore()
    candlef(c,930,1330,t,.8)
    c.restore()
    c.drawRect(R(0,0,W,H),P(None,sh=rad(540,800,1300,[C('#FFB040',35),C('#000000',0),C('#05020A',200)],[0,.45,1])))

def sparkle(c,x,y,r,t,a=220):
    for i in range(12):
        an=i*30+t*90; rr=r*(.7+.3*sin(t*6+i)); px,py=x+rr*cos(an*pi/180),y+rr*sin(an*pi/180)
        c.save(); c.translate(px,py); c.rotate(45+t*60)
        c.drawPath(poly([(0,-18),(5,-5),(18,0),(5,5),(0,18),(-5,5),(-18,0),(-5,-5)]),P(C('#FFF3B0',a))); c.restore()

def dress(c,u,d,t,m,L):
    j=L['id']; close_bg(c,t,'#FF9AC8','#5A1E6A')
    if j=='d1':
        c.save(); cam(c,540,900,1.0+.03*u)
        char(c,'sandia',250,1520,1.0,'smug',m('SANDRA'),t,(.7,-.2),hands=((-180,-150),(220,-380)))
        char(c,'perla',700,1520,1.05,'shock',0,t,(-.4,-.2),variant=DAY)
        c.restore(); vig(c,150,'#2A0A30'); return
    # transformación: brillos, cambia el vestido, cae el sombrero y aparecen las gafas
    u=t-L['t0']
    sw=u>.9; hk=ease((u-.9)/.7); gk=u>1.6; pk=u>2.2
    c.save(); cam(c,540,820,1.0+.04*u)
    v=(GALA if pk else 'gala') if sw else DAY
    char(c,'perla',540,1560,1.45,'happy' if sw else 'shock',0,t,(0,-.2),variant=v,hands=((-220,-330),(220,-330)) if sw else None,
         front=disguise(hat=hk>0,hy=-420*(1-hk),gl=gk))
    c.restore()
    if u<1.3: sparkle(c,540,900,300*min(1,u/.6),t,int(230*(1-max(0,u-1.0)/.3)))
    for i,(lb,on) in enumerate((('SOMBRERO',hk>0),('GAFAS',gk),('PERLAS',pk))):
        if on: text(c,'+ '+lb,200+i*340,1720,'title',58,'#FFE9A8','#2A0A30',16)
    vig(c,150,'#2A0A30')

def dress2(c,u,d,t,m,L):
    j=L['id']; close_bg(c,t,'#C4183A','#2A0410')
    c.save(); cam(c,420,760,1.0+.03*u)
    char(c,'sandia',380,1600,1.75,'angry' if j=='d4' else 'smug',m('SANDRA'),t,(.4,0),hands=((-200,-160),(260,-480)))
    c.restore()
    if j=='d3':
        for i in range(3):
            k=back((u-.6-i*.55)/.3)
            if k>0: c.save(); c.translate(560+i*170,520); c.scale(k,k); fo(c,oval(0,-40,72,72),'#FFE9A8',8); text(c,'7',0,0,'title',110,'#B3122A'); c.restore()
    else:
        # recuadro: la flor que la delata
        k=back((t-L['t0'])/.4); c.save(); c.translate(820,560); c.scale(k,k)
        fo(c,oval(0,0,150,150),'#FFF3D6',10,C('#D3122E')); flower(c,0,0,95,'#FF86AE','#FFE36B')
        c.drawLine(-120,120,120,-120,P('#D3122E',sw=18)); c.restore()
    vig(c,170,'#14020A')

def rose(c,x,y,s=1):
    for a,b in((-30,0),(30,-10),(0,-40),(10,20)): flower(c,x+a*s,y+b*s,24*s,'#E8305A','#FFD6E0')
def garden(c,u,d,t,m,L):
    j=L['id']
    c.save(); cam(c,540,1000 if j!='g3' else 1050,1.0+.04*u if j!='g3' else 1.25+.04*u); hac_bg(c,0)
    for x in(140,380,700,960): bush(c,x,1350,.55)
    for x in(140,380,700,960): rose(c,x,1300,1)
    a=ease(u/d) if j=='g1' else 1
    char(c,'perla',360+60*a,1560,1.0,'sad',m('PERLA'),t,(.4,-.3),variant=GALA,walk=1 if j=='g1' else 0,front=disguise())
    char(c,'kike',170+60*a,1530,.78,'worried',0,t,(.5,0),walk=1 if j=='g1' else 0,front=lambda c,hl,hr:fo(c,skia.Path().addRoundRect(R(hr[0]-50,hr[1]-10,110,90),12,12),'#B86AE6',6))
    # el jardinero callado, a la sombra del árbol
    gx=930; sil(c,gx,1520,.75,t,eyes=1,hat=1,col='#13241A')
    limb(c,gx-90,1520-300*.75,gx-170,1520-330*.75+10*sin(t*4),'#13241A',w=24,bend=20,handcol='#13241A')
    c.drawLine(gx-170,1520-330*.75,gx-215,1520-380*.75,P('#8A8A9A',sw=8))
    c.restore(); vig(c,140,'#1A0A20')
    if j=='g3':
        u=t-L['t0']; k=ease((u-1.2)/.4)*(1-ease((u-3.6)/.4))
        z=1.25+.04*u
        if k>0: ell(c,540+(930-540)*z,825+(1520-345*.75-1050)*z,120,120,P(C('#FFF2A0',int(50*k)),blur=40))

@cached
def salon_bg(c,dark=0):
    wall=['#F7E0B8','#E0B888'] if not dark else ['#4A3A52','#2A2234']
    c.drawRect(R(-100,-100,W+200,1350),P(None,sh=lin(0,0,0,1250,wall)))
    for x in range(-60,W+100,120): c.drawLine(x,0,x,1250,P(C('#C49A6A' if not dark else '#1A1422',70),sw=10))
    c.drawRect(R(-100,1000,W+200,250),P('#8A5A32' if not dark else '#3A2A2A')); c.drawLine(-100,1000,W+100,1000,P(OUT,sw=7))
    # piso de ajedrez
    for i in range(14):
        for k in range(8):
            col=('#F2E6D0' if (i+k)%2 else '#5A3A2A') if not dark else ('#5A5068' if (i+k)%2 else '#1A1424')
            y0=1250+k*k*9+k*40; y1=1250+(k+1)**2*9+(k+1)*40
            c.drawPath(poly([(540+(i-7)*80*(1+k*.25),y0),(540+(i-6)*80*(1+k*.25),y0),(540+(i-6)*80*(1+(k+1)*.25),y1),(540+(i-7)*80*(1+(k+1)*.25),y1)]),P(col))
    c.drawLine(-100,1250,W+100,1250,P(OUT,sw=8))
    # ventana al jardín
    c.drawRect(R(70,420,300,480),P(None,sh=lin(0,420,0,900,['#8FD3F0','#CFF0B0'] if not dark else ['#1A2A50','#20304A'])))
    for x in(130,290): ell(c,x,860,80,70,P('#4F8A2E' if not dark else '#1A3020'))
    fo(c,skia.Path().addRect(R(70,420,300,480)),P(C('#000000',0)),14,C('#6B3A1C')); c.drawLine(220,420,220,900,P('#6B3A1C',sw=12)); c.drawLine(70,660,370,660,P('#6B3A1C',sw=12))
    # puertas dobles del salón
    fo(c,skia.Path().addRect(R(420,560,240,690)),P(None,sh=lin(420,0,660,0,['#6A3A1C','#3A1E0C'])),9); c.drawLine(540,560,540,1250,P(OUT,sw=7))
    for x in(445,565):
        for y in(600,880): c.drawRect(R(x,y,70,240),P(C('#2A1206',160),sw=6))
    ell(c,520,920,10,10,P('#FFD23C')); ell(c,560,920,10,10,P('#FFD23C'))
    fo(c,poly([(400,560),(540,480),(680,560)]),'#8A5A32',8); text(c,'L',540,548,'title',52,'#FFD23C')
    # candelabro
    c.drawLine(540,-100,540,200,P(OUT,sw=6))
    for i in range(5):
        x=380+i*80; c.drawLine(540,220,x,260,P('#C49A3A',sw=8)); fo(c,skia.Path().addRoundRect(R(x-10,230,20,40),5,5),'#FFF3D6',4); ell(c,x,222,8,13,P('#FFC24A'))
    ell(c,540,240,190,90,P(C('#FFE2A0',70 if not dark else 30),blur=40))
@cached
def painting(c,_=0):
    fo(c,skia.Path().addRect(R(-150,-180,300,360)),P(None,sh=lin(-150,0,150,0,['#E6B84A','#A8782A'])),8)
    c.drawRect(R(-120,-150,240,300),P(None,sh=lin(0,-150,0,150,['#FFB97A','#FFE6B0'])))
    char(c,'limon',0,140,.42,'smug',0,0)
def paintwall(c,x,y,sw=0):
    # cuadro de Lisandro que se abre como puerta y deja ver la caja fuerte
    safedraw(c,x,y,.7)
    c.save(); c.translate(x-150,y); c.scale(max(.06,1-sw),1); c.translate(150,0); painting(c,0); c.restore()

def salon(c,u,d,t,m,L):
    j=L['id']
    c.save(); cam(c,540,1000,1.0+.03*u if j=='s1' else 1.2+.03*u); salon_bg(c,0); paintwall(c,850,640)
    lw=ease((t-L['t0']-1.6)/1.2) if j=='s3' else 0
    char(c,'perla',300,1560,1.05,'smug' if j=='s2' else 'neutral',m('PERLA'),t,(.6,0),variant=GALA,front=disguise(extra=lambda c,hl,hr:purse(c,hl[0],hl[1]+50,.9)))
    char(c,'limon',780-260*lw,1560-120*lw,1.05-.25*lw,'happy' if j=='s3' else 'smug',m('LISANDRO'),t,(-.7,0),walk=1 if lw>0 and lw<1 else 0,hands=((-230,-300),(150,-150)) if j=='s1' else None)
    c.restore(); vig(c,130,'#1A0A10')

def safe(c,u,d,t,m,L):
    j=L['id']
    if j=='k1':
        c.save(); cam(c,700,900,1.15+.04*u); salon_bg(c,0)
        sw=ease((u-.8)/.8); paintwall(c,850,640,sw)
        char(c,'perla',600,1560,1.05,'worried',0,t,(.8,-.6),variant=GALA,hands=((-200,-150),(250,-560-60*sw)),front=disguise())
        c.restore()
        # reloj de arena del minuto
        sec_=max(0,60-int(u*3)); fo(c,skia.Path().addRoundRect(R(60,240,190,90),45,45),C('#1A0614',200),0); text(c,'1:00' if sec_==60 else f'0:{sec_:02d}',155,305,'title',62,'#FFD23C')
        vig(c,170,'#1A0A10'); return
    # primer plano del disco: siete, siete, siete
    u=t-L['t0']
    c.drawRect(R(0,0,W,H),P(None,sh=rad(540,860,1100,['#5A6070','#14161C'])))
    n=min(3,int(u/.45)+1); rot=(u%.45)/.45*3
    safedraw(c,540,880,3.0,code=rot)
    for i in range(n):
        k=back((u-i*.45)/.25); c.save(); c.translate(320+i*220,420); c.scale(k,k); fo(c,oval(0,-40,80,80),'#FFE9A8',8); text(c,'7',0,0,'title',120,'#B3122A'); c.restore()
    char(c,'perla',900,1900,1.1,'worried',m('PERLA'),t,(-.6,-.8),variant=GALA,hands=((-250,-600),(150,-150)),front=disguise())
    vig(c,160,'#05050A')

def safe2(c,u,d,t,m,L):
    c.drawRect(R(0,0,W,H),P(None,sh=rad(540,860,1100,['#5A6070','#14161C'])))
    op=ease(u/.5); safedraw(c,540,820,3.0,open_=op)
    if op>.5:
        scroll(c,470,860,2.0,-4); c.save(); c.translate(640,760); c.rotate(6); fo(c,skia.Path().addRect(R(-80,-60,160,120)),'#FFF9E8',5)
        for i in range(4): c.drawLine(-60,-35+i*22,60,-35+i*22,P(C('#1F3A8A',150),sw=4))
        c.restore()
    char(c,'perla',540,1960,1.2,'shock' if u>.4 else 'worried',m('PERLA'),t,(0,-.8),variant=GALA,hands=((-260,-560),(260,-560)),front=disguise())
    if u<.6: lines(c,t,'#FFE9B0',int(90*(1-u/.6)))
    vig(c,160,'#05050A')

def forgery(c,u,d,t,m,L):
    j=L['id']; c.drawRect(R(0,0,W,H),P(None,sh=rad(540,760,1200,['#6A3A18','#1A0A04'])))
    c.save(); c.translate(540,820 if j=='k4' else 620); s=1.0+.06*ease(u/d) if j=='k4' else .72; c.scale(s,s); c.rotate(2)
    c.drawRect(R(-410,-560,820,1100),P(C('#000000',150),blur=20)); fo(c,skia.Path().addRect(R(-420,-580,840,1090)),P(None,sh=lin(-400,-500,400,500,['#FFF9E8','#EEDDB4'])),8)
    n=11 if j=='k5' else min(11,int(u/(d*.7/11))+1)
    for i in range(n):
        r=random.Random(i); text(c,'Don Peral',-330+(i%2)*330+r.uniform(-20,20),-460+i*92,'hand',80,'#1F3A8A',align='l')
    if j=='k4' and u>d*.7 or j=='k5':
        c.drawOval(skia.Rect(-60,-560,400,-380),P('#D3122E',sw=10)); text(c,'¡FALSA!',220,-600,'title',60,'#D3122E')
    c.restore()
    if j=='k5':
        c.save(); cam(c,540,700,1.0); char(c,'perla',540,1960,1.35,'angry',m('PERLA'),t,(0,-.6),variant=GALA,front=disguise()); c.restore()
        ul=t-L['t0']
        if ul<.5: lines(c,t,'#FFD0D0',int(90*(1-ul/.5)))
    vig(c,190,'#0A0402')

def window(c,u,d,t,m,L):
    c.save(); cam(c,220,820,1.25+.05*u); salon_bg(c,0)
    # Kike asomado por la ventana del jardín
    c.save(); c.clipRect(R(70,420,300,480)); char(c,'kike',220,1260,.85,'shock',m('KIKE'),t,(.4,0),hands=((-210,-560+30*sin(t*12)),(220,-560+30*sin(t*12+2)))); c.restore()
    fo(c,skia.Path().addRect(R(70,420,300,480)),P(C('#000000',0)),14,C('#6B3A1C'))
    char(c,'perla',560,1560,1.05,'shock',0,t,(-.8,-.3),variant=GALA,hands=((-160,-150),(230,-200)),front=disguise(extra=lambda c,hl,hr:(scroll(c,hr[0]+10,hr[1]-20,.8,-30),purse(c,hl[0],hl[1]+50,.9))))
    c.restore(); vig(c,150,'#1A0A10')

def toast(c,u,d,t,m,L):
    j=L['id']
    if j=='j2':
        close_bg(c,t,'#8A6A10','#1A1004')
        c.save(); cam(c,620,720,1.0+.05*u); char(c,'limon',620,1540,1.85,'smug',m('LISANDRO'),t,(-.6,0),tilt=-6,hands=((-230,-200),(260,-200))); c.restore()
        vig(c,190,'#0A0602'); return
    c.save(); cam(c,540,1000,1.15+.03*u); salon_bg(c,0); paintwall(c,850,640)
    char(c,'perla',320,1560,1.05,'smug' if j=='j3' else 'worried',m('PERLA'),t,(.6,0),variant=GALA,hands=((-160,-150),(200,-300)),front=disguise(extra=lambda c,hl,hr:(juice(c,hr[0],hr[1]-40,.9),purse(c,hl[0],hl[1]+50,.9))))
    char(c,'limon',760,1560,1.05,'happy' if j=='j1' else 'smug',m('LISANDRO'),t,(-.7,0),hands=((-220,-300),(150,-150)),front=lambda c,hl,hr:juice(c,hl[0],hl[1]-40,.9))
    c.restore(); vig(c,140,'#1A0A10')

def leaves(c,t,u,n=26):
    r=random.Random(7)
    for i in range(n):
        x=(r.random()*-400+u*(900+r.random()*600))%(W+300)-150; y=r.random()*H*.8+80*sin(t*3+i)
        c.save(); c.translate(x,y); c.rotate(t*200+i*40); ell(c,0,0,18,9,P(C('#7FB83E' if i%3 else '#FF86AE',220))); c.restore()
def wind(c,u,d,t,m,L):
    c.save(); cam(c,420,1000,1.2+.03*u,6*sin(t*30)*max(0,1-u/1.2),0); salon_bg(c,0)
    hk=ease((u-.9)/1.0)
    char(c,'perla',420,1560,1.1,'shock' if hk>0 else 'worried',0,t,(.5,-.6),variant=GALA,hands=((-250,-560*min(1,hk*2)-150*(1-min(1,hk*2))),(200,-150)),front=disguise(hx=520*hk,hy=-400*hk,hrot=70*hk))
    char(c,'limon',760,1560,1.0,'shock',0,t,(-.8,-.4))
    c.restore(); leaves(c,t,u)
    vig(c,150,'#1A0A10')

def reveal(c,u,d,t,m,L):
    close_bg(c,t,'#FF86AE','#5A0A2A')
    # primer plano: la flor rosada en la cabeza de Perla
    c.save(); cam(c,540,560,1.0+.04*u); char(c,'perla',600,1900,2.4,'shock',0,t,(-.4,-.2),variant=GALA,front=disguise(hat=0)); c.restore()
    z=1.0+.04*u; fx,fy=540+(600-70*2.4-540)*z,825+(1900-505*2.4-560)*z
    k=.6+.4*sin(t*6); c.drawCircle(fx,fy,95+10*k,P(C('#FFFFFF',int(200*k)),sw=8)); ell(c,fx,fy,130,130,P(C('#FFC2D4',int(60*k)),blur=30))
    c.save(); c.translate(0,0); char(c,'limon',230,2330,1.6,'shock',m('LISANDRO'),t,(1,-1)); c.restore()
    if u<.5: lines(c,t,'#FFFFFF',int(100*(1-u/.5)))
    vig(c,170,'#1A0010')

def reveal2(c,u,d,t,m,L):
    close_bg(c,t,'#7A1A28','#120206')
    c.save(); cam(c,540,700,1.0+.06*u); char(c,'limon',540,1560,2.0,'evil',m('LISANDRO'),t,(0,0),hands=((-230,-200),(260,-200))); c.restore()
    candlef(c,150,1720,t,1.2); vig(c,200,'#05000A')

def doors(c,u,d,t,m,L):
    sh=10*max(0,1-u/.6)
    c.save(); cam(c,540,1000,1.05+.03*u,sh*sin(u*70),0); salon_bg(c,1)
    # dos guardias coco bloquean la puerta
    for gx in(430,650): char(c,'coco',gx,1290,.62,'angry',0,t,(0,.3))
    char(c,'limon',840,1580,1.1,'evil',m('LISANDRO'),t,(-.6,0),hands=((-260,-420),(150,-150)))
    char(c,'perla',260,1600,1.1,'shock',0,t,(.6,-.3),variant=GALA,front=disguise(hat=0,extra=lambda c,hl,hr:purse(c,hl[0],hl[1]+50,.9)))
    c.restore(); vig(c,210,'#05020A')
    if u<.5: lines(c,t,'#FFD0D0',int(80*(1-u/.5)))

def end(c,u,d,t,m,L):
    c.save(); cam(c,540,1000,1.0+.03*u); salon_bg(c,1)
    for gx in(430,650): char(c,'coco',gx,1290,.62,'angry',0,t,(0,.3))
    char(c,'perla',540,1620,1.0,'cry',0,t,(0,-.4),variant=GALA,front=disguise(hat=0,extra=lambda c,hl,hr:scroll(c,hr[0],hr[1]-10,.8,-20)))
    c.restore(); c.drawRect(R(0,0,W,H),P(C('#0A0A20',120)))
    vig(c,200,'#02030F')
    k=back(u/.4); c.save(); c.translate(540,330); c.scale(k,k); text(c,'¿PODRÁ ESCAPAR',0,0,'title',104,'#FFFFFF','#1A0614',26,maxw=980); text(c,'CON EL CONTRATO?',0,135,'title',120,'#FFD23C','#1A0614',30,maxw=980); c.restore()
    w=u-1.5
    if w>0:
        k=back(w/.4)*(1+.03*sin(t*6)); c.save(); c.translate(540,1395); c.scale(k,k); fo(c,skia.Path().addRoundRect(R(-420,-78,840,156),78,78),P(None,sh=lin(0,-78,0,78,['#FF4A78','#C4123F'])),10,C('#FFFFFF')); text(c,'Comenta DISFRAZ',0,32,'title',100,'#FFFFFF','#6B0A26',12,maxw=760); c.restore()
        text(c,'para el CAPÍTULO 5',540,1555,'title',78,'#FFE9A8','#1A0614',20)
S=dict(arrive=arrive,title=title,plan=plan,dress=dress,dress2=dress2,garden=garden,salon=salon,safe=safe,safe2=safe2,forgery=forgery,window=window,toast=toast,wind=wind,reveal=reveal,reveal2=reveal2,doors=doors,end=end)
