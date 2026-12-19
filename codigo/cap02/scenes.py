# Escenas del Capítulo 2: La carta. Cada escena: f(c, u=tiempo en escena, d=duración, t=tiempo global, m=boca(personaje), L=línea)
from base import *
WET='vestido mojado'        # Perla esa noche (vestido de novia mojado, sin velo)
DAY=''                      # Perla de diario (falda rosada de puntos y flor rosada)

def chase(c,u,d,t,m,L):
    sh=12*max(0,1-u/.7)
    c.save(); cam(c,600,880,1.12-.03*ease(u/3),sh*sin(u*70),sh*cos(u*50)); gate_bg(c,0); gate(c,t)
    run=ease((u-.2)/1.6)
    # silueta huye a la derecha; el sombrero sale volando y cae
    sx=930+600*ease((u-.5)/1.6)
    sil(c,sx,1300,.78,t,eyes=u<1.0,hat=u<.9)
    k=(u-.9)/1.3
    if u>=.9:
        kk=min(1,k); hx=930-90*kk; hy=min(1350,900-380*sin(pi*kk*.8)+520*kk*kk)
    bush(c,945,1270,1.15)
    char(c,'kike',150+120*run,1385,1.0,'shock',m('KIKE'),t,(1,0),walk=1 if 0<run<1 else 0,front=lambda c,a,b:umb(c,b[0],b[1]))
    char(c,'perla',330+230*run,1380,1.08,'angry' if u<1.6 else 'shock',m('PERLA'),t,(1,0),variant=WET,walk=1 if 0<run<1 else 0,hands=((-120,-200),(250,-420)) if u<1.6 else None)
    if u>=.9: strawhat(c,hx,hy,.62,(1-kk)*40-6)
    c.restore(); storm(c,t); vig(c,200,'#02030F')
    if u<.9: lines(c,t,a=int(90*(1-u/.9)))

def hat(c,u,d,t,m,L):
    c.save(); cam(c,540,980,1.35+.03*u); gate_bg(c,0)
    up=ease((u-d*.48)/.6)
    def hold(c,hl,hr):
        if up>0: strawhat(c,(hl[0]+hr[0])/2,hl[1]-40,.55,-6)
    if up<=0: strawhat(c,560,1350,.75,-4)
    char(c,'kike',250,1390,1.05,'shock' if m('KIKE')<.08 else 'worried',m('KIKE'),t,(.6,.8),hands=((-150,-210),(240,-120)))
    char(c,'perla',780,1390,1.08,'sad' if up<.5 else 'cry',m('PERLA'),t,(-.5,.8) if up<.5 else (-.2,.6),variant=WET,hands=((-200+60*up,-130-190*up),(110,-120-200*up)) if up>0 else ((-230,-60),(110,-130)),front=hold)
    c.restore(); rain(c,t,120,140); vig(c,200,'#02030F')

def title(c,u,d,t,m,L):
    c.save(); cam(c,540,820,1.1); hac_bg(c,1); c.restore(); c.drawRect(R(0,0,W,H),P(C('#0B0620',150)))
    a=back(u/.45); b=back((u-.15)/.45)
    char(c,'limon',850+500*(1-a),1390,1.12,'evil',0,t,(-.7,0))
    char(c,'kike',230-500*(1-a),1395,1.02,'worried',0,t,(.8,0),front=lambda c,a_,b_:envelope(c,b_[0],b_[1]-40,1.2))
    char(c,'perla',545,1440,1.2,'sad',0,t,(0,.2),variant=WET,hands=((-90,-130),(90,-130)))
    bigtitle(c,400,k=max(.01,b))
    k=ease((u-.9)/.3)
    if k>0:
        c.save(); c.translate(540,680); c.scale(k,k); fo(c,skia.Path().addRoundRect(R(-330,-52,660,104),52,52),'#D3122E',8,C('#FFE9A8')); text(c,'CAP. 2: LA CARTA',0,24,'title',70); c.restore()
    rain(c,t,90,120)

@cached
def room_bg(c,_=0):
    c.drawRect(R(-100,-100,W+200,H+200),P(None,sh=lin(0,0,0,1400,['#2A1810','#4A2A18','#2A1608'])))
    for i in range(-1,12): c.drawLine(i*100,-100,i*100,1300,P(C('#1A0C06',160),sw=6))
    # ventana con lluvia
    fo(c,skia.Path().addRect(R(640,260,330,420)),P(None,sh=lin(0,260,0,680,['#141C40','#2C3A6A'])),14,C('#6B3A1C'))
    c.drawLine(805,260,805,680,P('#6B3A1C',sw=14)); c.drawLine(640,470,970,470,P('#6B3A1C',sw=14))
    ell(c,720,340,30,30,P(C('#E8EEFF',120),blur=8))
    # cuadro
    fo(c,skia.Path().addRect(R(120,330,250,200)),'#C9A86A',10,C('#5A3A1C')); text(c,'P',245,465,'title',120,'#8DB02B')
    # mesa
    c.drawRect(R(-100,1200,W+200,900),P(None,sh=lin(0,1200,0,1500,['#8A5A32','#4A2A14'])))
    c.drawLine(-100,1202,W+100,1202,P(OUT,sw=8))
def candlef(c,x,y,t,s=1):
    f=1+.08*sin(t*17)+.05*sin(t*29)
    ell(c,x,y-150*s,260*s*f,260*s*f,P(C('#FFB040',60),blur=50))
    fo(c,skia.Path().addRoundRect(R(x-28*s,y-120*s,56*s,120*s),8,8),'#FFF3D6',5)
    q=skia.Path(); q.moveTo(x,y-205*s*f); q.cubicTo(x+26*s,y-160*s,x+20*s,y-122*s,x,y-122*s); q.cubicTo(x-20*s,y-122*s,x-26*s,y-160*s,x,y-205*s*f)
    c.drawPath(q,P('#FFD23C')); ell(c,x,y-140*s,9*s,16*s,P('#FFFFFF'))
    fo(c,oval(x,y,70*s,16*s),'#B8862A',5)
def rainwin(c,t):
    c.save(); c.clipRect(R(640,260,330,420)); r=random.Random(3)
    for i in range(30):
        x=640+r.random()*330; y=260+(r.random()*420+t*700)%420; c.drawLine(x,y,x-4,y+26,P(C('#BFE0FF',120),sw=3))
    c.restore()
def letterpaper(c,x,y,s,rot,side):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s*abs(side)+.001,s)
    fo(c,skia.Path().addRect(R(-120,-160,240,320)),P(None,sh=lin(-120,-160,120,160,['#FFF9E6','#F0DDB0'])),6)
    if side>0:
        for i in range(6): c.drawLine(-90,-110+i*42,90-(i%3)*20,-110+i*42,P(C('#1F3A8A',200),sw=6))
    else:
        q=skia.Path(); q.moveTo(-100,-40); q.cubicTo(-40,-90,20,10,100,-60); c.drawPath(q,P('#2A3FA0',sw=6))
        for i in range(5): ell(c,-80+i*38,40+10*sin(i),8,8,P('#B3122A'))
        c.drawLine(40,70,80,110,P('#D3122E',sw=10)); c.drawLine(80,70,40,110,P('#D3122E',sw=10))
    c.restore()
def candle(c,u,d,t,m,L):
    c.save(); cam(c,540,900,1.08+.02*u); room_bg(c,0); rainwin(c,t)
    flip=L['id']=='m2'
    fl=ease((u-(d*.62))/.5) if True else 0
    char(c,'kike',800,1260,1.0,'shock' if flip else 'worried',m('KIKE'),t,(-.8,.3),hands=((-200,-260) if flip else (-150,-130),(120,-130)))
    char(c,'perla',330,1260,1.05,'sad' if not flip else 'shock',m('PERLA'),t,(.6,.5),variant=WET)
    c.drawRect(R(-100,1200,W+200,900),P(None,sh=lin(0,1200,0,1500,['#8A5A32','#4A2A14']))); c.drawLine(-100,1202,W+100,1202,P(OUT,sw=8))
    candlef(c,880,1330,t,.9)
    side=cos(pi*fl)
    letterpaper(c,480,1300,1.2,-6,side if abs(side)>.02 else .02)
    c.restore()
    c.drawRect(R(0,0,W,H),P(None,sh=rad(860,780,1300,[C('#FFB040',40),C('#000000',0),C('#05020A',200)],[0,.45,1])))
def candle2(c,u,d,t,m,L):
    c.save(); z=1.5+.04*u; foc=(380,950) if L['who']=='PERLA' else (760,950); cam(c,*foc,z); room_bg(c,0); rainwin(c,t)
    char(c,'kike',800,1260,1.0,'worried',m('KIKE'),t,(-.8,0))
    char(c,'perla',330,1260,1.05,'angry' if L['who']=='PERLA' else 'sad',m('PERLA'),t,(.7,0) if L['who']!='PERLA' else (0,0),variant=WET,hands=((-160,-130),(150,-330)) if L['who']=='PERLA' else None)
    c.drawRect(R(-100,1200,W+200,900),P(None,sh=lin(0,1200,0,1500,['#8A5A32','#4A2A14']))); c.drawLine(-100,1202,W+100,1202,P(OUT,sw=8))
    candlef(c,590,1330,t,.9)
    c.restore(); c.drawRect(R(0,0,W,H),P(None,sh=rad(540,800,1300,[C('#FFB040',30),C('#000000',0),C('#05020A',210)],[0,.45,1])))

def mapscene(c,u,d,t,m,L):
    c.drawRect(R(0,0,W,H),P(None,sh=rad(540,760,1200,['#6A3A18','#1A0A04'])))
    c.save(); cam(c,540,800,1.0+.05*u); c.translate(540,790); c.rotate(-2+sin(t*1.1))
    c.drawRect(R(-420,-520,840,1060),P(C('#000000',140),blur=20)); fo(c,skia.Path().addRect(R(-430,-540,860,1050)),P(None,sh=lin(-400,-500,400,500,['#FFF4D6','#E8C890'])),8)
    # mar
    q=skia.Path(); q.moveTo(-430,40); q.cubicTo(-250,-20,-120,120,40,60); q.cubicTo(180,10,300,90,430,40); q.lineTo(430,510); q.lineTo(-430,510); q.close(); c.drawPath(q,P(C('#7FB2D8',150)))
    for i in range(4):
        for j in range(4): x=-330+j*210+(60 if i%2 else 0); y=170+i*85; c.drawPath(path2([(x-30,y),(x,y-18),(x+30,y)]),P(C('#2A5A8A',200),sw=5))
    c.drawPath(q,P('#2A3FA0',sw=5))
    # hacienda (casita) y camino punteado
    fo(c,poly([(-330,-300),(-260,-360),(-190,-300)]),'#D2553A',5); fo(c,skia.Path().addRect(R(-320,-300,120,90)),'#FFF3DC',5)
    text(c,'La Dulzura',-260,-160,'hand',58,'#1F3A8A')
    k=ease(u/1.2); pth=skia.Path(); pth.moveTo(-200,-240); pth.cubicTo(0,-300,100,-120,130,30)
    pm=skia.PathMeasure(pth,False); Ln=pm.getLength(); n=int(22*k)
    for i in range(n):
        p0,_=pm.getPosTan(i/22*Ln); p1,_=pm.getPosTan((i+.5)/22*Ln); c.drawLine(p0.x(),p0.y(),p1.x(),p1.y(),P('#2A3FA0',sw=7))
    # muelle
    c.drawRect(R(110,40,46,260),P('#8A5A32')); c.drawRect(R(110,40,46,260),P(OUT,sw=4))
    for i in range(6): c.drawLine(110,70+i*40,156,70+i*40,P(OUT,sw=3))
    text(c,'muelle viejo',220,-40,'hand',64,'#1F3A8A')
    # la equis aparece
    x_=ease((u-1.3)/.5)
    if x_>0:
        a,b=133,250; r=70
        c.drawLine(a-r,b-r,a-r+2*r*min(1,x_*2),b-r+2*r*min(1,x_*2),P('#D3122E',sw=18))
        if x_>.5: k2=(x_-.5)*2; c.drawLine(a+r,b-r,a+r-2*r*k2,b-r+2*r*k2,P('#D3122E',sw=18))
        ell(c,a,b,120,120,P(C('#FF3B55',int(60*x_)),blur=20))
    text(c,'Hija, búscame donde',-10,-440,'hand',70,'#1F3A8A'); text(c,'duerme La Dulzura.',-10,-370,'hand',70,'#1F3A8A')
    limb(c,-560,700,-380,380,SP['perla']['limb'],w=90,bend=20); limb(c,560,700,395,300,SP['perla']['limb'],w=90,bend=-20)
    c.restore(); vig(c,200,'#0A0402')

@cached
def pier_bg(c,_=0):
    c.drawRect(R(-100,-100,W+200,H+200),P(None,sh=lin(0,0,0,1000,['#6A4A9A','#F08A6A','#FFD9A0'])))
    ell(c,250,900,150,150,P('#FFF2C0')); ell(c,250,900,260,260,P(C('#FFF2C0',90),blur=40))
    c.drawRect(R(-100,900,W+200,1100),P(None,sh=lin(0,900,0,1700,['#5A7AB0','#1E3A6A'])))
    for i in range(12): ell(c,250,940+i*30,120-i*7,5,P(C('#FFE9B0',150)))
    # muelle en perspectiva
    c.drawPath(poly([(380,1000),(700,1000),(1180,1900),(-40,1900)]),P(None,sh=lin(0,1000,0,1900,['#A0714A','#6A4426'])))
    for i in range(14): y=1000+(i/13)**1.6*900; c.drawLine(380-420*(y-1000)/900,y,700+480*(y-1000)/900,y,P(C('#3A2010',150),sw=3+i*.5))
    for sd,x0,x1 in((-1,380,-40),(1,700,1180)):
        for i in range(5): u=i/4; y=1000+u*u*900; x=x0+(x1-x0)*(y-1000)/900; c.drawRect(R(x-10-6*i,y-60-40*u,20+12*i,90+60*u),P('#5A3A1C'))
    # bodega del muelle
    fo(c,skia.Path().addRect(R(400,620,280,380)),P(None,sh=lin(400,0,680,0,['#8A6A4A','#5A3E28'])),8)
    fo(c,poly([(370,630),(540,520),(710,630)]),'#6A3A2A',8)
    fo(c,skia.Path().addRect(R(470,800,140,200)),'#3A2414',6); c.drawLine(540,800,540,1000,P(OUT,sw=5))
    fo(c,skia.Path().addRoundRect(R(430,680,220,54),8,8),'#E8D8B0',5); text(c,'MUELLE VIEJO',540,718,'title',32,'#5A2A14')
    for x,y in((780,300),(860,340),(150,380)):
        c.drawPath(path2([(x-26,y),(x-12,y-14),(x,y)]),P('#3A2A4A',sw=5)); c.drawPath(path2([(x,y),(x+12,y-14),(x+26,y)]),P('#3A2A4A',sw=5))
def pier(c,u,d,t,m,L):
    c.save(); cam(c,540,1000,1.0+.06*u); pier_bg(c,0)
    a=ease(u/d)
    char(c,'kike',300+250*a,1560-180*a,1.05-.25*a,'worried',0,t,(.5,-.3),walk=1,front=lambda c,_a,b:envelope(c,b[0],b[1]-30,1.0))
    char(c,'perla',620+180*a,1600-200*a,1.12-.27*a,'neutral',0,t,(.3,-.4),variant=DAY,walk=1)
    c.restore(); vig(c,140,'#1A0A20')

@cached
def shed_bg(c,dark=0):
    c.drawRect(R(-100,-100,W+200,H+200),P(None,sh=lin(0,0,0,1300,['#2A1A10','#5A3A22','#3A2414'])))
    r=random.Random(7)
    for i in range(-1,13):
        x=i*90; c.drawLine(x,-100,x,1250,P('#1A0E06',sw=5))
        if r.random()<.6: c.drawLine(x+2,-100,x+2,1250,P(C('#FFD9A0',110 if not dark else 40),sw=3))
    for i in range(4):
        x=150+i*250; c.drawPath(poly([(x,0),(x+40,0),(x+340,1250),(x+220,1250)]),P(C('#FFE2A8',38 if not dark else 10)))
    c.drawRect(R(-100,1150,W+200,900),P(None,sh=lin(0,1150,0,1900,['#7A5232','#3A2210'])))
    for i in range(8): c.drawLine(-100,1150+i*i*14+i*20,W+100,1150+i*i*14+i*20,P(C('#1A0E06',140),sw=4))
    for x,y in((120,300),(980,420)): c.drawCircle(x,y,60,P('#C9B48A',sw=10)); c.drawCircle(x,y,40,P('#C9B48A',sw=8))
def boatd(c,x,y,s,hole=0):
    c.save(); c.translate(x,y); c.scale(s,s)
    for sx in(-220,220): fo(c,poly([(sx-50,40),(sx+50,40),(sx+30,140),(sx-30,140)]),'#5A3A1C',6)
    q=skia.Path(); q.moveTo(-420,-170); q.lineTo(400,-190); q.lineTo(470,-230); q.cubicTo(420,-60,300,60,180,70); q.lineTo(-300,70); q.cubicTo(-380,40,-410,-60,-420,-170); q.close()
    fo(c,q,P(None,sh=lin(0,-200,0,70,['#FFFFFF','#E6E2D6','#C9C2B0'])),9)
    c.save(); c.clipPath(q,True); c.drawRect(R(-500,-10,1000,120),P('#B3122A')); c.drawRect(R(-500,-80,1000,26),P('#2F66A3')); c.restore(); c.drawPath(q,P(OUT,sw=9))
    for i in range(5): c.drawLine(-380+i*160,-160,-380+i*160+20,50,P(C('#8A7A60',90),sw=3))
    text(c,'LA DULZURA',20,-108,'title',78,'#2F66A3','#FFFFFF',8)
    if hole:
        hx,hy=240,-20
        for a in range(10):
            an=a*pi/5; c.drawLine(hx+48*cos(an),hy+44*sin(an),hx+(70+12*(a%2))*cos(an),hy+(64+12*(a%2))*sin(an),P(OUT,sw=5))
        ell(c,hx,hy,50,46,P('#0A0604')); c.drawOval(skia.Rect(hx-50,hy-46,hx+50,hy+46),P(OUT,sw=6))
        for k in range(3): c.drawCircle(hx,hy,56+k*6,P(C('#3A2010',110),sw=2))
    c.restore()
def tarp(c,x,y,s,off):
    c.save(); c.translate(x-off*900,y); c.scale(s,s); c.rotate(-off*12)
    q=smooth([(-470,-250),(-200,-300),(100,-280),(480,-270),(500,0),(450,120),(150,90),(-150,130),(-460,110),(-500,-40)])
    fo(c,q,P(None,sh=lin(0,-300,0,130,['#8A9A6A','#4A5A3A'])),8)
    for i in range(6): c.drawPath(path2([(-380+i*150,-250),(-350+i*150,-60),(-400+i*150,100)]),P(C('#2A3A20',150),sw=5))
    c.restore()
def boat(c,u,d,t,m,L):
    sh=8*max(0,1-(u-.6)/.6) if u>.6 else 0
    c.save(); cam(c,540,980,1.0+.04*u,sh*sin(u*70),0); shed_bg(c,0)
    boatd(c,540,1080,1.05)
    off=ease((u-.1)/.6); tarp(c,540,1080,1.05,off)
    char(c,'kike',870,1420,.95,'shock',0,t,(-.6,-.2),front=lambda c,a,b:envelope(c,b[0],b[1]-30,1.0))
    char(c,'perla',260,1420,1.02,'shock' if u<.6 else ('cry' if m('PERLA')<.08 else 'shock'),m('PERLA'),t,(.6,-.3),variant=DAY,hands=((-180,-300),(240,-200-120*off)))
    c.restore()
    c.save(); c.drawRect(R(0,0,W,H),P(None,sh=rad(540,800,1300,[C('#000000',0),C('#000000',0),C('#0A0402',190)],[0,.5,1]))); c.restore()
    if .6<u<1.4: lines(c,t,'#FFE9B0',int(80*(1-(u-.6)/.8)))
def hole(c,u,d,t,m,L):
    z=1.0+.25*ease(u/1.6)
    c.save(); cam(c,700+80*ease(u/1.6),1000,1.7*z); shed_bg(c,0); boatd(c,540,1080,1.05,hole=1)
    for i in range(7): r=random.Random(i); ell(c,780+r.uniform(-40,40),1215+r.uniform(0,30),12,5,P('#C9A86A'))
    c.restore()
    char(c,'kike',780,1700,1.15,'angry' if m('KIKE')<.08 else 'worried',m('KIKE'),t,(-.8,-.3),hands=((-330,-420),(120,-160)))
    c.drawRect(R(0,0,W,H),P(None,sh=rad(540,800,1300,[C('#000000',0),C('#000000',0),C('#0A0402',200)],[0,.5,1])))
def hole2(c,u,d,t,m,L):
    close_bg(c,t,'#3A5AA8','#0A1030')
    s=8*max(0,1-u/.5); c.save(); cam(c,540,700,1.0+.05*u,s*sin(u*60),0)
    char(c,'perla',540,1500,2.05,'cry',m('PERLA'),t,(0,0),variant=DAY,hands=((-200,-300),(200,-300)))
    c.restore(); vig(c,190,'#02030F')
def spy(c,u,d,t,m,L):
    c.save(); cam(c,540,1000,1.05+.04*u); shed_bg(c,1)
    c.save(); c.translate(760,960); c.scale(.45,.45); boatd(c,0,0,1,hole=1); c.restore()
    char(c,'perla',650,1100,.42,'sad',0,t,(.5,0),variant=DAY); char(c,'kike',890,1100,.4,'worried',0,t,(-.5,0))
    pk=ease(u/.6)
    char(c,'limon',390,1500,1.3,'evil' if m('LISANDRO')<.08 or L['id']=='s2' else 'smug',m('LISANDRO'),t,(.9,.1),tilt=-8*pk,hands=((-160,-300),(200,-330)))
    for x,y,w,h in((-60,1220,330,300),(240,1290,300,240),(60,1060,260,170)):
        fo(c,skia.Path().addRect(R(x,y,w,h)),P(None,sh=lin(x,y,x+w,y+h,['#9A6A3A','#5A3A1C'])),8)
        c.drawLine(x,y,x+w,y+h,P(C('#3A2010',200),sw=8)); c.drawLine(x+w,y,x,y+h,P(C('#3A2010',200),sw=8))
    c.restore()
    c.drawRect(R(0,0,W,H),P(None,sh=rad(300,900,1100,[C('#000000',0),C('#0A0402',90),C('#0A0402',220)],[0,.5,1])))
def door(c,u,d,t,m,L):
    cl=ease((u-.6)/2.2); sh=16*max(0,1-(u-2.8)/.6) if u>2.8 else 0
    c.save(); cam(c,540,900,1.0+.03*u,sh*sin(u*80),sh*cos(u*60))
    c.drawRect(R(-200,-200,W+400,H+400),P('#24160C'))
    gap=320*(1-cl)
    c.drawRect(R(540-gap,380,2*gap,900),P(None,sh=lin(0,380,0,1280,['#FFE9B0','#FFC37A'])))
    if gap>60:
        c.save(); c.clipRect(R(540-gap,380,2*gap,900)); sil(c,540,1290,.75,t,eyes=0,hat=0,col='#1A1010'); c.restore()
    for sd in(-1,1):
        x0=540+sd*gap; q=poly([(x0,370),(x0+sd*520,370),(x0+sd*520,1290),(x0,1290)])
        fo(c,q,P(None,sh=lin(x0,0,x0+sd*520,0,['#6A4426','#3A2414'])),9)
        for i in range(1,5): c.drawLine(x0+sd*i*100,370,x0+sd*i*100,1290,P('#24160C',sw=5))
        c.drawLine(x0,600,x0+sd*520,1000,P('#24160C',sw=14))
    if gap>20 and gap<300:
        ell(c,540+gap-6,800,30,40,P(OUT)); ell(c,540+gap-6,800,24,34,P('#FFFFFF'))
    c.drawRect(R(-200,1290,W+400,900),P(None,sh=lin(0,1290,0,1900,['#5A3A22','#24160C'])))
    c.drawPath(poly([(540-gap,1290),(540+gap,1290),(540+gap*2.2,1920),(540-gap*2.2,1920)]),P(C('#FFD9A0',int(140*(1-cl)))))
    char(c,'perla',260,1560,1.0,'shock' if cl>.5 else 'sad',0,t,(.9,-.4),variant=DAY)
    char(c,'kike',820,1560,.95,'shock' if cl>.5 else 'worried',0,t,(-.9,-.4))
    c.restore()
    if u>2.8: lines(c,t,a=int(110*max(0,1-(u-2.8)/1.0)))
    vig(c,200,'#05020A')
def door2(c,u,d,t,m,L):
    c.save(); cam(c,540,850,1.15+.03*u); c.drawRect(R(-200,-200,W+400,H+400),P('#1A1008'))
    for sd in(-1,1):
        x0=540; q=poly([(x0,300),(x0+sd*560,300),(x0+sd*560,1290),(x0,1290)]); fo(c,q,P(None,sh=lin(x0,0,x0+sd*560,0,['#5A3A22','#2A1A0E'])),9)
        for i in range(1,6): c.drawLine(x0+sd*i*95,300,x0+sd*i*95,1290,P(C('#FFD9A0',90),sw=3))
    c.drawLine(540,300,540,1290,P(C('#FFD9A0',140),sw=4))
    c.drawRect(R(-200,1290,W+400,900),P(None,sh=lin(0,1290,0,1900,['#4A3020','#1A1008'])))
    bang=abs(sin(t*9)) if L['id']=='x3' else 0
    char(c,'perla',330,1500,1.25,'cry' if L['id']=='x3' else 'shock',m('PERLA'),t,(.6,-.5),variant=DAY,hands=((-60,-430-60*bang),(260,-470-60*bang)) if L['id']=='x3' else ((-210,-340),(210,-340)))
    char(c,'kike',800,1500,1.15,'shock',m('KIKE'),t,(-.5,0),hands=((-230,-360),(230,-360)))
    c.restore(); vig(c,220,'#05020A')
def end(c,u,d,t,m,L):
    c.drawRect(R(0,0,W,H),P(None,sh=lin(0,0,0,1300,['#0B1030','#2A2A5A','#4A3A6A'])))
    ell(c,820,360,110,110,P('#F4F2DC')); ell(c,820,360,200,200,P(C('#E8EEFF',60),blur=40))
    c.save(); c.translate(540,1250); s=1.6+.04*u; c.scale(s,s); c.translate(-540,-900)
    fo(c,skia.Path().addRect(R(330,520,420,440)),P(None,sh=lin(330,0,750,0,['#5A4A4A','#2A2020'])),8); fo(c,poly([(300,530),(540,400),(780,530)]),'#3A2028',8)
    fo(c,skia.Path().addRect(R(420,720,240,240)),'#2A1A10',6); c.drawLine(540,720,540,960,P(OUT,sw=5))
    for i in range(7): c.drawCircle(470+i*17,840+8*sin(i*.9),9,P('#9A9AA8',sw=5))
    fo(c,skia.Path().addRoundRect(R(515,850,50,44),6,6),'#B8862A',4); c.drawCircle(540,850,15,P('#B8862A',sw=6))
    c.drawRect(R(-100,960,W+200,300),P('#1E2A4A'))
    c.restore(); rain(c,t,40,70); vig(c,190,'#02030F')
    k=back(u/.4); c.save(); c.translate(540,300); c.scale(k,k); text(c,'¿QUIÉN LOS',0,0,'title',120,'#FFFFFF','#1A0614',28,maxw=960); text(c,'ENCERRÓ?',0,130,'title',140,'#FFD23C','#1A0614',30,maxw=960); c.restore()
    w=u-1.5
    if w>0:
        k=back(w/.4)*(1+.03*sin(t*6)); c.save(); c.translate(540,1395); c.scale(k,k); fo(c,skia.Path().addRoundRect(R(-420,-78,840,156),78,78),P(None,sh=lin(0,-78,0,78,['#FF4A78','#C4123F'])),10,C('#FFFFFF')); text(c,'Comenta MUELLE',0,32,'title',96,'#FFFFFF','#6B0A26',12,maxw=780); c.restore()
        text(c,'para el CAPÍTULO 3',540,1555,'title',78,'#FFE9A8','#1A0614',20)
S=dict(chase=chase,hat=hat,title=title,candle=candle,candle2=candle2,map=mapscene,pier=pier,boat=boat,hole=hole,hole2=hole2,spy=spy,door=door,door2=door2,end=end)
