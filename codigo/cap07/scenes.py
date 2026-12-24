# Escenas del Capítulo 7: El gran final. Cada escena: f(c, u=tiempo en escena, d=duración, t=tiempo global, m=boca(personaje), L=línea)
# Reutiliza fondos del Cap. 3 (pueblo), Cap. 4 (contrato, rosas), Cap. 5 (antorcha, sobre) y Cap. 6 (jardín, sepia).
from base import *
import importlib.util, os
_d=os.path.dirname(os.path.abspath(__file__))
def _load(n,p):
    sp=importlib.util.spec_from_file_location(n,os.path.join(_d,'..',p,'scenes.py')); m=importlib.util.module_from_spec(sp); sp.loader.exec_module(m); return m
c3=_load('cap03_scenes','cap03'); c4=_load('cap04_scenes','cap04'); c5=_load('cap05_scenes','cap05')
town_bg,ground=c3.town_bg,c3.ground; scroll,rose,juice=c4.scroll,c4.rose,c4.juice; torch=c5.torch; letter_env=c5.letter_env
GALA='gala perlas'     # de noche Perla sigue con el vestido morado; al día siguiente vuelve a su falda rosada
def lt(t,L): return t-L['t0']
TORCH=lambda t:(lambda c,hl,hr:torch(c,hr[0],hr[1]+90,t,1.0))

def glow(c,x,y,r,a=60,col='#FF7A1A'):
    c.drawRect(R(0,0,W,H),P(None,sh=rad(x,y,r,[C(col,a),C(col,0)])))
def embers(c,t,n=26):
    r=random.Random(3)
    for i in range(n):
        y=(r.random()*H-t*(200+r.random()*200))%H; x=r.random()*W+30*sin(t*3+i); ell(c,x,y,4,4,P(C('#FFB040',200)))
def heart(c,x,y,s,col='#FF3B6B'):
    q=skia.Path(); q.moveTo(x,y+30*s); q.cubicTo(x-60*s,y-10*s,x-30*s,y-55*s,x,y-25*s); q.cubicTo(x+30*s,y-55*s,x+60*s,y-10*s,x,y+30*s); q.close()
    c.drawPath(q,P(col)); c.drawPath(q,P(OUT,sw=4*s))
def hearts(c,t,n=6,x0=540,y0=1000):
    for i in range(n):
        y=(t*90+i*170)%900; heart(c,x0-250+(i*97)%500+30*sin(t*2+i),y0-y,1+.3*(i%2),C('#FF3B6B',int(230*(1-y/900))))

# ---------- utilería ----------
def well(c,x,y):
    # pozo de piedra con techito y balde
    for i in range(2): c.drawLine(x-150+300*i,y-120,x-150+300*i,y-420,P('#5A3A1C',sw=22))
    fo(c,poly([(x-210,y-400),(x,y-520),(x+210,y-400)]),'#A0402A',7); c.drawLine(x-150,y-330,x+150,y-330,P('#5A3A1C',sw=14))
    fo(c,skia.Path().addRoundRect(R(x-190,y-150,380,160),20,20),P(None,sh=lin(0,y-150,0,y,['#9A9AA8','#5A5A6A'])),7)
    for i in range(3):
        for k in range(5): c.drawRect(R(x-185+k*76+(38 if i%2 else 0),y-148+i*52,70,48),P(C('#3A3A4A',120),sw=3))
    ell(c,x,y-150,190,30,P('#1A2A3A')); c.drawOval(skia.Rect(x-190,y-180,x+190,y-120),P(OUT,sw=7))
def bucket(c,x,y,s=1,rot=0,full=1):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s)
    c.drawPath(path2([(-60,-70),(0,-150),(60,-70)]),P('#5A5A6A',sw=7))
    fo(c,poly([(-70,-70),(70,-70),(55,60),(-55,60)]),P(None,sh=lin(-70,0,70,0,['#B07A4A','#7A4A22'])),6)
    for yy in(-30,30): c.drawLine(-66,yy,66,yy,P('#4A4A5A',sw=6))
    if full: ell(c,0,-70,68,14,P('#5AB8F0'))
    c.restore()
def water(c,x0,y0,x1,y1,k,t):
    # chorro de agua del balde a Lisandro (k: 0..1)
    for i in range(28):
        f=i/27*k; x=x0+(x1-x0)*f; y=y0+(y1-y0)*f-260*sin(pi*f)
        r=34-14*abs(.5-f)+6*sin(t*20+i)
        ell(c,x,y,r,r*.8,P(C('#5AB8F0',220))); ell(c,x-r*.3,y-r*.3,r*.3,r*.2,P(C('#FFFFFF',180)))
def drops(c,x,y,s,t,n=14):
    r=random.Random(11)
    for i in range(n):
        dx=r.uniform(-200,200)*s; u=(t*1.4+r.random())%1; yy=y-r.uniform(300,600)*s+u*380*s
        q=skia.Path(); q.moveTo(x+dx,yy-18*s); q.cubicTo(x+dx+12*s,yy,x+dx+9*s,yy+12*s,x+dx,yy+12*s); q.cubicTo(x+dx-9*s,yy+12*s,x+dx-12*s,yy,x+dx,yy-18*s)
        c.drawPath(q,P(C('#8FD8FF',int(230*(1-u*.6))))); c.drawPath(q,P(C('#2E7FB8',200),sw=3*s))
def steam(c,x,y,t,k=1):
    for i in range(6):
        u=(t*.7+i/6)%1; ell(c,x+30*sin(t*2+i)+i*8-20,y-u*260,40+50*u,30+40*u,P(C('#DDE6EE',int(150*(1-u)*k)),blur=10))
def bench(c,x,y):
    # estrado del juez en la plaza
    fo(c,skia.Path().addRect(R(x-300,y-260,600,260)),P(None,sh=lin(0,y-260,0,y,['#9A6A3A','#5A3A1C'])),8)
    fo(c,skia.Path().addRoundRect(R(x-330,y-290,660,50),10,10),'#B07A4A',7)
    for i in range(3): c.drawRect(R(x-260+i*180,y-220,160,180),P(C('#3A2414',160),sw=5))
    ell(c,x,y-130,56,56,P('#F5C542')); c.drawCircle(x,y-130,56,P(OUT,sw=5)); c.drawLine(x,y-165,x,y-100,P('#5A3A1C',sw=7)); c.drawLine(x-34,y-150,x+34,y-150,P('#5A3A1C',sw=7))
    for sd in(-1,1): c.drawPath(path2([(x+sd*34-16,y-125),(x+sd*34,y-110),(x+sd*34+16,y-125)]),P('#5A3A1C',sw=6))
def gavel(c,x,y,s=1,rot=0):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s)
    c.drawLine(0,0,0,-130,P('#5A3A1C',sw=16)); fo(c,skia.Path().addRoundRect(R(-60,-170,120,56),14,14),P(None,sh=lin(0,-170,0,-114,['#B07A4A','#6A4020'])),6); c.restore()
@cached
def plaza_bg(c,_=0):
    town_bg.__wrapped__(c,0)
    for i in range(9):
        x=60+i*120; c.drawLine(x,560,x+120,560+40*sin(i),P(C('#5A3A1C',160),sw=3))
    for i in range(18):
        x=40+i*60; y=560+20*sin(i*.5)
        fo(c,poly([(x,y),(x+44,y),(x+22,y+56)]),['#FF5C8A','#FFD23C','#5AB8F0','#8CC63F'][i%4],3)
    fo(c,skia.Path().addRoundRect(R(330,630,420,90),16,16),'#FFF0C8',7); text(c,'JUZGADO',540,694,'title',62,'#7A1E34')
def crowd(c,y,t,s=1,cheer=0):
    # público de frutas del pueblo
    cols=[('#FF8A2A','#C45A10'),('#E8343A','#9A1218'),('#8A4AC0','#4A1A72'),('#F5D230','#C49A10'),('#FF9AB8','#C45A7A'),('#7AC04A','#3A7A1A')]
    r=random.Random(7)
    for i in range(14):
        x=-40+i*85+r.uniform(-15,15); yy=y+(i%2)*60+r.uniform(-10,10); a,b=cols[i%len(cols)]
        jump=abs(sin(t*6+i))*24*cheer
        c.save(); c.translate(x,yy-jump); c.scale(s,s)
        ell(c,0,0,62,66,P(OUT)); ell(c,0,0,56,60,P(None,sh=rad(-15,-20,80,[a,b])))
        for sd in(-1,1): ell(c,sd*20,-8,9,12,P('#FFFFFF')); ell(c,sd*20,-6,5,7,P('#1A1206'))
        if cheer: c.drawPath(path2([(-16,18),(0,32),(16,18)]),P(OUT,sw=5))
        else: c.drawLine(-12,22,12,22,P(OUT,sw=5))
        c.restore()
def sheet(c,x,y,s=1,rot=0,stamp=0):
    # la hoja donde Lisandro practicaba la firma (Cap. 4)
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s)
    c.drawRect(R(-200,-270,420,560),P(C('#000000',120),blur=16)); fo(c,skia.Path().addRect(R(-210,-280,420,560)),P(None,sh=lin(-200,-260,200,260,['#FFF9E8','#EEDDB4'])),7)
    for i in range(6):
        rr=random.Random(i); text(c,'Don Peral',-170+(i%2)*150+rr.uniform(-10,10),-200+i*82,'hand',56,'#1F3A8A',align='l')
    if stamp:
        c.save(); c.rotate(-14); c.scale(stamp,stamp); fo(c,skia.Path().addRoundRect(R(-170,-60,340,110),14,14),C('#FFFFFF',0),10,C('#D3122E')); text(c,'¡FALSA!',0,30,'title',84,'#D3122E'); c.restore()
    c.restore()
def torn(c,x,y,k,s=1):
    # contrato roto en dos con sello ANULADO
    for sd in(-1,1):
        c.save(); c.translate(x+sd*k*140,y+k*60); c.rotate(sd*k*18); c.scale(s,s)
        cl=skia.Path(); cl.moveTo(0,-330)
        for i in range(12): cl.lineTo((14 if i%2 else -14),-330+i*55)
        cl.lineTo(0,330); cl.lineTo(sd*400,330); cl.lineTo(sd*400,-330); cl.close()
        c.save(); c.clipPath(cl,True)
        fo(c,skia.Path().addRect(R(-230,-300,460,600)),P(None,sh=lin(0,-300,0,300,['#FFF9E8','#E6CC94'])),7)
        text(c,'CONTRATO',0,-200,'title',66,'#5A3A1C')
        for i in range(6): c.drawLine(-170,-120+i*50,170-(i%3)*40,-120+i*50,P(C('#5A4A3A',150),sw=6))
        text(c,'Don Peral',60,220,'hand',64,'#1F3A8A')
        c.restore(); c.restore()
def stand(c,x,y):
    # puesto de limonada
    fo(c,skia.Path().addRect(R(x-280,y-300,560,300)),P(None,sh=lin(0,y-300,0,y,['#FFE68A','#E8B830'])),8)
    for i in range(7): c.drawRect(R(x-280+i*80,y-300,40,300),P(C('#FFFFFF',90)))
    fo(c,skia.Path().addRoundRect(R(x-310,y-330,620,50),10,10),'#B07A4A',7)
    for i in range(2): c.drawLine(x-270+540*i,y-330,x-270+540*i,y-720,P('#8A5A32',sw=18))
    q=skia.Path(); q.moveTo(x-330,y-700)
    for i in range(6): q.quadTo(x-330+i*110+55,y-640,x-330+(i+1)*110,y-700)
    q.lineTo(x+330,y-780); q.lineTo(x-330,y-780); q.close(); fo(c,q,P(None,sh=lin(x-330,0,x+330,0,['#FFD23C','#F29A1E'])),7)
    fo(c,skia.Path().addRoundRect(R(x-200,y-250,400,100),14,14),'#FFFFFF',6); text(c,'LIMONADA',x,y-178,'title',72,'#C98A00')
def lemon(c,x,y,s=1):
    ell(c,x,y,40*s,30*s,P('#F5D230')); c.drawOval(skia.Rect(x-40*s,y-30*s,x+40*s,y+30*s),P(OUT,sw=4))
def apron(c,hl,hr):
    fo(c,poly([(-120,-240),(120,-240),(150,-20),(-150,-20)]),'#FFFFFF',6); text(c,'LIMÓN',0,-120,'title',44,'#C98A00')
def garland(c,t):
    for row,yy in((0,380),(1,520)):
        for i in range(14):
            x=-40+i*85; y=yy+30*sin(i*.7+row)
            fo(c,poly([(x,y),(x+60,y),(x+30,y+70+6*sin(t*4+i))]),['#FF5C8A','#FFD23C','#5AB8F0','#8CC63F','#B86AE6'][(i+row)%5],3)
def notes(c,t):
    for i in range(5):
        u=(t*.5+i/5)%1; x=120+i*200+40*sin(t*2+i); y=900-u*500
        a=int(230*(1-u)); ell(c,x,y,20,15,P(C('#3A1F1A',a))); c.drawLine(x+18,y,x+18,y-60,P(C('#3A1F1A',a),sw=6))

# ---------- escenas ----------
def hook(c,u,d,t,m,L):
    k=lt(t,L)
    c.save(); cam(c,620,1060,1.25+.04*k); hac_bg(c,1); c.restore()
    glow(c,700,700,900,70)
    c.save(); cam(c,620,1060,1.25+.04*k)
    char(c,'limon',700,1560,1.0,'laugh' if k>2 else 'evil',m('LISANDRO'),t,(-.4,-.2),hands=((-230,-200),(240,-560)),front=TORCH(t))
    c.restore(); embers(c,t,20); vig(c,200,'#05000A')

def tease(c,u,d,t,m,L):
    k=lt(t,L); a=ease(k/3)
    c.save(); cam(c,540,1000,1.0+.03*k); hac_bg(c,1)
    char(c,'limon',760,1300,.55,'evil',0,t,(1,0),hands=((-230,-150),(240,-560)),front=TORCH(t))
    for i,(kk,v) in enumerate((('sandia',''),('kike',''),('peral',''),('perla',GALA))):
        char(c,kk,-200+260*i+300*a,1640,.8,'angry',0,t,(1,-.2),walk=1,variant=v)
    c.restore(); c.drawRect(R(0,0,W,H),P(C('#05082A',60))); glow(c,760,800,600,50); vig(c,210,'#02030F')

def title(c,u,d,t,m,L):
    c.save(); cam(c,540,820,1.1); hac_bg(c,1); c.restore(); c.drawRect(R(0,0,W,H),P(C('#0B0620',150)))
    glow(c,860,1000,700,60)
    a=back(u/.45); b=back((u-.15)/.45)
    char(c,'limon',860+500*(1-a),1390,1.0,'evil',0,t,(-.7,0),hands=((-230,-200),(240,-560)),front=TORCH(t))
    char(c,'peral',225-500*(1-a),1400,1.0,'angry',0,t,(.7,0))
    char(c,'perla',545,1440,1.2,'angry',0,t,(0,.2),variant=GALA)
    bigtitle(c,400,k=max(.01,b))
    k=ease((u-.9)/.3)
    if k>0:
        c.save(); c.translate(540,680); c.scale(k,k); fo(c,skia.Path().addRoundRect(R(-420,-52,840,104),52,52),'#D3122E',8,C('#FFE9A8')); text(c,'CAP. 7: EL GRAN FINAL',0,24,'title',64,maxw=770); c.restore()

def chase(c,u,d,t,m,L):
    k=lt(t,L); a=ease(k/2.5)
    c.save(); cam(c,560+60*k,1000,1.15); hac_bg(c,1)
    char(c,'limon',680+120*a,1540,.85,'evil',0,t,(1,0),walk=1,hands=((-230,-150),(240,-560)),front=TORCH(t))
    char(c,'perla',200+200*a,1580,.95,'angry',m('PERLA'),t,(1,0),walk=1,variant=GALA,hands=((-200,-150),(260,-380)))
    c.restore(); c.drawRect(R(0,0,W,H),P(C('#05082A',40))); glow(c,900,700,600,45); vig(c,200,'#02030F')

def wellsc(c,u,d,t,m,L):
    k=lt(t,L); pull=(k*1.4)%1
    c.save(); cam(c,540,1000,1.25+.03*k); hac_bg(c,1)
    well(c,560,1520)
    bucket(c,560,1520-330+200*(1-pull),.8)
    char(c,'kike',300,1580,.85,'shock' if k<1 else 'angry',m('KIKE'),t,(.8,0),hands=((-200,-150),(240,-420)))
    char(c,'sandia',820,1580,.9,'angry',0,t,(-.8,0),hands=((-230,-330+60*sin(t*8)),(150,-150)),front=lambda c,hl,hr:bucket(c,hl[0],hl[1]+60,1.0))
    c.restore(); c.drawRect(R(0,0,W,H),P(C('#05082A',50))); vig(c,200,'#02030F')

def door(c,u,d,t,m,L):
    k=lt(t,L); sh=6*sin(t*30)*max(0,1-k/.5)
    c.save(); cam(c,545,1000,1.6+.04*k,sh,0); hac_bg(c,1)
    char(c,'limon',540,1540,.9,'evil',m('LISANDRO'),t,(-.3,0),hands=((-260,-330),(240,-560)),front=TORCH(t))
    c.restore(); glow(c,700,600,700,60); embers(c,t,14); vig(c,200,'#05000A')

def guards(c,u,d,t,m,L):
    j=L['id']; k=lt(t,L)
    foc=(780,1000) if j=='g1' else (520,1000); z=1.35+.03*k
    c.save(); cam(c,*foc,z); hac_bg(c,1)
    lk=(.9*sin(t*2),0) if j=='g1' else (-.8,0)
    char(c,'coco',680,1560,.75,'worried' if j=='g1' else 'sad',0,t,(.9,0) if j=='g1' and k%2<1 else (-.8,0))
    char(c,'coco',900,1560,.75,'worried' if j=='g1' else 'sad',0,t,(-.9,0) if j=='g1' and k%2<1 else (-.8,0))
    char(c,'peral',380,1560,.95,'angry',m('DON PERAL'),t,(.8,0),hands=((-200,-150),(260,-400)) if j=='g2' else None)
    char(c,'perla',160,1580,.85,'worried',0,t,(.8,0),variant=GALA)
    c.restore(); glow(c,1000,700,500,40); vig(c,200,'#02030F')

def grab(c,u,d,t,m,L):
    k=lt(t,L); a=ease(k/1.0)
    c.save(); cam(c,540,1000,1.3+.03*k); hac_bg(c,1)
    char(c,'coco',380+60*a,1560,.8,'angry',0,t,(.8,0),walk=1 if a<1 else 0,hands=((-180,-150),(230+40*a,-300)))
    char(c,'coco',700-60*a,1560,.8,'angry',0,t,(-.8,0),flip=-1,walk=1 if a<1 else 0,hands=((-180,-150),(230+40*a,-300)))
    char(c,'limon',540,1580,.95,'shock',0,t,(0,-.2),hands=((-260,-300),(260,-560)),front=TORCH(t))
    c.restore(); vig(c,200,'#02030F')

def splash(c,u,d,t,m,L):
    j=L['id']; k=lt(t,L)
    if j=='w1':
        z=1.4+.03*k; foc=(330,1000); s_=0; wk=0
    else:
        z=1.2; foc=(560,1000); s_=ease(k/.7); wk=1
    c.save(); cam(c,*foc,z); hac_bg(c,1)
    char(c,'coco',650,1560,.75,'shock',0,t,(-.8,0),flip=-1,hands=((-180,-150),(290,-300)))
    char(c,'coco',960,1560,.75,'shock',0,t,(-.8,0),hands=((-180,-150),(-80,-300)))
    out=wk and k>.6
    char(c,'limon',820,1580,.9,'shock',0,t,(-.6,-.2),hands=((-260,-300),(240,-560)),front=None if out else TORCH(t))
    if out:
        c.save(); c.translate(820,1580); c.scale(.9,.9); c.drawLine(240,-470,240,-590,P('#3A2A1C',sw=14)); c.restore(); steam(c,820+240*.9,1580-600*.9,t)
    rot=-30-60*s_ if wk else -20+10*sin(t*6)
    char(c,'sandia',300,1580,.95,'angry',m('SANDRA'),t,(.8,0),hands=((-150,-200),(240,-380-80*s_)),front=lambda c,hl,hr:bucket(c,hr[0],hr[1]+40,1.1,rot,1-s_*.9))
    if wk and 0<k<1.2:
        water(c,300+240*.95,1580-420*.95,820,1580-470*.9,min(1,k/.6),t)
    c.restore(); vig(c,190,'#02030F')
    if wk and .5<k<.9: lines(c,t,'#BFE8FF',int(100*(1-(k-.5)/.4)))

def wet(c,u,d,t,m,L):
    close_bg(c,t,'#2E7FB8','#06122A'); k=lt(t,L)
    c.save(); cam(c,540,720,1.0+.05*k)
    char(c,'limon',540,1540,1.95,'cry',m('LISANDRO'),t,(0,-.2),hands=((-260,-560),(260,-560)))
    drops(c,540,1540,1.95,t,18)
    c.restore(); vig(c,190,'#02030F')

def wet2(c,u,d,t,m,L):
    close_bg(c,t,'#7A1A28','#120206'); k=lt(t,L)
    c.save(); cam(c,540,720,1.0+.06*k)
    char(c,'limon',540,1540,1.95,'smug' if k<2 else 'evil',m('LISANDRO'),t,(0,0),hands=((-230,-200),(260,-420)))
    drops(c,540,1540,1.95,t,8)
    c.restore(); vig(c,200,'#05000A')

def court(c,u,d,t,m,L):
    k=lt(t,L)
    ground(c); c.save(); cam(c,540,1000,1.0+.03*k); plaza_bg(c,0)
    bench(c,540,1300); char(c,'aguacate',540,1060,.6,'neutral',0,t,(0,.2))
    char(c,'perla',170,1600,.75,'worried',0,t,(.6,0)); char(c,'peral',330,1600,.8,'neutral',0,t,(.6,0))
    char(c,'limon',880,1600,.8,'smug',0,t,(-.6,0))
    crowd(c,1720,t,1.2)
    c.restore(); vig(c,120,'#1A0A04')

def judge(c,u,d,t,m,L):
    j=L['id']; j={'c2':'judge','c7':'verdict','c9':'verdict2'}.get(j,j); k=lt(t,L)
    ground(c); c.save(); cam(c,540,1000,1.55+.03*k); plaza_bg(c,0)
    up=j=='verdict' and k<.5
    char(c,'aguacate',540,1260,.75,'angry' if j=='verdict' else ('smug' if j=='verdict2' else 'neutral'),m('JUEZ'),t,(0,.1),
         hands=((-230,-330),(200,-330)) if j=='judge' else ((-230,-150),(240,-480 if up else -330)),
         front=(lambda c,hl,hr:scroll(c,hl[0],hl[1]-20,.9,-10)) if j=='judge' else (lambda c,hl,hr:gavel(c,hr[0],hr[1]+30,1.2,-40 if up else 20)))
    bench(c,540,1460)
    c.restore(); vig(c,150,'#1A0A04')

def courtL(c,u,d,t,m,L):
    j=L['id']; k=lt(t,L)
    col=('#C98A00','#2A1A00') if j=='c3' else ('#7A1A28','#120206')
    close_bg(c,t,*col)
    c.save(); cam(c,540,720,1.0+.05*k,(8*sin(k*60)*max(0,1-k/.6)) if j=='c8' else 0,0)
    char(c,'limon',540,1540,1.95,'smug' if j=='c3' else 'cry',m('LISANDRO'),t,(0,0),hands=((-230,-200),(260,-420)) if j=='c3' else ((-260,-560),(260,-560)))
    c.restore(); vig(c,200,'#05000A')

def courtD(c,u,d,t,m,L):
    k=lt(t,L)
    ground(c); c.save(); cam(c,420,1000,1.4+.03*k); plaza_bg(c,0)
    char(c,'peral',420,1560,.95,'angry',m('DON PERAL'),t,(.4,0),hands=((-200,-150),(260,-420)))
    char(c,'perla',180,1580,.85,'happy',0,t,(.8,0))
    char(c,'limon',760,1560,.9,'shock',0,t,(-.8,0))
    c.restore(); vig(c,150,'#1A0A04')

def sheetsc(c,u,d,t,m,L):
    k=lt(t,L)
    ground(c); c.save(); cam(c,540,1000,1.3); plaza_bg(c,0)
    char(c,'perla',330,1580,.95,'angry',m('PERLA'),t,(.6,0),hands=((-200,-150),(250,-460)))
    char(c,'limon',820,1560,.9,'shock',0,t,(-.8,0))
    c.restore()
    a=ease((k-.6)/.5)
    if a>0: sheet(c,560,640+200*(1-a),.9*a+.01,4,stamp=back((k-2.0)/.4) if k>2 else 0)
    vig(c,150,'#1A0A04')

def courtS(c,u,d,t,m,L):
    k=lt(t,L)
    ground(c); c.save(); cam(c,540,1000,1.4+.03*k); plaza_bg(c,0)
    char(c,'sandia',540,1560,.95,'angry',m('SANDRA'),t,(0,0),hands=((-230,-330),(150,-150)))
    char(c,'perla',260,1580,.85,'angry',0,t,(.8,0)); char(c,'kike',820,1580,.8,'angry',0,t,(-.8,0))
    c.restore(); crowd(c,1820,t,1.3); vig(c,150,'#1A0A04')

def verdict(c,u,d,t,m,L):
    j=L['id']; k=lt(t,L)
    if j=='c7' and k>2.2:
        c.drawRect(R(0,0,W,H),P(None,sh=rad(540,760,1200,['#6A3A18','#1A0A04'])))
        a=ease((k-2.6)/.6); torn(c,540,740,a,1.0)
        s=back((k-2.4)/.4)
        if s>0:
            c.save(); c.translate(540,760); c.rotate(-12); c.scale(s,s); fo(c,skia.Path().addRoundRect(R(-330,-80,660,150),18,18),C('#FFFFFF',0),12,C('#D3122E')); text(c,'¡ANULADO!',0,40,'title',120,'#D3122E'); c.restore()
        if k<2.6: lines(c,t,'#FFFFFF',int(90*(1-(k-2.2)/.4)))
        vig(c,190,'#0A0402'); return
    judge(c,u,d,t,m,L if j!='c7' else dict(L,id='verdict'))
    if j=='c7' and .3<k<.8: lines(c,t,'#FFFFFF',int(80*(1-(k-.3)/.5)))

def verdict2(c,u,d,t,m,L):
    judge(c,u,d,t,m,dict(L,id='verdict2'))

def lemonsc(c,u,d,t,m,L):
    k=lt(t,L)
    ground(c); c.save(); cam(c,540,1000,1.3+.03*k); town_bg(c,0)
    char(c,'limon',540,1500,.85,'sad',m('LISANDRO'),t,(.2,.2),hands=((-200,-330+30*abs(sin(t*6))),(200,-330+30*abs(sin(t*6+1)))),front=lambda c,hl,hr:(apron(c,hl,hr),lemon(c,hl[0],hl[1],1.2),juice(c,hr[0]+10,hr[1]+20,1.3)))
    stand(c,540,1700)
    for i,x in enumerate((370,470,620,720)): juice(c,x,1400,.9)
    c.restore(); crowd(c,1820,t,1.25,1); vig(c,120,'#1A0A04')

def party(c,u,d,t,m,L):
    k=lt(t,L)
    c.save(); cam(c,540,1000,1.0+.03*k); hac_bg(c,0)
    for i,(kk,v) in enumerate((('kike',''),('perla',''),('peral',''),('sandia',''))):
        char(c,kk,170+250*i,1580-abs(sin(t*5+i))*30,.75,'happy',0,t,(0,0),variant=v,hands=((-220,-480+30*sin(t*5+i)),(220,-480+30*sin(t*5+i+1))))
    c.restore(); garland(c,t); notes(c,t); petals(c,t,16); vig(c,110,'#3A1020')

def sandra(c,u,d,t,m,L):
    k=lt(t,L)
    c.save(); cam(c,540,1000,1.4+.03*k); hac_bg(c,0)
    char(c,'perla',360,1580,.9,'happy',0,t,(.8,0),hands=((-200,-150),(240,-300)))
    char(c,'sandia',700,1580,.95,'cry' if k<2 else 'happy',m('SANDRA'),t,(-.8,0),hands=((-240,-300),(150,-150)))
    c.restore(); petals(c,t,14); garland(c,t); vig(c,120,'#3A1020')

def kike(c,u,d,t,m,L):
    k=lt(t,L)
    c.save(); cam(c,540,1000,1.4+.03*k); hac_bg(c,0)
    char(c,'perla',360,1580,.9,'shock' if k>3 else 'happy',0,t,(.8,0))
    char(c,'kike',720,1580,.88,'love',m('KIKE'),t,(-.8,0),hands=((-240,-300),(150,-150)),
         front=lambda c,hl,hr:(letter_env(c,hl[0]-20,hl[1]-40,.8,-8,0),heart(c,hl[0]-20,hl[1]-36,.5,'#FF3B6B')))
    c.restore(); petals(c,t,10); vig(c,130,'#3A1020')

def letter(c,u,d,t,m,L):
    k=lt(t,L)
    c.drawRect(R(0,0,W,H),P(None,sh=rad(540,760,1200,['#FFB8C8','#5A0A2A'])))
    hearts(c,t,6,540,1300)
    c.save(); c.translate(540,760); s=.95+.04*ease(k/2); c.scale(s,s); c.rotate(-2)
    c.drawRect(R(-370,-460,760,900),P(C('#000000',120),blur=20)); fo(c,skia.Path().addRect(R(-380,-470,760,900)),P(None,sh=lin(-380,-470,380,430,['#FFF9E8','#F0DDB0'])),8)
    text(c,'Te quiero, Perla.',0,-140,'hand',118,'#B3122A')
    text(c,'Firma: Kike',60,120,'hand',96,'#1F3A8A')
    heart(c,0,300,2.0); c.restore()
    vig(c,150,'#3A0A1A')

def kiss(c,u,d,t,m,L):
    close_bg(c,t,'#FF86AE','#5A0A2A'); k=lt(t,L)
    c.save(); cam(c,540,760,1.0+.04*k)
    char(c,'kike',760,1560,1.35,'love',0,t,(-.8,0),hands=((-240,-260),(150,-150)))
    char(c,'perla',330,1560,1.4,'love',m('PERLA'),t,(.8,0),hands=((-200,-150),(260,-260)))
    c.restore(); hearts(c,t,7,540,1100); vig(c,160,'#1A0010')

def papa(c,u,d,t,m,L):
    k=lt(t,L)
    c.save(); cam(c,540,1000,1.25+.03*k); hac_bg(c,0)
    char(c,'perla',300,1580,.85,'love',0,t,(.8,0)); char(c,'kike',480,1580,.8,'love',0,t,(-.8,0))
    char(c,'peral',780,1570-abs(sin(t*6))*25,.95,'laugh',m('DON PERAL'),t,(-.6,0),hands=((-240,-560+30*sin(t*8)),(240,-560+30*sin(t*8+1))))
    c.restore(); hearts(c,t,4,400,1100); petals(c,t,10); vig(c,120,'#3A1020')

def final(c,u,d,t,m,L):
    k=lt(t,L)
    c.drawRect(R(0,0,W,H),P('#000000')); c.save(); cam(c,540,950,1.0+.02*k); hac_bg(c,0)
    for i,kk in enumerate(('sandia','kike','perla','peral')):
        char(c,kk,200+225*i,1600,.72,'happy',0,t,(0,.1),hands=((-220,-150),(230,-520+40*sin(t*4+i))))
    c.restore()
    c.drawRect(R(0,0,W,H),P(None,sh=lin(0,0,0,H,[C('#FF8A3A',70),C('#FF8A3A',0)])))
    garland(c,t); petals(c,t,20); vig(c,120,'#3A1020')

def end(c,u,d,t,m,L):
    c.drawRect(R(0,0,W,H),P('#000000')); c.save(); cam(c,540,1000,1.0+.02*u); hac_bg(c,0); c.restore()
    c.drawRect(R(0,0,W,H),P(C('#2A0614',150)))
    petals(c,t,18)
    k=back(u/.45); c.save(); c.translate(540,420); c.scale(k,k); text(c,'FIN',0,40,'title',260,'#FFD23C','#1A0614',40); c.restore()
    k=back((u-.8)/.4)
    if k>0:
        c.save(); c.translate(540,640); c.scale(k,k); text(c,'¿QUÉ FRUTA QUIERES',0,0,'title',86,'#FFFFFF','#1A0614',24,maxw=980); text(c,'DE PROTAGONISTA?',0,110,'title',96,'#FFC4D6','#1A0614',26,maxw=980); c.restore()
    w=u-2.0
    if w>0:
        k=back(w/.4)*(1+.03*sin(t*6)); c.save(); c.translate(540,1250); c.scale(k,k); fo(c,skia.Path().addRoundRect(R(-430,-78,860,156),78,78),P(None,sh=lin(0,-78,0,78,['#FF5C8A','#C4123F'])),10,C('#FFFFFF')); text(c,'¡Comenta tu fruta!',0,32,'title',92,'#FFFFFF','#6B0A26',12,maxw=780); c.restore()
    # frutas para elegir
    k=ease((u-1.2)/.5)
    if k>0:
        cols=[('#FF8A2A','#C45A10'),('#E8343A','#9A1218'),('#8A4AC0','#4A1A72'),('#F5D230','#C49A10'),('#7AC04A','#3A7A1A')]
        for i,(a,b) in enumerate(cols):
            x=180+i*180; y=1010-abs(sin(t*4+i))*20
            c.save(); c.translate(x,y); c.scale(k,k); ell(c,0,0,66,70,P(OUT)); ell(c,0,0,60,64,P(None,sh=rad(-15,-20,80,[a,b])))
            for sd in(-1,1): ell(c,sd*20,-8,9,12,P('#FFFFFF')); ell(c,sd*20,-6,5,7,P('#1A1206'))
            c.drawPath(path2([(-16,18),(0,32),(16,18)]),P(OUT,sw=5)); text(c,'?',0,-80,'title',54,'#FFFFFF','#1A0614',10); c.restore()

S=dict(hook=hook,tease=tease,title=title,chase=chase,well=wellsc,door=door,guards=guards,grab=grab,splash=splash,wet=wet,wet2=wet2,
       court=court,judge=judge,courtL=courtL,courtD=courtD,sheet=sheetsc,courtS=courtS,verdict=verdict,courtL2=courtL,verdict2=verdict2,
       lemon=lemonsc,party=party,sandra=sandra,kike=kike,letter=letter,kiss=kiss,papa=papa,final=final,end=end)
