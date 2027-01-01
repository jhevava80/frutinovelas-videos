# Escenas de La Naranja Prohibida - Capítulo 1: El puente. Cada escena: f(c, u=tiempo en escena, d=duración, t=tiempo global, m=boca(personaje), L=línea)
# Fondos nuevos de la serie: valle de Río Dulce, orilla del río con el puente viejo, juguera (y sus ruinas), casa de los Naranja.
from base import *
def lt(t,L): return t-L['t0']
def glow(c,x,y,r,a=60,col='#FF7A1A'):
    c.drawRect(R(0,0,W,H),P(None,sh=rad(x,y,r,[C(col,a),C(col,0)])))
def bigt(c,y,k=1): bigtitle(c,y,'LA NARANJA','PROHIBIDA',k)
def fill(c,col): c.drawRect(R(0,0,W,H),P(col))

# ---------- utilería ----------
def otree(c,x,y,s=1,night=0):
    c.save(); c.translate(x,y); c.scale(s,s)
    c.drawLine(0,0,0,-170,P(OUT,sw=44)); c.drawLine(0,0,0,-170,P('#7A4A22' if not night else '#3A2A22',sw=30))
    for a,b,r in((-70,-230,95),(70,-230,95),(0,-300,110),(-30,-200,90),(40,-190,90)): ell(c,a,b,r+7,r+7,P(OUT))
    for a,b,r in((-70,-230,95),(70,-230,95),(0,-300,110),(-30,-200,90),(40,-190,90)): ell(c,a,b,r,r,P(None,sh=rad(a-20,b-30,r*1.4,['#6CC04A','#2E7A2A'] if not night else ['#2A5A3A','#10261A'])))
    rnd=random.Random(int(x*7+y))
    for i in range(9):
        a,b=rnd.uniform(-130,130),rnd.uniform(-380,-160); ell(c,a,b,17,17,P(OUT)); ell(c,a,b,13,13,P('#FF9A1E' if not night else '#8A5A2A'))
    c.restore()
def bplant(c,x,y,s=1,night=0,t=0):
    c.save(); c.translate(x,y); c.scale(s,s)
    c.drawPath(poly([(-22,0),(22,0),(14,-260),(-14,-260)]),P('#8AA04A' if not night else '#2A3A2A')); c.drawPath(poly([(-22,0),(22,0),(14,-260),(-14,-260)]),P(OUT,sw=6))
    for i,a in enumerate((-150,-110,-60,-20,30,70)):
        c.save(); c.translate(0,-250); c.rotate(a+4*sin(t*1.5+i))
        q=skia.Path(); q.moveTo(0,0); q.cubicTo(40,-60,60,-200,20,-280); q.cubicTo(-30,-200,-30,-60,0,0)
        fo(c,q,P(None,sh=lin(0,0,0,-280,['#4FA83A','#8CD050'] if not night else ['#1E3A2A','#2E5A3A'])),5); c.drawLine(0,0,18,-270,P(C('#2E6A2A',200),sw=4)); c.restore()
    if not night:
        for j in range(3): ell(c,26,-200+j*28,16,12,P('#F5D230')); c.drawOval(skia.Rect(10,-212+j*28,42,-188+j*28),P(OUT,sw=3))
    c.restore()
def sign(c,x,y,s,txt,col='#7A4A22',tc='#FFF3C0'):
    c.save(); c.translate(x,y); c.scale(s,s); c.drawLine(0,0,0,-150,P(OUT,sw=20)); c.drawLine(0,0,0,-150,P('#8A5A2A',sw=10))
    f=font('title',44); w=f.measureText(txt)+50
    fo(c,skia.Path().addRoundRect(R(-w/2,-230,w,86),12,12),col,6); text(c,txt,0,-170,'title',44,tc); c.restore()
def jug(c,x,y,s=1):
    c.save(); c.translate(x,y); c.scale(s,s)
    q=smooth([(-50,-120),(50,-120),(70,-40),(64,40),(0,60),(-64,40),(-70,-40)]); fo(c,q,P(C('#E8F6FF',200)),6)
    c.save(); c.clipPath(q,True); c.drawRect(R(-80,-60,160,130),P('#FF9A1E')); c.restore(); c.drawPath(q,P(OUT,sw=6))
    c.drawPath(path2([(60,-90),(110,-50),(62,10)]),P(OUT,sw=10)); c.restore()
def glass(c,x,y,s=1):
    c.save(); c.translate(x,y); c.scale(s,s); q=poly([(-26,-60),(26,-60),(20,0),(-20,0)]); fo(c,q,C('#E8F6FF',200),5)
    c.drawPath(poly([(-23,-40),(23,-40),(20,-3),(-20,-3)]),P('#FF9A1E')); c.restore()
def lantern(c,x,y,s=1,t=0,on=1):
    c.save(); c.translate(x,y); c.scale(s,s)
    if on: ell(c,0,0,160,160,P(C('#FFC850',70),blur=40))
    c.drawLine(0,-80,0,-130,P(OUT,sw=8)); fo(c,skia.Path().addRoundRect(R(-40,-80,80,120),14,14),C('#FFE9A0',230) if on else C('#8A8A9A',200),7)
    if on: ell(c,0,-20+3*sin(t*9),14,22,P('#FF9A1E'))
    fo(c,skia.Path().addRect(R(-50,40,100,20)),'#3A2A22',5); fo(c,skia.Path().addRect(R(-46,-96,92,18)),'#3A2A22',5); c.restore()
def hearts(c,t,n=8,col='#FF5C8A',x0=540,y0=1000):
    for i in range(n):
        u=(t*.35+i/n)%1; x=x0-330+(i*157)%660+30*sin(t*2+i); y=y0-u*700; a=int(230*(1-u)); s=20+(i%3)*8
        q=skia.Path(); q.moveTo(x,y+s); q.cubicTo(x-s*1.8,y-s*.3,x-s*.6,y-s*1.6,x,y-s*.5); q.cubicTo(x+s*.6,y-s*1.6,x+s*1.8,y-s*.3,x,y+s); c.drawPath(q,P(C(col,a)))
def oillamp(c,x,y,s=1,burnt=1):
    c.save(); c.translate(x,y); c.scale(s,s)
    q=smooth([(-90,-10),(-60,-70),(60,-70),(90,-10),(50,30),(-50,30)]); fo(c,q,P(None,sh=lin(0,-70,0,30,['#B08A4A','#5A3A1A'] if burnt else ['#F2C85A','#A8782A'])),7)
    fo(c,skia.Path().addRoundRect(R(-40,-160,80,96),20,20),C('#D8E8F0',150),6); c.drawPath(path2([(90,-20),(150,-40),(140,10)]),P(OUT,sw=10))
    if burnt:
        for a,b,r in((-50,-10,20),(30,0,24),(0,-40,16)): ell(c,a,b,r,r*.7,P(C('#1A1008',170)))
    text(c,'T',0,12,'title',60,'#FFE9A0' if burnt else '#5A3A1A','#2A1608',6)
    c.restore()
def splash(c,x,y,k,s=1):
    if k<0 or k>1: return
    for i in range(12):
        a=-pi/2+(i-5.5)*.22; r=k*260*s; yy=y+r*sin(a)*(1-k*.2)+k*k*300*s; ell(c,x+r*cos(a)*1.3,yy,16*s*(1-k*.6),20*s*(1-k*.6),P(C('#DFF4FF',int(240*(1-k)))))
def ripple(c,x,y,t,s=1):
    for i in range(3):
        u=(t*.8+i/3)%1; c.drawOval(skia.Rect(x-(80+u*220)*s,y-(18+u*40)*s,x+(80+u*220)*s,y+(18+u*40)*s),P(C('#FFFFFF',int(170*(1-u))),sw=5))
def flames(c,x,y,s,t,n=9):
    for i in range(n):
        xx=x+(i-n/2)*60*s; h=(150+70*sin(t*9+i*1.7))*s
        q=skia.Path(); q.moveTo(xx-40*s,y); q.cubicTo(xx-50*s,y-h*.5,xx-10*s,y-h*.7,xx+6*s*sin(t*11+i),y-h); q.cubicTo(xx+20*s,y-h*.6,xx+50*s,y-h*.4,xx+40*s,y); q.close()
        c.drawPath(q,P(None,sh=lin(0,y,0,y-h,['#FFE27A','#FF8A1A','#C4231C'])))
def smoke(c,t,x,y,n=6,a=90):
    for i in range(n):
        u=(t*.25+i/n)%1; ell(c,x+60*sin(t+i)+i*20,y-u*700,90+u*160,70+u*120,P(C('#2A2020',int(a*(1-u))),blur=20))

# ---------- fondos ----------
def juguera(c,x,y,s=1,burnt=0,night=0):
    c.save(); c.translate(x,y); c.scale(s,s)
    if not burnt:
        fo(c,skia.Path().addRect(R(-330,-420,660,420)),P(None,sh=lin(-330,0,330,0,['#F7E1B0','#D8B880'])),9)
        fo(c,poly([(-370,-410),(0,-600),(370,-410)]),'#C4552A',9)
        fo(c,skia.Path().addRect(R(180,-680,80,220)),'#A8683A',8)
        for i in range(3): fo(c,skia.Path().addRect(R(-260+i*200,-330,120,110)),'#8FC9E8',6)
        fo(c,skia.Path().addRect(R(-60,-170,120,170)),'#7A3A1C',7)
        fo(c,skia.Path().addRoundRect(R(-280,-520,560,70),12,12),'#FFF3C0',6); text(c,'JUGUERA RÍO DULCE',0,-470,'title',44,'#C45208')
        ell(c,-120,-150,60,60,P('#FF9A1E')); ell(c,120,-150,40,60,P('#F5D230')); c.drawOval(skia.Rect(-180,-210,-60,-90),P(OUT,sw=5)); c.drawOval(skia.Rect(80,-210,160,-90),P(OUT,sw=5))
    else:
        col=('#3A2A2A','#1A1212') if not night else ('#2A2634','#121018')
        q=poly([(-330,0),(-330,-380),(-250,-300),(-200,-420),(-120,-330),(-40,-400),(40,-260),(120,-380),(200,-300),(260,-410),(330,-330),(330,0)])
        fo(c,q,P(None,sh=lin(-330,0,330,0,list(col))),9)
        fo(c,skia.Path().addRect(R(180,-620,80,300)),'#2A1E1E',8)
        for i in range(3): fo(c,skia.Path().addRect(R(-260+i*200,-250,120,110)),'#0A0808',6)
        fo(c,skia.Path().addRect(R(-60,-170,120,170)),'#0A0808',7)
        c.save(); c.rotate(-8); fo(c,skia.Path().addRoundRect(R(-300,-440,380,60),10,10),'#6A5A4A',6); text(c,'JUGUERA RÍ',-110,-396,'title',40,'#2A1A12'); c.restore()
        for i in range(8): c.drawLine(-300+i*80,-10,-280+i*80+30,-60,P(C('#000000',120),sw=10))
    c.restore()
@cached
def valley_bg(c,_=0):
    c.drawRect(R(-100,-100,W+200,H+200),P(None,sh=lin(0,0,0,900,['#FF9D5C','#FFC97A','#FFF0C2'])))
    ell(c,540,520,110,110,P('#FFF6CF')); ell(c,540,520,190,190,P(C('#FFF6CF',80),blur=40))
    for cx,r,col in((150,520,'#C7A86A'),(930,560,'#B8B05A')): ell(c,cx,880,r,300,P(col))
    c.drawRect(R(-100,800,W+200,1300),P(None,sh=lin(0,800,0,2000,['#9CCB4C','#4F8A2E'])))
    q=skia.Path(); q.moveTo(510,800); q.lineTo(570,800); q.cubicTo(600,1100,760,1400,900,2050); q.lineTo(180,2050); q.cubicTo(330,1400,480,1100,510,800); q.close()
    c.drawPath(q,P(None,sh=lin(0,800,0,2000,['#8FD8F0','#3A8AC8']))); c.drawPath(q,P(C('#E8F6FF',200),sw=8))
    for i in range(6): y=900+i*i*32; c.drawLine(540-20-i*30,y,540+10+i*20,y,P(C('#FFFFFF',150),sw=4))
    for (x,y,s) in ((60,1000,.45),(200,980,.4),(330,960,.35),(120,1200,.6),(300,1180,.55),(40,1480,.8),(250,1460,.75),(80,1800,1.0)): otree(c,x,y,s)
    for (x,y,s) in ((740,990,.45),(880,980,.45),(1010,1000,.45),(800,1220,.65),(990,1220,.65),(840,1520,.85),(1040,1500,.85),(900,1860,1.0)): bplant(c,x,y,s)
    # casas
    fo(c,skia.Path().addRect(R(150,860,160,110)),'#FFF0D8',6); fo(c,poly([(135,865),(230,800),(325,865)]),'#FF8C1A',6)
    fo(c,skia.Path().addRect(R(780,860,160,110)),'#FFF6D8',6); fo(c,poly([(765,865),(860,800),(955,865)]),'#4FA83A',6)
    # puente viejo
    y=1150; fo(c,poly([(330,y-6),(760,y-6),(780,y+34),(310,y+34)]),'#A8783A',6)
    for i in range(14): c.drawLine(340+i*31,y-4,330+i*33,y+32,P(C('#5A3A1A',150),sw=4))
    for x in(330,760): c.drawLine(x,y+30,x,y-80,P(OUT,sw=16)); c.drawLine(x,y+30,x,y-80,P('#8A5A2A',sw=8))
    c.drawPath(path2([(330,y-74),(545,y-10),(760,y-74)]),P('#6A4A22',sw=6))
    sign(c,170,1360,.9,'LOS NARANJOS','#FF8C1A','#FFFFFF'); sign(c,910,1360,.9,'EL PLATANAL','#4FA83A','#FFF3C0')
@cached
def shore_bg(c,night=0):
    s=['#FF8A5C','#FFB870','#FFE3A8'] if not night else ['#0B1030','#1E2A55','#3A4470']
    c.drawRect(R(-100,-100,W+200,H+200),P(None,sh=lin(0,0,0,1050,s)))
    if not night: ell(c,780,760,120,120,P('#FFF3C8')); ell(c,780,760,220,220,P(C('#FFF3C8',70),blur=40))
    else:
        ell(c,780,420,70,70,P('#FFF6D0')); ell(c,780,420,140,140,P(C('#FFF6D0',60),blur=30))
        r=random.Random(3)
        for i in range(40): ell(c,r.uniform(0,W),r.uniform(100,800),3,3,P(C('#FFFFFF',r.randint(120,255))))
    c.drawRect(R(-100,940,W+200,140),P('#5A9A3A' if not night else '#1E3A2A'))
    for x in range(-60,W+120,130): bplant(c,x,1010,.55,night)
    c.drawRect(R(-100,1040,W+200,300),P(None,sh=lin(0,1040,0,1340,['#8FD8F0','#2A7AB8'] if not night else ['#3A5A8A','#14244A'])))
    for i in range(9): y=1070+i*30; x=(i*233)%900; c.drawLine(x,y,x+160,y,P(C('#FFFFFF',120 if not night else 60),sw=4))
    # puente viejo a la derecha
    fo(c,poly([(800,1050),(960,1050),(1120,1350),(760,1350)]),'#A8783A' if not night else '#4A3A3A',6)
    for i in range(10): yy=1060+i*30; c.drawLine(800-4*i,yy,960+16*i,yy,P(C('#5A3A1A',170),sw=5))
    for x,y,h in((800,1050,120),(960,1050,120),(760,1350,200),(1120,1350,200)): c.drawLine(x,y,x,y-h,P(OUT,sw=18)); c.drawLine(x,y,x,y-h,P('#8A5A2A' if not night else '#3A2A22',sw=9))
    c.drawPath(path2([(760,1150),(780,1060),(800,930)]),P('#6A4A22',sw=6)); c.drawPath(path2([(1120,1150),(1040,1040),(960,930)]),P('#6A4A22',sw=6))
    c.drawRect(R(-100,1320,W+200,800),P(None,sh=lin(0,1320,0,1950,['#8CC84A','#3E7A2A'] if not night else ['#2A4A2A','#10201A'])))
    q=skia.Path(); q.moveTo(-100,1340)
    for i in range(14): q.quadTo(-60+i*100,1300+(i%2)*30,-10+i*100,1335)
    q.lineTo(W+100,1400); q.lineTo(-100,1400); q.close(); c.drawPath(q,P('#8CC84A' if not night else '#2A4A2A'))
    otree(c,60,1420,.75,night)
def fiesta_deco(c,t,night=0):
    for row,(y0,amp) in enumerate(((330,60),(470,50))):
        c.drawPath(path2([(-40,y0),(540,y0+amp*2),(1120,y0)]),P('#3A2A22',sw=4))
        for i in range(11):
            x=20+i*105; y=y0+amp*2*(1-((x-540)/580)**2)
            col=['#FF8C1A','#F5D230','#4FA83A','#FF5C8A','#5AB8F0'][(i+row)%5]
            fo(c,poly([(x-34,y),(x+34,y),(x+30,y+64),(x,y+80),(x-30,y+64)]),col,3)
            if row==1: ell(c,x,y+100,10,10,P(C('#FFE9A0',200 if (t*3+i)%2>.5 else 120))); ell(c,x,y+100,24,24,P(C('#FFE9A0',60),blur=8))
def stand(c,x,y,s=1):
    c.save(); c.translate(x,y); c.scale(s,s)
    fo(c,skia.Path().addRect(R(-200,-160,400,160)),'#B07A4A',7); c.drawRect(R(-200,-160,400,40),P('#FF8C1A')); c.drawPath(poly([(-200,-120),(200,-120)],False),P(OUT,sw=5))
    jug(c,-90,-165,.8); glass(c,10,-165,1); glass(c,80,-165,1); glass(c,150,-165,1)
    for i in range(4): ell(c,-160+i*34,-10-6*(i%2),20,20,P(OUT)); ell(c,-160+i*34,-10-6*(i%2),16,16,P('#FF9A1E'))
    c.restore()
@cached
def home_bg(c,_=0):
    c.drawRect(R(-100,-100,W+200,H+200),P(None,sh=lin(0,0,0,1300,['#8A4A2A','#5A2A16'])))
    for i in range(12): c.drawLine(-100+i*110,-100,-100+i*110,1300,P(C('#3A1A0A',120),sw=8))
    fo(c,skia.Path().addRect(R(110,360,340,400)),'#0A1030',9)
    ell(c,350,470,44,44,P('#FFF3C0')); c.drawLine(280,360,280,760,P(OUT,sw=10)); c.drawLine(110,560,450,560,P(OUT,sw=10))
    fo(c,skia.Path().addRect(R(620,420,340,270)),'#D8B880',10)
    c.save(); c.clipPath(skia.Path().addRect(R(640,440,300,230)),True); c.drawRect(R(640,440,300,230),P('#E8D0A0')); juguera(c,790,680,.4,0); c.drawRect(R(640,440,300,230),P(C('#8A5A2A',90))); c.restore()
    c.drawRect(R(-100,1300,W+200,800),P(None,sh=lin(0,1300,0,1900,['#7A4A2A','#3A2010'])))
    for i in range(7): c.drawLine(-100,1330+i*90,W+100,1330+i*90,P(C('#2A1408',120),sw=4))
@cached
def ruins_bg(c,_=0):
    c.drawRect(R(-100,-100,W+200,H+200),P(None,sh=lin(0,0,0,1200,['#05081A','#1A2040','#2A3050'])))
    ell(c,800,380,80,80,P('#FFF6D0')); ell(c,800,380,170,170,P(C('#FFF6D0',50),blur=40))
    r=random.Random(7)
    for i in range(50): ell(c,r.uniform(0,W),r.uniform(0,900),3,3,P(C('#FFFFFF',r.randint(100,255))))
    c.drawRect(R(-100,1250,W+200,800),P(None,sh=lin(0,1250,0,1900,['#2A2A34','#0E0E14'])))
    juguera(c,540,1260,1.3,1,1)
    for x in(80,1000): c.drawLine(x,1300,x+20,900,P('#0E0A0A',sw=26)); c.drawLine(x+10,1050,x+90,980,P('#0E0A0A',sw=12))

def fog(c,t,a=70):
    for i in range(5): ell(c,(i*300+t*40)%(W+600)-300,1500+i*40,420,90,P(C('#C8D0E8',a),blur=40))

# ---------- escenas ----------
def hook(c,u,d,t,m,L):
    k=lt(t,L); sh=8*sin(t*40)*max(0,1-k/.6)
    close_bg(c,t,'#E0701A','#2A0A02')
    c.save(); cam(c,540,720,1.0+.05*k,sh,0)
    char(c,'naranjo',540,1560,1.9,'angry',m('DON NARANJO'),t,(0,-.1),hands=((-260,-230),(310,-420)))
    c.restore(); vig(c,190,'#0A0200')

def tease(c,u,d,t,m,L):
    k=lt(t,L)
    fill(c,'#3E7A2A'); c.save(); cam(c,540,1050,1.25+.03*k); shore_bg(c,0); c.restore()
    c.save(); cam(c,540,1050,1.25+.03*k)
    char(c,'naranja',380,1600,.85,'love',0,t,(.8,-.2)); char(c,'banano',720,1600,.85,'love',0,t,(-.8,-.2),hands=((-190,-150),(-60,-330)))
    c.restore(); hearts(c,t,7,'#FF5C8A',540,1100); vig(c,150,'#2A0A02')

def title(c,u,d,t,m,L):
    fill(c,'#3E7A2A'); c.save(); cam(c,540,1000,1.05); valley_bg(c,0); c.restore(); c.drawRect(R(0,0,W,H),P(C('#2A0A02',120)))
    a=back(u/.45); b=back((u-.15)/.45)
    char(c,'toronja',230-500*(1-a),1430,.9,'evil',0,t,(.7,0),variant='lentes')
    char(c,'naranjo',860+500*(1-a),1430,.9,'angry',0,t,(-.7,0))
    char(c,'naranja',420,1500,1.05,'love',0,t,(.5,-.2)); char(c,'banano',680,1500,1.0,'love',0,t,(-.5,-.2))
    bigt(c,400,max(.01,b))
    k=ease((u-.9)/.3)
    if k>0:
        c.save(); c.translate(540,690); c.scale(k,k); fo(c,skia.Path().addRoundRect(R(-400,-52,800,104),52,52),'#FF8C1A',8,C('#FFF3C0')); text(c,'CAP. 1: EL PUENTE',0,24,'title',64,maxw=740); c.restore()

def valley(c,u,d,t,m,L):
    fill(c,'#3E7A2A'); c.save(); cam(c,540,1050-60*ease(u/6),1.0+.06*ease(u/6)); valley_bg(c,0); c.restore(); vig(c,120,'#2A0A02')

def fire(c,u,d,t,m,L):
    fill(c,'#1A0E08'); c.drawRect(R(0,0,W,H),P(None,sh=lin(0,0,0,1300,['#3A1A0A','#8A3A12'])))
    c.drawRect(R(0,1250,W,700),P('#3A2A1A'))
    smoke(c,t,540,900,6,120)
    juguera(c,540,1300,1.2,0); flames(c,540,1300,1.2,t,10); flames(c,540,900,.8,t+1,7)
    glow(c,540,1100,900,90,'#FF6A1A')
    c.drawRect(R(0,0,W,H),P(C('#6A3A12',70))); vig(c,200,'#1A0800')
    text(c,'HACE 20 AÑOS...',540,300,'title',84,'#FFE9C0','#2A1006',18)

def fiesta(c,u,d,t,m,L):
    k=lt(t,L)
    fill(c,'#3E7A2A'); c.save(); cam(c,540,1050,1.0+.03*k); shore_bg(c,0); fiesta_deco(c,t)
    stand(c,330,1660,1.0)
    char(c,'naranja',610,1640,.75,'happy',0,t,(-.5,0),hands=((-200,-150),(240,-300)),front=lambda c,hl,hr:glass(c,hr[0],hr[1]+20,1.4))
    for i,(x,col) in enumerate(((860,'#FF9AB8'),(990,'#7AC04A'))): ell(c,x,1680-abs(sin(t*5+i))*15,55,60,P(OUT)); ell(c,x,1680-abs(sin(t*5+i))*15,49,54,P(col))
    c.restore(); vig(c,110,'#2A0A02')

def clara(c,u,d,t,m,L):
    k=lt(t,L)
    fill(c,'#3E7A2A'); c.save(); cam(c,520,1050,1.5+.03*k); shore_bg(c,0); fiesta_deco(c,t)
    stand(c,300,1660,1.0)
    char(c,'naranja',610,1640,.8,'happy',m('CLARA'),t,(-.3,0),hands=((-240,-330),(240,-300)),front=lambda c,hl,hr:glass(c,hr[0],hr[1]+20,1.4))
    c.restore(); vig(c,120,'#2A0A02')

def toronja(c,u,d,t,m,L):
    k=lt(t,L); j=L['id']; a=ease(k/1.0) if j=='f3' else 1
    fill(c,'#3E7A2A'); c.save(); cam(c,560,1050,1.4+.02*k); shore_bg(c,0); fiesta_deco(c,t)
    char(c,'naranja',380,1640,.8,'happy' if j=='f4' else 'neutral',m('CLARA'),t,(.8,0),hands=((-200,-150),(230,-300)) if j=='f4' else None)
    char(c,'toronja',1100-360*a,1640,.85,'angry' if j=='f3' else 'smug',m('TORONJA'),t,(-.8,0),walk=1 if a<1 else 0,variant='lentes',hands=((-270,-400),(210,-150)))
    c.restore(); vig(c,120,'#2A0A02')

def fall(c,u,d,t,m,L):
    k=lt(t,L); a=ease((k-.8)/.5); b=(k-1.3)/1.0
    fill(c,'#3E7A2A'); c.save(); cam(c,540,1150,1.3); shore_bg(c,0)
    if b<0:
        char(c,'naranja',540,1345,.7,'shock' if k>.8 else 'neutral',0,t,(0,.6),tilt=-25*a,hands=((-240,-420),(240,-420)) if k>.8 else None)
        for i in range(5): ell(c,480+i*30,1350+a*40*(i%3),12,10,P('#7A5A3A'))
    else:
        y=1345-120*sin(pi*min(b,.5))+ (700*(b-.5) if b>.5 else 0)
        c.save(); c.clipPath(skia.Path().addRect(R(-200,0,W+400,1215)),True)
        char(c,'naranja',560,y,.7,'shock',0,t,(0,.6),tilt=-40,hands=((-240,-460),(240,-460))); c.restore()
        if b>.45: splash(c,560,1215,(b-.45)/.6,.7); ripple(c,560,1215,t,.5)
    c.restore(); vig(c,130,'#2A0A02')

def waterscene(c,t,draw,wy=1300):
    c.drawRect(R(0,0,W,H),P(None,sh=lin(0,0,0,H,['#FFB870','#8FD8F0','#2A7AB8'],[0,.35,1])))
    for x in range(-60,W+120,160): bplant(c,x,780,.7)
    c.drawRect(R(0,760,W,80),P('#5A9A3A'))
    c.drawRect(R(0,830,W,H),P(None,sh=lin(0,830,0,H,['#8FD8F0','#2A6AA8'])))
    draw(c)
    wave(c,wy,26,0,C('#4FA8E0',230),t); wave(c,wy+120,30,2,C('#2A7AC0',240),t)

def water(c,u,d,t,m,L):
    k=lt(t,L); bob=16*sin(t*5)
    def dr(c):
        char(c,'naranja',540+20*sin(t*3),1580+bob,1.15,'cry',m('CLARA'),t,(0,-.6),hands=((-300,-620+30*sin(t*8)),(300,-600-30*sin(t*8))),variant='sinflor')
    waterscene(c,t,dr,1410)
    splash(c,540,1390,k/1.0,1.2); vig(c,150,'#02102A')

def dive(c,u,d,t,m,L):
    k=lt(t,L); a=ease(k/1.5)
    fill(c,'#3E7A2A'); c.save(); cam(c,700,1150,1.15); shore_bg(c,0)
    x=1000-420*a; y=1250-380*sin(pi*a)+200*a
    if a<.97: char(c,'banano',x,y,.6,'angry',0,t,(-1,.3),tilt=-70*a,hands=((-260,-520),(200,-560)))
    ripple(c,560,1200,t,.6); splash(c,580,1200,(k-1.45)/.8,.7)
    c.restore(); vig(c,130,'#2A0A02')

def rescue(c,u,d,t,m,L):
    k=lt(t,L); bob=14*sin(t*5)
    def dr(c):
        char(c,'naranja',370,1580+bob,1.0,'cry',0,t,(.6,-.2),variant='sinflor',hands=((-200,-500),(240,-420)))
        char(c,'banano',730,1600-bob,1.0,'angry',m('BRUNO'),t,(-.6,-.2),hands=((-330,-460),(240,-560)))
    waterscene(c,t,dr,1410); vig(c,150,'#02102A')

def shore(c,u,d,t,m,L):
    k=lt(t,L); j=L['id']
    fill(c,'#3E7A2A'); c.save(); cam(c,540,1050,1.5+.02*u); shore_bg(c,0)
    char(c,'naranja',380,1640,.82,'sad' if j=='b1' else 'love' if j=='b3' else 'happy',m('CLARA'),t,(.8,-.1),variant='sinflor')
    char(c,'banano',720,1640,.82,'happy' if j!='b1' else 'neutral',m('BRUNO'),t,(-.8,-.1),hands=((-190,-150),(-80,-360)) if j=='b2' else None)
    c.restore()
    for x in(380,720):
        for i in range(3): yy=(t*300+i*120)%360; ell(c,x-60+i*60,1100+yy,6,10,P(C('#8FD8FF',200)))
    vig(c,120,'#2A0A02')

def love(c,u,d,t,m,L):
    close_bg(c,t,'#FFB0C8','#C4305A')
    c.save(); cam(c,540,760,1.0+.03*u)
    char(c,'naranja',300,1560,1.2,'love',0,t,(1,-.1),variant='sinflor'); char(c,'banano',800,1560,1.2,'love',0,t,(-1,-.1))
    c.restore(); hearts(c,t,10,'#FFFFFF',540,1100); vig(c,140,'#4A0A1A')

def shore2(c,u,d,t,m,L):
    k=lt(t,L); j=L['id']
    fill(c,'#3E7A2A'); c.save(); cam(c,560,1050,1.6+.02*u); shore_bg(c,0)
    char(c,'naranja',380,1640,.82,'love',m('CLARA'),t,(.8,-.1),variant='sinflor',hands=((-200,-150),(220,-300)))
    char(c,'banano',720,1640,.82,'love',m('BRUNO'),t,(-.8,-.1),hands=((-220,-300),(190,-150)))
    c.restore(); hearts(c,t,4,'#FF5C8A',560,1000); vig(c,120,'#2A0A02')

def twist(c,u,d,t,m,L):
    k=lt(t,L); a=ease(k/1.0)
    fill(c,'#3E7A2A'); c.save(); cam(c,560,1050,1.25+.03*k,6*sin(t*40)*max(0,1-k/.5),0); shore_bg(c,0)
    char(c,'naranja',580,1640,.75,'shock',0,t,(-.8,0),variant='sinflor')
    char(c,'banano',840,1640,.75,'shock',0,t,(-.8,0))
    char(c,'naranjo',-150+400*a,1660,.82,'angry',m('DON NARANJO'),t,(.8,0),walk=1 if a<1 else 0,hands=((-230,-420),(230,-150)),front=lambda c,hl,hr:lantern(c,hl[0],hl[1]+60,.9,t))
    c.restore(); vig(c,140,'#2A0A02')

def twist2(c,u,d,t,m,L):
    k=lt(t,L); j=L['id']
    fill(c,'#3E7A2A'); c.save(); cam(c,560,1050,1.6+.02*u); shore_bg(c,0)
    char(c,'naranja',380,1640,.82,'cry' if j=='g3' else 'shock',m('CLARA'),t,(.8,-.1),variant='sinflor',hands=((-200,-150),(230,-420)) if j=='g2' else None)
    char(c,'banano',720,1640,.82,'sad',m('BRUNO'),t,(-.8,-.1),hands=((-240,-320),(190,-150)) if j=='g3' else None)
    c.restore(); vig(c,130,'#2A0A02')

def angry(c,u,d,t,m,L):
    k=lt(t,L)
    close_bg(c,t,'#E0701A','#2A0A02')
    c.save(); cam(c,540,720,1.0+.05*k,6*sin(t*40)*max(0,1-k/.5),0)
    char(c,'naranjo',540,1560,1.9,'angry',m('DON NARANJO'),t,(.4,0),hands=((-300,-420),(260,-200)))
    c.restore(); vig(c,190,'#0A0200')

def bridge(c,u,d,t,m,L):
    k=lt(t,L); j=L['id']; a=ease(u/5.0)
    fill(c,'#3E7A2A'); c.save(); cam(c,760,1050,1.35); shore_bg(c,0)
    bx=950-60*a; by=1400-300*a; bs=.55-.3*a
    turn=j=='g6'
    char(c,'banano',bx,by,bs,'love' if turn else 'sad',m('BRUNO'),t,(-1,0) if turn else (0,-1),walk=0 if turn else 1)
    char(c,'naranja',600,1700,.85,'cry' if not turn else 'love',0,t,(1,-.3),variant='sinflor',hands=((-200,-150),(260,-480)))
    c.restore(); vig(c,130,'#2A0A02')
def bridge2(c,u,d,t,m,L):
    fill(c,'#3E7A2A'); c.save(); cam(c,900,1100,2.2+.04*u); shore_bg(c,0)
    char(c,'banano',890,1100,.25*1.3,'love',m('BRUNO'),t,(-1,0))
    c.restore(); hearts(c,t,4,'#FF5C8A',540,900); vig(c,150,'#2A0A02')

def home(c,u,d,t,m,L):
    k=lt(t,L)
    fill(c,'#3A2010'); c.save(); cam(c,560,1050,1.3+.02*u); home_bg(c,0)
    char(c,'naranja',340,1640,.82,'cry',0,t,(.8,-.1),variant='sinflor')
    char(c,'naranjo',760,1640,.86,'angry',m('DON NARANJO'),t,(-.8,0),hands=((-260,-380),(230,-150)))
    c.restore(); glow(c,790,540,500,50,'#FFB850'); vig(c,170,'#0A0200')
def home2(c,u,d,t,m,L):
    k=lt(t,L)
    close_bg(c,t,'#E0901A','#3A1002')
    c.save(); cam(c,540,720,1.0+.04*k)
    char(c,'naranja',540,1560,1.9,'cry',m('CLARA'),t,(0,.2),variant='sinflor',hands=((-220,-200),(220,-200)))
    c.restore(); vig(c,190,'#0A0200')

def ruins(c,u,d,t,m,L):
    k=lt(t,L); a=ease(u/3.5)
    fill(c,'#0E0E14'); c.save(); cam(c,540,1100,1.0+.05*a); ruins_bg(c,0)
    char(c,'toronja',-100+480*a,1680,.6,'evil',0,t,(1,0),walk=1 if a<1 else 0,variant='lentes',hands=((-220,-150),(230,-420)),front=lambda c,hl,hr:lantern(c,hr[0],hr[1]+60,.9,t))
    c.restore(); fog(c,t); vig(c,200,'#02030A')
def ruins2(c,u,d,t,m,L):
    k=lt(t,L)
    close_bg(c,t,'#5A2A5A','#0A0210')
    c.save(); cam(c,540,720,1.0+.05*k)
    char(c,'toronja',540,1560,1.9,'evil',m('TORONJA'),t,(-.3,0),variant='lentes',hands=((-260,-200),(300,-500)),front=lambda c,hl,hr:lantern(c,hr[0],hr[1]+60,1.0,t))
    c.restore(); glow(c,840,900,600,60,'#FFB850'); vig(c,200,'#02030A')
def ruins3(c,u,d,t,m,L):
    k=lt(t,L)
    if k<1.6:
        close_bg(c,t,'#3A2A1A','#0A0604')
        a=back(k/.5); oillamp(c,540,900,1.9*max(.05,a)); glow(c,540,900,700,60,'#FFB850')
        text(c,'...',540,1250,'title',80,'#FFE9A0')
        vig(c,200,'#02030A'); return
    close_bg(c,t,'#5A2A5A','#0A0210'); c.save(); cam(c,540,720,1.05+.05*(k-1.6),6*sin(t*40)*max(0,1-(k-1.6)/.4),0)
    char(c,'toronja',540,1560,1.9,'laugh' if m('TORONJA')>.1 else 'evil',m('TORONJA'),t,(0,0),variant='lentes',hands=((-260,-200),(300,-480)),front=lambda c,hl,hr:oillamp(c,hr[0],hr[1]-30,.9))
    c.restore(); vig(c,200,'#02030A')

def end(c,u,d,t,m,L):
    fill(c,'#10201A'); c.save(); cam(c,760,1050,1.2+.03*u); shore_bg(c,1)
    char(c,'naranja',640,1680,.8,'sad',0,t,(1,-.3),variant='sinflor'); char(c,'banano',960,1250,.35,'sad',0,t,(-1,0))
    c.restore(); c.drawRect(R(0,0,W,H),P(C('#0A0A20',110))); vig(c,200,'#02030F')
    k=back(u/.4); c.save(); c.translate(540,330); c.scale(k,k); text(c,'¿IRÁ CLARA',0,0,'title',110,'#FFFFFF','#1A0614',26,maxw=980); text(c,'AL PUENTE?',0,135,'title',126,'#FFB23C','#1A0614',30,maxw=980); c.restore()
    w=u-1.5
    if w>0:
        k=back(w/.4)*(1+.03*sin(t*6)); c.save(); c.translate(540,1395); c.scale(k,k); fo(c,skia.Path().addRoundRect(R(-440,-78,880,156),78,78),P(None,sh=lin(0,-78,0,78,['#FFB23C','#E0600E'])),10,C('#FFFFFF')); text(c,'Comenta PUENTE',0,32,'title',96,'#FFFFFF','#5A1A02',12,maxw=800); c.restore()
        text(c,'para el CAPÍTULO 2',540,1555,'title',78,'#FFE9A8','#1A0614',20)

S=dict(hook=hook,tease=tease,title=title,valley=valley,fire=fire,fiesta=fiesta,clara=clara,toronja=toronja,fall=fall,water=water,dive=dive,rescue=rescue,
       shore=shore,love=love,shore2=shore2,twist=twist,twist2=twist2,angry=angry,bridge=bridge,bridge2=bridge2,home=home,home2=home2,
       ruins=ruins,ruins2=ruins2,ruins3=ruins3,end=end)
