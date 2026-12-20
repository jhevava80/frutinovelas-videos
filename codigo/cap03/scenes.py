# Escenas del Capítulo 3: La otra esposa. Cada escena: f(c, u=tiempo en escena, d=duración, t=tiempo global, m=boca(personaje), L=línea)
# Reutiliza fondos del Cap. 2 (cuarto de Kike, muelle y bodega) para mantener el mismo aspecto.
from base import *
import importlib.util, os
_sp=importlib.util.spec_from_file_location('cap02_scenes',os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','cap02','scenes.py'))
c2=importlib.util.module_from_spec(_sp); _sp.loader.exec_module(c2)
room_bg,rainwin,pier_bg,shed_bg,letterpaper,candlef=c2.room_bg,c2.rainwin,c2.pier_bg,c2.shed_bg,c2.letterpaper,c2.candlef
DAY=''          # Perla de diario (falda rosada de puntos y flor rosada)

def sepia_layer(c,k=.75):
    s=[.393,.769,.189,0,0,.349,.686,.168,0,0,.272,.534,.131,0,0,0,0,0,1,0]; i=[1,0,0,0,0,0,1,0,0,0,0,0,1,0,0,0,0,0,1,0]
    p=skia.Paint(); p.setColorFilter(skia.ColorFilters.Matrix([k*a+(1-k)*b for a,b in zip(s,i)])); c.saveLayer(None,p)

def shut_doors(c,gap,light=1,bright=1):
    if bright: c.drawRect(R(540-gap,300,2*gap,990),P(None,sh=lin(0,300,0,1290,['#FFF3D0','#FFC37A'])))
    for sd in(-1,1):
        x0=540+sd*gap; q=poly([(x0,300),(x0+sd*600,300),(x0+sd*600,1290),(x0,1290)]); fo(c,q,P(None,sh=lin(x0,0,x0+sd*600,0,['#5A3A22','#2A1A0E'])),9)
        for i in range(1,6): c.drawLine(x0+sd*i*95,300,x0+sd*i*95,1290,P(C('#FFD9A0',int(90*light)),sw=3))
    if gap<4: c.drawLine(540,300,540,1290,P(C('#FFD9A0',int(160*light)),sw=5))

def lock(c,u,d,t,m,L):
    sh=10*max(0,1-u/.6)
    c.save(); cam(c,540,850,1.15+.03*u,sh*sin(u*70),0); c.drawRect(R(-200,-200,W+400,H+400),P('#1A1008'))
    shut_doors(c,0,1+.4*abs(sin(t*3)))
    # el candado del otro lado: la luz se mueve bajo la puerta y el cerrojo tiembla
    j=6*sin(t*40) if (u%1.1)<.4 else 0
    fo(c,skia.Path().addRoundRect(R(505+j,760,70,60),10,10),'#B8862A',5); c.drawCircle(540+j,756,20,P('#B8862A',sw=8))
    c.drawRect(R(-200,1290,W+400,900),P(None,sh=lin(0,1290,0,1900,['#4A3020','#1A1008'])))
    for k_ in range(3):
        x=300+((t*160+k_*260)%560); ell(c,x,1296,70,10,P(C('#FFE2A8',140),blur=10))
    char(c,'perla',300,1520,1.2,'shock' if L['id']=='o1' else 'worried' if False else 'sad',m('PERLA'),t,(.7,-.6),variant=DAY,hands=((-200,-330),(230,-300)))
    char(c,'kike',800,1520,1.12,'shock',m('KIKE'),t,(-.6,-.6),hands=((-260,-420),(200,-300)))
    c.restore(); vig(c,220,'#05020A')
    if u<.5: lines(c,t,'#FFE9B0',int(80*(1-u/.5)))

def rescue(c,u,d,t,m,L):
    if L['id']=='o3':
        op=ease(u/.6); gap=330*op
        c.save(); cam(c,540,850,1.12-.05*op); c.drawRect(R(-200,-200,W+400,H+400),P('#1A1008'))
        # afuera: el muelle al amanecer, Sandra en la puerta
        c.save(); c.clipRect(R(540-gap,300,2*gap,990)); c.drawRect(R(0,300,W,990),P(None,sh=lin(0,300,0,1290,['#F08A6A','#FFD9A0'])))
        char(c,'sandia',540,1290,.95,'angry' if m('SANDRA')>.08 else 'worried',m('SANDRA'),t,(0,.3),hands=((-260,-300),(220,-120)))
        c.restore()
        shut_doors(c,gap,bright=0)
        c.drawRect(R(-200,1290,W+400,900),P(None,sh=lin(0,1290,0,1900,['#4A3020','#1A1008'])))
        c.drawPath(poly([(540-gap,1290),(540+gap,1290),(540+gap*2.3,1920),(540-gap*2.3,1920)]),P(C('#FFD9A0',int(120*op))))
        char(c,'perla',230,1640,1.15,'shock',0,t,(.8,-.6),variant=DAY)
        char(c,'kike',860,1640,1.05,'shock',0,t,(-.8,-.6))
        c.restore(); vig(c,180,'#05020A')
    else:
        a=L['id']=='o4'
        c.save(); cam(c,540,1000,1.45+.03*u); pier_bg(c,0)
        char(c,'sandia',780,1500,1.05,'smug' if a else 'angry',m('SANDRA'),t,(-.7,0),hands=((-150,-150),(150,-150)) if a else ((-300,-280),(170,-140)))
        char(c,'perla',300,1500,1.05,'angry' if a else 'shock',m('PERLA'),t,(.7,0),variant=DAY,hands=((-180,-150),(300,-330)) if a else None)
        c.restore(); vig(c,150,'#1A0A20')

def title(c,u,d,t,m,L):
    c.save(); cam(c,540,820,1.1); hac_bg(c,0); c.restore(); c.drawRect(R(0,0,W,H),P(C('#0B0620',150)))
    a=back(u/.45); b=back((u-.15)/.45)
    char(c,'limon',860+500*(1-a),1390,1.08,'evil',0,t,(-.7,0))
    char(c,'sandia',225-500*(1-a),1400,1.0,'angry',0,t,(.8,0))
    char(c,'perla',545,1440,1.2,'sad',0,t,(0,.2),variant=DAY,hands=((-90,-130),(90,-130)))
    bigtitle(c,400,k=max(.01,b))
    k=ease((u-.9)/.3)
    if k>0:
        c.save(); c.translate(540,680); c.scale(k,k); fo(c,skia.Path().addRoundRect(R(-400,-52,800,104),52,52),'#D3122E',8,C('#FFE9A8')); text(c,'CAP. 3: LA OTRA ESPOSA',0,24,'title',66,maxw=740); c.restore()

def walk(c,u,d,t,m,L):
    c.save(); cam(c,540,1000,1.0+.05*u); pier_bg(c,0)
    a=ease(u/d)
    char(c,'kike',820-60*a,1300+80*a,.7+.1*a,'worried',0,t,(-.3,0),walk=1)
    char(c,'sandia',700-120*a,1430+120*a,.85+.15*a,'sad' if L['id']=='f2' else 'neutral',m('SANDRA'),t,(-.6,0),walk=1)
    char(c,'perla',330-40*a,1460+120*a,.88+.15*a,'worried',m('PERLA'),t,(.6,0),variant=DAY,walk=1)
    c.restore(); vig(c,140,'#1A0A20')
def walk2(c,u,d,t,m,L):
    sp=L['who']=='SANDRA'
    c.save(); cam(c,720 if sp else 360,950,1.55+.04*u); pier_bg(c,0)
    char(c,'sandia',760,1420,1.0,'cry' if L['id']=='f7' else 'sad',m('SANDRA'),t,(-.7,.2),hands=((-150,-140),(160,-130)))
    char(c,'perla',330,1420,1.0,'sad',m('PERLA'),t,(.7,.2),variant=DAY,hands=((-190,-140),(210,-240)) if not sp else None)
    c.restore(); vig(c,160,'#1A0A20')

@cached
def farm_bg(c,sold=0):
    c.drawRect(R(-100,-100,W+200,H+200),P(None,sh=lin(0,0,0,1000,['#7EC8F0','#BDE6F7','#FFF6D8'])))
    ell(c,850,330,110,110,P('#FFF3B0'))
    for y,cx,r,co in((900,200,600,'#9CCB4C'),(940,900,650,'#7FB83E')): ell(c,cx,y+200,r,330,P(co))
    c.drawRect(R(-100,1000,W+200,1000),P(None,sh=lin(0,1000,0,1800,['#8FC24A','#4F8A2E'])))
    # casita de la finca
    fo(c,skia.Path().addRect(R(640,760,260,200)),'#FFE9C8',8); fo(c,poly([(610,770),(770,650),(930,770)]),'#C4183A',8); fo(c,skia.Path().addRect(R(740,850,60,110)),'#7A3A1C',6)
    # sandías en surcos
    for row in range(4):
        y=1060+row*70
        for i in range(7-row%2):
            x=60+i*170+(85 if row%2 else 0); s=.6+row*.12
            fo(c,oval(x,y,60*s,42*s),P(None,sh=rad(x-15*s,y-15*s,70*s,['#7EDB6B','#2F8A3A'])),5)
            for k in(-1,0,1): c.drawLine(x+k*22*s,y-38*s,x+k*26*s,y+38*s,P(C('#15592B',160),sw=7*s))
    # letrero
    c.drawRect(R(150,820,22,240),P('#6B4520')); c.drawRect(R(330,820,22,240),P('#6B4520'))
    fo(c,skia.Path().addRoundRect(R(100,760,300,120),12,12),'#D8A86A',7); text(c,'FINCA',250,808,'title',44,'#5A2A14'); text(c,'EL SANDIAL',250,860,'title',50,'#B3122A')
    if sold:
        c.save(); c.translate(250,820); c.rotate(-14); fo(c,skia.Path().addRoundRect(R(-170,-34,340,68),10,10),'#D3122E',6,C('#FFFFFF')); text(c,'¡VENDIDO!',0,22,'title',54); c.restore()
def flashtag(c):
    fo(c,skia.Path().addRoundRect(R(330,230,420,86),43,43),C('#2A1608',200),0); text(c,'Hace 3 años...',540,292,'hand',70,'#FFE9B0')
def bouquet(c,x,y):
    for a,b,col in((-30,-40,'#FF5C8A'),(20,-55,'#FFD23C'),(0,-20,'#FF86AE'),(40,-15,'#C4183A')): flower(c,x+a,y+b,30,col)
def flash1(c,u,d,t,m,L):
    sepia_layer(c,.7); c.save(); cam(c,540,1000,1.05+.05*u); farm_bg(c,0)
    knee=L['id']=='f4'
    char(c,'sandia',330,1480,1.0,'love' if knee else 'happy',m('SANDRA'),t,(.7,0),hands=((-170,-150),(170,-150)))
    def fr(c,hl,hr):
        letterpaper(c,hr[0]+10,hr[1]+70,.5,8,1); bouquet(c,hl[0],hl[1]-10)
    char(c,'limon',780,1480,1.0,'smug' if knee else 'happy',m('LISANDRO'),t,(-.7,0),hands=((-230,-260),(-150,-120)),front=fr)
    c.restore(); petals(c,t,14,'#FFC2D4'); c.restore()
    vig(c,200,'#2A1608'); flashtag(c)
def moneybag(c,x,y,s=1):
    c.save(); c.translate(x,y); c.scale(s,s); fo(c,smooth([(0,-40),(60,-20),(80,50),(40,90),(-40,90),(-80,50),(-60,-20)]),'#E6C24A',6)
    c.drawLine(-25,-40,25,-40,P('#7A3A1C',sw=10)); text(c,'$',0,60,'title',70,'#7A4A10'); c.restore()
def flash2(c,u,d,t,m,L):
    sepia_layer(c,.7); c.save(); cam(c,540,1000,1.08+.03*u); farm_bg(c,1)
    a=ease(u/d)
    char(c,'limon',760+380*a,1470,.95,'evil',m('LISANDRO'),t,(1,0),walk=1,hands=((-230,-150),(250,-150)),front=lambda c,hl,hr:(moneybag(c,hl[0],hl[1]+40,1.1),moneybag(c,hr[0],hr[1]+40,1.1)))
    char(c,'sandia',300,1500,1.05,'cry',m('SANDRA'),t,(.8,0),hands=((-200,-300),(230,-150+60*sin(t*3))))
    c.restore(); rain(c,t,60,90); c.restore()
    vig(c,210,'#2A1608'); flashtag(c)

def pact(c,u,d,t,m,L):
    close_bg(c,t,'#FFB15C','#8E2A10')
    j=L['id']; hk=ease((u-(d*.55 if False else 0))/.5) if j=='a3' else 0
    if j=='a3' or j=='a2': hk=1 if j=='a2' else 0
    c.save(); cam(c,540,1000,1.0+.03*u)
    k=ease(u/.8) if j=='a1' else 1
    char(c,'perla',540,1380,.95,'angry' if j=='a1' else 'happy',m('PERLA'),t,(0,.4),variant=DAY,hands=((-150+125*k,-150+50*k),(150-125*k,-150+50*k)))
    char(c,'sandia',250,1500,1.0,'angry' if j=='a1' else 'happy',m('SANDRA'),t,(.6,-.2),hands=((-180,-150),(180+110*k,-150-65*k)))
    kk=ease((u-.3)/.6) if j=='a3' else 0
    char(c,'kike',840,1500,.95,'happy' if j=='a3' else 'worried',m('KIKE'),t,(-.6,-.2),hands=((-180-136*kk,-150-76*kk),(170,-150)))
    c.restore()
    if j!='a1' or u>.8:
        g=1 if j!='a1' else ease((u-.8)/.3)
        for i in range(10):
            an=i*36+t*40; r=120+30*sin(t*5+i); ell(c,540+r*cos(an*pi/180),1110+r*sin(an*pi/180),10,10,P(C('#FFF3B0',int(220*g))))
    vig(c,150,'#3A0A04')

def table(c,u,d,t,m,L):
    j=L['id']; foc={'c1':(540,1000),'c2':(330,980),'c3':(760,980),'c4':(540,980)}[j]; z=1.12 if j=='c1' else 1.4
    c.save(); cam(c,*foc,z+.03*u); room_bg(c,0); rainwin(c,t)
    up=ease((u-1.4)/1.2) if j=='c1' else 1
    def paper(c,hl,hr):
        if j=='c1' and up<1: letterpaper(c,hr[0],hr[1]-40,.45+.2*up,10,1)
    char(c,'sandia',270,1260,1.0,'smug' if j in('c1','c2') else 'neutral',m('SANDRA'),t,(.6,.4),hands=((-180,-140),(150+120*up,-480+250*up)) if j=='c1' else ((-180,-140),(240,-110)),front=paper)
    char(c,'perla',540,1260,1.02,'sad' if j=='c4' else 'shock',m('PERLA'),t,(0,.6),variant=DAY)
    char(c,'kike',810,1260,.96,'worried',m('KIKE'),t,(-.6,.4),hands=((-200,-130),(130,-130)))
    c.drawRect(R(-100,1200,W+200,900),P(None,sh=lin(0,1200,0,1500,['#8A5A32','#4A2A14']))); c.drawLine(-100,1202,W+100,1202,P(OUT,sw=8))
    if j!='c1' or up>=1: letterpaper(c,560,1290,.6,-84,1)
    candlef(c,930,1330,t,.8)
    if j=='c4':
        k=ease(u/.5); ell(c,600,1300,150,70,P(C('#F5CF25',int(150*k)),blur=6))
    c.restore()
    c.drawRect(R(0,0,W,H),P(None,sh=rad(540,800,1300,[C('#FFB040',35),C('#000000',0),C('#05020A',200)],[0,.45,1])))

def contract(c,u,d,t,m,L):
    j=L['id']; c.drawRect(R(0,0,W,H),P(None,sh=rad(540,760,1200,['#6A3A18','#1A0A04'])))
    z={'c5':1.0+.35*ease(u/d),'c6':1.55,'c7':1.6+.04*u}[j]; fy={'c5':780+230*ease(u/d),'c6':1010,'c7':1010}[j]
    c.save(); cam(c,540,fy,z); c.translate(540,800); c.rotate(-1.5)
    c.drawRect(R(-420,-560,840,1100),P(C('#000000',150),blur=20)); fo(c,skia.Path().addRect(R(-430,-580,860,1090)),P(None,sh=lin(-400,-500,400,500,['#FFF9E8','#EEDDB4'])),8)
    text(c,'CONTRATO DE VENTA',0,-470,'title',64,'#5A2A14'); text(c,'Hacienda La Dulzura',0,-400,'hand',62,'#1F3A8A')
    for i in range(7): c.drawLine(-340,-320+i*46,340-(i%3)*60,-320+i*46,P(C('#5A4A3A',170),sw=7))
    text(c,'Perla',-170,60,'hand',80,'#1F3A8A'); c.drawLine(-320,80,-20,80,P(OUT,sw=4)); text(c,'Vendedora',-170,118,'hand',40,'#5A4A3A')
    text(c,'L. Limón',190,60,'hand',80,'#1F3A8A'); c.drawLine(40,80,340,80,P(OUT,sw=4)); text(c,'Comprador',190,118,'hand',40,'#5A4A3A')
    # letra pequeña
    text(c,'Cláusula 7: esta venta solo vale',0,214,'sub',30,'#3A2A1A'); text(c,'con la firma del dueño: DON PERAL.',0,256,'sub',30,'#3A2A1A')
    if j=='c7' or (j=='c6' and u>.6):
        g=1 if j=='c7' else ease((u-.6)/.4)
        c.drawOval(skia.Rect(-330,170,330,290),P(C('#D3122E',int(255*g)),sw=10))
    # sello de la propiedad
    if j in('c6','c7'):
        k=back(u/.4) if j=='c6' else 1
        c.save(); c.translate(250,-150); c.rotate(-14); c.scale(k,k); c.drawCircle(0,0,100,P(C('#B3122A',200),sw=10)); text(c,'DUEÑO:',0,-14,'title',36,C('#B3122A',220)); text(c,'DON PERAL',0,30,'title',38,C('#B3122A',220)); c.restore()
    c.restore(); vig(c,190,'#0A0402')

def hope(c,u,d,t,m,L):
    close_bg(c,t,'#9BE06A','#1E5A28')
    k=back(u/.5)
    c.save(); cam(c,540,700,1.0+.04*u)
    char(c,'perla',540,1500,1.9,'happy',m('PERLA'),t,(0,-.3),variant=DAY,hands=((-220,-380-80*k),(220,-380-80*k)))
    c.restore(); petals(c,t,18,'#FFE9A8'); vig(c,160,'#06200A')

@cached
def house_bg(c,_=0):
    c.drawRect(R(-100,-100,W+200,H+200),P(None,sh=lin(0,0,0,1300,['#070B24','#1A2250','#2A2A5A'])))
    ell(c,200,300,90,90,P('#F4F2DC')); ell(c,200,300,170,170,P(C('#E8EEFF',50),blur=40))
    r=random.Random(2)
    for i in range(40): ell(c,r.random()*W,r.random()*700,2.5,2.5,P(C('#FFFFFF',180)))
    fo(c,skia.Path().addRect(R(-60,560,860,800)),P(None,sh=lin(-60,0,800,0,['#6A4426','#3A2414'])),8)
    for i in range(10): c.drawLine(-60,600+i*80,800,600+i*80,P(C('#24160C',200),sw=5))
    fo(c,poly([(-120,580),(370,330),(860,580)]),'#3A2028',8)
    c.drawRect(R(-100,1360,W+200,700),P(None,sh=lin(0,1360,0,1900,['#1E3A24','#0A160C'])))
def window(c,u,d,t,m,L):
    c.save(); cam(c,560,1000,1.0+.06*u); house_bg(c,0)
    # ventana encendida con las tres siluetas adentro
    wx,wy,ww,wh=180,760,420,360
    c.drawRect(R(wx,wy,ww,wh),P(None,sh=rad(wx+ww/2,wy+wh/2,320,['#FFE2A0','#E8902A'])))
    c.save(); c.clipRect(R(wx,wy,ww,wh))
    for k_,x,s in(('sandia',260,.42),('perla',390,.44),('kike',520,.4)): sil(c,x,wy+wh+40,s,t,eyes=0,hat=0,col='#3A1A0A')
    c.restore()
    fo(c,skia.Path().addRect(R(wx,wy,ww,wh)),P(C('#000000',0)),14,C('#6B3A1C')); c.drawLine(wx+ww/2,wy,wx+ww/2,wy+wh,P('#6B3A1C',sw=14)); c.drawLine(wx,wy+wh/2,wx+ww,wy+wh/2,P('#6B3A1C',sw=14))
    c.drawPath(poly([(wx,wy+wh),(wx+ww,wy+wh),(wx+ww+260,1500),(wx-120,1500)]),P(C('#FFD38A',50)))
    pk=ease(u/1.0)
    char(c,'limon',860-60*pk,1450,1.1,'evil',0,t,(-1,-.2),tilt=-10*pk,hands=((-170,-330),(150,-150)))
    c.restore(); vig(c,200,'#02030F')
def office(c,u,d,t,m,L):
    close_bg(c,t,'#7A1A28','#120206')
    j=L['id']; sh=12*max(0,1-u/.5) if j=='w3' else 0
    c.save(); cam(c,540,720,1.0+.04*u,sh*sin(u*70),0)
    char(c,'limon',540,1520,1.95,'smug' if j=='w2' else 'evil',m('LISANDRO'),t,(0,0) if j=='w2' else (.2,-.1),hands=((-230,-200),(240,-200)) if j=='w2' else ((-250,-330),(260,-160)))
    c.restore(); candlef(c,150,1700,t,1.2)
    if j=='w3' and u<.6: lines(c,t,'#FFD0D0',int(90*(1-u/.6)))
    vig(c,200,'#05000A')

def poster(c,x,y,s=1,rot=0,t=0,tear=0):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s)
    fo(c,skia.Path().addRect(R(-150,-210,300,420)),P(None,sh=lin(0,-210,0,210,['#FFF2D0','#E6CC94'])),6)
    text(c,'SE BUSCA',0,-150,'title',62,'#B3122A')
    c.save(); c.clipRect(R(-120,-125,240,200)); c.drawRect(R(-120,-125,240,200),P('#F7E6BC')); char(c,'peral',0,190,.48,'neutral',0,t); c.restore()
    c.drawRect(R(-120,-125,240,200),P(OUT,sw=4))
    text(c,'DON PERAL',0,122,'title',46,'#3A2010'); text(c,'RECOMPENSA',0,160,'title',28,'#B3122A'); text(c,'1000 monedas de oro',0,194,'sub',22,'#3A2010')
    for a,b in((-140,-200),(140,-200)): ell(c,a,b,7,7,P('#8A8A8A'))
    c.restore()
def ground(c,dark=0): c.drawRect(R(0,0,W,H),P('#8A6A4A' if not dark else '#22202A'))
@cached
def town_bg(c,dark=0):
    c.drawRect(R(-100,-100,W+200,H+200),P(None,sh=lin(0,0,0,900,['#7EC8F0','#CDEBF7'] if not dark else ['#2A2A4A','#4A4A6A'])))
    for x,w,h,col in((-80,330,700,'#F2B6A0'),(240,300,820,'#F7E1A0'),(530,320,760,'#A8D8C8'),(840,320,700,'#E8B8D8')):
        col2=col if not dark else '#4A3E52'
        fo(c,skia.Path().addRect(R(x,1250-h,w,h)),col2,8); fo(c,poly([(x-20,1260-h),(x+w/2,1170-h),(x+w+20,1260-h)]),'#C4552A' if not dark else '#2A1E2A',8)
        for i in range(2):
            for k in range(2): fo(c,skia.Path().addRect(R(x+40+k*(w-150),1250-h+80+i*170,70,100)),'#5A7AB0' if not dark else '#1A1A2A',5)
    c.drawRect(R(-100,1250,W+200,800),P(None,sh=lin(0,1250,0,1900,['#C9A87A','#8A6A4A'] if not dark else ['#4A4050','#22202A'])))
    for i in range(8): c.drawLine(-100,1290+i*i*12+i*14,W+100,1290+i*i*12+i*14,P(C('#5A4030',120),sw=4))
def posters(c,u,d,t,m,L):
    j=L['id']
    ground(c); c.save(); cam(c,540,1000 if j=='p1' else 1050,1.0+.04*u if j=='p1' else 1.25+.03*u); town_bg(c,0)
    spots=((150,880,-6),(420,760,4),(700,860,-3),(950,780,5))
    for i,(x,y,r) in enumerate(spots):
        k=back((u-.4-i*.5)/.3) if j=='p1' else 1
        if k>0: poster(c,x,y,.8*k,r,t)
    if j=='p1':
        char(c,'coco',780,1500,.95,'neutral',0,t,(-.5,-.4),hands=((-200,-420),(170,-150)))
    else:
        char(c,'coco',220,1520,.9,'neutral',0,t,(.5,0))
        char(c,'limon',650,1560,1.15,'evil',m('LISANDRO'),t,(-.3,.1),hands=((-230,-360),(280,-420)),front=lambda c,hl,hr:moneybag(c,hr[0],hr[1]-50,1.2))
    c.restore(); vig(c,130,'#1A0A10')
def poster2(c,u,d,t,m,L):
    j=L['id']
    ground(c); c.save(); cam(c,540,980,1.3+.03*u); town_bg(c,0)
    poster(c,540,850,1.25,-2,t)
    char(c,'sandia',220,1560,1.0,'angry' if j=='p4' else 'shock',m('SANDRA'),t,(.6,-.5))
    char(c,'perla',540,1620,1.1,'cry' if j=='p3' else 'shock',m('PERLA'),t,(0,-.6),variant=DAY,hands=((-200,-330),(200,-330)))
    char(c,'kike',870,1560,.95,'shock',0,t,(-.6,-.5))
    c.restore(); vig(c,150,'#1A0A10')
    if j=='p3' and u<.5: lines(c,t,'#FFFFFF',int(90*(1-u/.5)))

def hatman(c,u,d,t,m,L):
    ground(c,1); c.save(); cam(c,540,1000,1.05+.04*u); town_bg(c,1)
    c.drawRect(R(-100,-100,W+200,H+200),P(C('#0A0A20',120)))
    tr=ease((u-1.6)/.6); fall=max(0,u-2.2)
    px,py=640,860+tr*30+fall*fall*900; rot=4+tr*14+fall*60
    sx=330+90*ease(u/1.4)
    sil(c,sx,1450,.95,t,eyes=1,hat=1,col='#0A0A14')
    hx,hy=sx+120+120*ease((u-.8)/.8)-60*tr,1450-560*.95+40
    limb(c,sx+120,1450-300*.95,hx,hy,'#0A0A14',w=30,bend=-30,handcol='#0A0A14')
    poster(c,px,py,.95,rot,t)
    if tr>0 and tr<1: lines(c,t,'#FFE9B0',int(60*(1-tr)))
    c.restore(); vig(c,230,'#02030F')

def end(c,u,d,t,m,L):
    ground(c,1); c.save(); cam(c,540,1000,1.0+.03*u); town_bg(c,1); c.restore()
    c.drawRect(R(0,0,W,H),P(C('#0A0A20',140)))
    for i,(x,y,r) in enumerate(((180,980,-6),(540,1000,3),(900,980,-4))): poster(c,x,y,.85,r,t)
    vig(c,200,'#02030F')
    k=back(u/.4); c.save(); c.translate(540,330); c.scale(k,k); text(c,'¿QUIÉN LO ENCONTRARÁ',0,0,'title',96,'#FFFFFF','#1A0614',26,maxw=980); text(c,'PRIMERO?',0,135,'title',150,'#FFD23C','#1A0614',30,maxw=960); c.restore()
    w=u-1.5
    if w>0:
        k=back(w/.4)*(1+.03*sin(t*6)); c.save(); c.translate(540,1395); c.scale(k,k); fo(c,skia.Path().addRoundRect(R(-400,-78,800,156),78,78),P(None,sh=lin(0,-78,0,78,['#FF4A78','#C4123F'])),10,C('#FFFFFF')); text(c,'Comenta FIRMA',0,32,'title',100,'#FFFFFF','#6B0A26',12,maxw=740); c.restore()
        text(c,'para el CAPÍTULO 4',540,1555,'title',78,'#FFE9A8','#1A0614',20)
S=dict(lock=lock,rescue=rescue,title=title,walk=walk,walk2=walk2,flash1=flash1,flash2=flash2,pact=pact,table=table,contract=contract,hope=hope,window=window,office=office,posters=posters,poster2=poster2,hatman=hatman,end=end)
