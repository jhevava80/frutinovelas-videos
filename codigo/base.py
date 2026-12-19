# Fondos y utilidades de escena compartidas (tomados del Cap. 1 de La Pera Traicionada).
from eng import *
import functools
def cached(f):
    st={}
    @functools.wraps(f)
    def g(c,*a):
        if a not in st:
            s=skia.Surface(W+200,H+200); k=s.getCanvas(); k.translate(100,100); f(k,*a); st[a]=s.makeImageSnapshot()
        c.drawImage(st[a],-100,-100)
    return g
def flower(c,x,y,r,col,ctr='#FFE27A'):
    for a in range(6): ell(c,x+r*.62*cos(a*pi/3),y+r*.62*sin(a*pi/3),r*.5,r*.5,P(col))
    ell(c,x,y,r*.36,r*.36,P(ctr))
def petals(c,t,n=22,col='#FFC2D4'):
    r=random.Random(4)
    for i in range(n):
        x=(r.random()*W+60*sin(t*1.3+i))%W; y=(r.random()*H+t*(70+r.random()*80))%H
        c.save(); c.translate(x,y); c.rotate(t*80+i*50); ell(c,0,0,13,7,P(C(col,210))); c.restore()
def vig(c,a=150,col='#12040C'):
    c.drawRect(R(0,0,W,H),P(None,sh=rad(W/2,H*.45,1250,[C(col,0),C(col,0),C(col,a)],[0,.5,1])))
def cam(c,fx,fy,z,sx=0,sy=0):
    c.translate(W/2+sx,H*.43+sy); c.scale(z,z); c.translate(-fx,-fy)
def lines(c,t,col='#FFFFFF',a=110):
    r=random.Random(int(t*12))
    for i in range(34):
        an=r.random()*2*pi; w=r.uniform(.008,.03); r0=r.uniform(560,760); cx,cy=W/2,H*.43
        c.drawPath(poly([(cx+r0*cos(an),cy+r0*1.25*sin(an)),(cx+2000*cos(an-w),cy+2000*sin(an-w)),(cx+2000*cos(an+w),cy+2000*sin(an+w))]),P(C(col,a)))
def flash(c,a,col='#FFFFFF'):
    if a>0: c.drawRect(R(0,0,W,H),P(C(col,min(255,a*255))))
def close_bg(c,t,a,b):
    c.drawRect(R(0,0,W,H),P(None,sh=rad(540,820,1300,[a,b])))
    c.save(); c.translate(540,820); c.rotate(t*6)
    for i in range(12): c.rotate(30); c.drawPath(poly([(0,0),(-150,-1700),(150,-1700)]),P(C('#FFFFFF',16)))
    c.restore()
def bigtitle(c,y,s1='LA PERA',s2='TRAICIONADA',k=1):
    c.save(); c.translate(540,y); c.scale(k,k)
    for s,yy,sz,g in((s1,0,190,['#FFF7B0','#FFD23C','#F29A1E']),(s2,165,168,['#FFFFFF','#FFC4D6','#FF5C8A'])):
        f=font('title',sz); w=f.measureText(s); z=min(1,960/w)
        text(c,s,0,yy+10,'title',sz*z,'#2A0614','#2A0614',46); text(c,s,0,yy,'title',sz*z,'#8E0B2E','#8E0B2E',26); text(c,s,0,yy,'title',sz*z,sh=lin(0,yy-sz*.75,0,yy,g))
    c.restore()
def wave(c,y,amp,ph,col,t):
    q=skia.Path(); q.moveTo(-120,H+100); q.lineTo(-120,y)
    for i in range(0,14):
        x=-120+i*100; q.quadTo(x+50,y+amp*sin(i*1.7+ph+t*2.2)-amp,x+100,y+amp*.4*sin(i+ph+t*2))
    q.lineTo(W+400,H+100); q.close(); c.drawPath(q,P(col)); c.drawPath(q,P(C('#FFFFFF',70),sw=6))
def rain(c,t,n=120,a=150):
    r=random.Random(9); p=P(C('#BFE0FF',a),sw=4)
    for i in range(n):
        x=r.random()*(W+300); y=(r.random()*H+t*(1500+r.random()*600))%(H+100)-50; c.drawLine(x-y*.12,y,x-y*.12-9,y+56,p)
@cached
def hac_bg(c,night=0):
    if night: s=['#0B1030','#1E2A55','#3A4470']; g=['#24402F','#14261D']; hl=['#1B3040','#1F3A38']
    else: s=['#FF9D5C','#FFC97A','#FFF0C2']; g=['#9CCB4C','#4F8A2E']; hl=['#C7B65A','#8FB34A']
    c.drawRect(R(-100,-100,W+200,H+200),P(None,sh=lin(0,0,0,1050,s)))
    if not night: ell(c,820,420,120,120,P('#FFF6CF')); ell(c,820,420,200,200,P(C('#FFF6CF',80),blur=40))
    for y,cx,r,co in((1000,150,560,hl[0]),(1040,900,620,hl[1])): ell(c,cx,y+200,r,360,P(co))
    c.drawRect(R(-100,1060,W+200,1000),P(None,sh=lin(0,1060,0,1800,g)))
    w1,w2=('#FFF3DC','#E3B98F') if not night else ('#8E90B5','#565A86')
    fo(c,skia.Path().addRect(R(190,640,700,460)),P(None,sh=lin(190,0,890,0,[w1,w2])),9)
    rf='#D2553A' if not night else '#5E2A40'
    fo(c,poly([(130,650),(250,480),(830,480),(950,650)]),rf,9)
    for i in range(12): c.drawLine(262+i*50,490,180+i*66,642,P(C('#3A1420',90),sw=5))
    fo(c,skia.Path().addRect(R(440,380,200,270)),w1,9); fo(c,poly([(410,390),(540,270),(670,390)]),rf,9); fo(c,oval(540,480,48,60),'#F5C542' if night else '#8FC9E8',8)
    for x in(260,390,630,760):
        q=skia.Path(); q.moveTo(x-5,900); q.lineTo(x-5,760); q.cubicTo(x-5,690,x+85,690,x+85,760); q.lineTo(x+85,900); q.close(); fo(c,q,'#FFD76B' if night else '#8FC9E8',8); c.drawLine(x+40,710,x+40,898,P(OUT,sw=6)); c.drawLine(x-5,810,x+85,810,P(OUT,sw=6))
    q=skia.Path(); q.moveTo(490,1100); q.lineTo(490,930); q.cubicTo(490,850,600,850,600,930); q.lineTo(600,1100); q.close(); fo(c,q,'#7A3A1C',9); ell(c,582,1000,8,8,P('#F5C542'))
    fo(c,skia.Path().addRoundRect(R(300,585,480,70),14,14),'#FFF0C8' if not night else '#A9A6C8',7); text(c,'HACIENDA LA DULZURA',540,636,'title',44,'#7A1E34' if not night else '#20244A')
    c.drawPath(poly([(490,1100),(600,1100),(820,2020),(260,2020)]),P(None,sh=lin(0,1100,0,1900,['#E8CF9A','#B58F5A'] if not night else ['#5A5878','#2E2E48'])))
    for x,y,r in((60,1010,130),(1020,1020,140)):
        c.drawLine(x,y,x,y+170,P('#5A3A1C',sw=34)); ell(c,x,y-60,r,r*1.1,P(OUT)); ell(c,x,y-60,r-8,r*1.1-8,P(None,sh=rad(x-30,y-110,r*1.4,['#8FCB4A','#3A7A2A'] if not night else ['#2F5A48','#12281F'])))
        for a in range(6): ell(c,x+r*.6*cos(a*1.1),y-60+r*.65*sin(a*1.1),15,20,P('#DDE35A' if not night else '#8A9A4A'))
@cached
def gate_bg(c,_=0):
    c.save(); c.translate(540,600); c.scale(.8,.8); c.translate(-540,-640); hac_bg.__wrapped__(c,1); c.restore()
    c.drawRect(R(-100,1120,W+200,900),P(None,sh=lin(0,1120,0,1800,['#3A3A56','#1A1A2C'])))
    for i in range(6): ell(c,120+i*190,1430+((i*83)%150),120,18,P(C('#7C8CC0',60)))
def gate(c,t,lock=1):
    for x in(70,1010): fo(c,skia.Path().addRect(R(x-60,560,120,640)),P(None,sh=lin(x-60,0,x+60,0,['#9A8A92','#5A4E60'])),8); fo(c,skia.Path().addRoundRect(R(x-76,520,152,52),10,10),'#B0A0A8',8); ell(c,x,470,40,44,P('#FFE27A')); ell(c,x,470,90,90,P(C('#FFE27A',70),blur=24))
    for i in range(13): x=150+i*65; yy=640-60*sin(i/12*pi); c.drawLine(x,yy,x,1190,P('#14141F',sw=15)); c.drawPath(poly([(x-14,yy),(x,yy-42),(x+14,yy)]),P('#14141F'))
    for y in(740,1130): c.drawLine(135,y,945,y,P('#14141F',sw=17))
    if lock: fo(c,skia.Path().addRoundRect(R(490,900,100,86),12,12),'#B8862A',7); c.drawCircle(540,896,30,P('#B8862A',sw=12))
def storm(c,t):
    q=(t+1.6)%3.1; li=t>.5 and (q<.1 or .18<q<.24)
    rain(c,t,140,150); flash(c,.4 if li else 0,'#DCE8FF')
def umb(c,x,y):
    c.drawLine(x,y,x,y-300,P(OUT,sw=14)); q=skia.Path(); q.moveTo(x-260,y-270); q.cubicTo(x-230,y-470,x+230,y-470,x+260,y-270)
    for i in range(4): q.quadTo(x+260-130*i-65,y-320,x+260-130*(i+1),y-270)
    q.close(); fo(c,q,P(None,sh=lin(x-260,0,x+260,0,['#FF5C5C','#C4183A'])),8)
def envelope(c,x,y,s=1):
    c.save(); c.translate(x,y); c.scale(s,s); fo(c,skia.Path().addRoundRect(R(-70,-46,140,92),6,6),'#FFF6DC',6); c.drawPath(poly([(-70,-46),(0,14),(70,-46)],False),P(OUT,sw=5)); ell(c,0,8,15,15,P('#8DB02B')); c.restore()
def bush(c,x,y,s):
    for a,b,r in((-120,0,100),(0,-50,130),(125,0,105),(-40,40,120),(70,40,110)): ell(c,x+a*s,y+b*s,r*s+7,r*s+7,P('#050A10'))
    for a,b,r in((-120,0,100),(0,-50,130),(125,0,105),(-40,40,120),(70,40,110)): ell(c,x+a*s,y+b*s,r*s,r*s,P(None,sh=rad(x+a*s-30,y+b*s-40,r*1.5*s,['#2C5A40','#0D2018'])))
def sil(c,x,y,s,t,eyes=1,col='#05070F',hat=1):
    c.save(); c.translate(x,y); c.scale(s,s); p=P(col); c.drawPath(smooth(SP['peral']['b']),p)
    if hat: ell(c,0,-500,170,30,p); c.drawPath(smooth([(-84,-506),(-72,-585),(0,-604),(72,-585),(84,-506),(0,-496)]),p)
    c.drawRect(R(-130,-130,260,200),p)
    c.drawPath(smooth(SP['peral']['b']),P(C('#8FA8FF',120),sw=6))
    b=1 if (t%2.6)<.12 else 0
    if eyes and not b:
        for sd in(-1,1): ell(c,sd*48,-345,34,22,P(C('#FFF2A0',120),blur=14)); ell(c,sd*48,-345,24,15,P('#FFF6C0')); ell(c,sd*48,-345,8,11,P('#1A1206'))
    c.restore()
def strawhat(c,x,y,s=1,rot=0):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s)
    fo(c,oval(0,0,170,30),'#D8B46A',7); fo(c,smooth([(-84,-6),(-72,-85),(0,-104),(72,-85),(84,-6),(0,4)]),'#E6C680',7); c.drawLine(-82,-20,82,-20,P('#7A3A1C',sw=16))
    for i in range(-3,4): c.drawLine(i*22,-80,i*26,-30,P(C('#B08A40',140),sw=3))
    c.restore()
