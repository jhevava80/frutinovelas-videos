# Escenas del Capítulo 1: La boda (copiadas del documento "motor-frutinovelas"; los fondos comunes vienen de base.py).
# Único cambio: se quitó el destello blanco del primer fotograma (altar1).
from base import *
def bouquet(c,x,y,s=1,cols=('#FF6F9F','#FFFFFF','#FFB1C8')):
    c.save();c.translate(x,y);c.scale(s,s)
    fo(c,poly([(-30,0),(30,0),(10,110),(-10,110)]),'#8FD06A',5)
    for i,(a,b) in enumerate([(-38,-8),(38,-8),(0,-34),(-18,16),(20,18),(0,-2)]): flower(c,a,b,32,cols[i%len(cols)])
    c.restore()
@cached
def altar_bg(c,_=0):
    c.drawRect(R(-100,-100,W+200,H+200),P(None,sh=lin(0,0,0,1300,['#5B2A4E','#A94F6B','#F0A583'])))
    for i in range(3):
        x=90+i*450
        q=skia.Path(); q.moveTo(x-150,1120); q.lineTo(x-150,420); q.cubicTo(x-150,180,x+150,180,x+150,420); q.lineTo(x+150,1120); q.close()
        fo(c,q,P(None,sh=lin(0,200,0,1100,['#FFE9A8','#FFB48F','#D9668A'])),14,C('#F5D9B8'))
        c.save(); c.clipPath(q,True)
        cols=['#F7D154','#F2806B','#8FC9E8','#B58BE0','#7CCB8A']
        for a in range(12):
            c.drawPath(poly([(x,470),(x+420*cos(a*pi/6),470+420*sin(a*pi/6)),(x+420*cos((a+1)*pi/6),470+420*sin((a+1)*pi/6))]),P(C(cols[a%5],150)))
            c.drawLine(x,470,x+700*cos(a*pi/6),470+700*sin(a*pi/6),P(C('#FFF3D6'),sw=6))
        ell(c,x,470,66,66,P('#FFF3D6')); ell(c,x,470,50,50,P('#FF8FA8')); c.restore()
    for x in(-135,315,765,1215):
        c.drawRect(R(x-36,120,72,1060),P(None,sh=lin(x-36,0,x+36,0,['#FFF4E2','#E5C9AE','#B98F7F'])))
        fo(c,skia.Path().addRoundRect(R(x-56,90,112,50),12,12),'#FFF0D8',6,C('#9A6B5E')); fo(c,skia.Path().addRoundRect(R(x-56,1140,112,50),12,12),'#FFF0D8',6,C('#9A6B5E'))
    for j in range(3):
        for i in range(15):
            u=i/14; x=-135+j*450+u*450; y=150+130*4*u*(1-u); ell(c,x+9,y+10,22,15,P('#4E8F3C')); flower(c,x,y,28 if i%2 else 22,['#FFFFFF','#FF9DBB','#FFD6E2'][i%3])
    c.drawRect(R(-100,1180,W+200,900),P(None,sh=lin(0,1180,0,1920,['#9C5A52','#5A2B37'])))
    c.drawPath(poly([(390,1180),(690,1180),(1010,2020),(70,2020)]),P(None,sh=lin(0,1180,0,1900,['#D9284A','#8E1230'])))
    for a,b in(((390,1180),(70,2020)),((690,1180),(1010,2020))): c.drawLine(*a,*b,P('#F5C95A',sw=10))
    for i in range(4): c.drawLine(-100,1240+i*i*38+i*30,W+100,1240+i*i*38+i*30,P(C('#3A1420',50),sw=5))
def guests(c,t,shock=0):
    for i,(col,x) in enumerate((('#FF9A2E',60),('#7D3FA8',235),('#E23B3B',850),('#8CC63F',1030))):
        j=-10*abs(sin(t*9+i))*shock; y=1440+j
        ell(c,x,y,118,118,P(OUT)); ell(c,x,y,110,110,P(None,sh=rad(x-40,y-50,170,[col,'#3A1420'])))
        c.drawLine(x,y-108,x+12,y-146,P(OUT,sw=16)); q=skia.Path(); q.moveTo(x+10,y-136); q.quadTo(x+50,y-176,x+80,y-132); q.quadTo(x+40,y-116,x+10,y-136); fo(c,q,'#5DB13A',5)
def altar1(c,u,d,t,m,L):
    z=1+.9*(1-back(u/.35)) if u<.35 else 1+.05*u
    c.save(); sh=14*max(0,1-u/.6); cam(c,540,820,z*1.0,sh*sin(u*70),sh*cos(u*60))
    c.drawRect(R(-200,-200,W+400,H+400),P(None,sh=lin(0,0,0,1300,['#3B1836','#7A3556'])))
    c.drawRect(R(-200,1230,W+400,1000),P(None,sh=lin(0,1230,0,1900,['#B5253F','#5E0F26'])))
    q=skia.Path(); q.moveTo(170,1240); q.lineTo(170,420); q.cubicTo(170,110,910,110,910,420); q.lineTo(910,1240); q.close()
    fo(c,q,P(None,sh=rad(540,760,760,['#FFFFFF','#FFF2B8','#FFC76B'])),26,C('#E9C48A'))
    c.save(); c.translate(540,760)
    for i in range(16):
        c.rotate(22.5); c.drawPath(poly([(0,0),(-46,-1500),(46,-1500)]),P(C('#FFF6CF',60)))
    c.restore()
    o=ease(u/.3)
    for s in(-1,1):
        x=540+s*370; w=330*(1-o)+70
        fo(c,poly([(x,330),(x-s*w,300 if o<.5 else 290),(x-s*w,1270),(x,1240)]),P(None,sh=lin(x,0,x-s*w,0,['#6B3A22','#A5623A'])),9); ell(c,x-s*(w-20),800,11,16,P('#F5C542'))
    up=ease((u-.1)/.25)
    char(c,'sandia',540,1330,1.42,'angry',m('SANDRA'),t,(0,.1),hands=((-230,-150-330*up),(230,-150-330*up)))
    c.restore()
    if u<1.2: lines(c,t,a=130)
def couple(c,t,m,ep,el,hp=None,hl=None,vp='vestido velo tiara perlas',lp=(.6,0),ll=(-.6,0)):
    char(c,'aguacate',540,1200,.82,'shock' if ep=='shock' else 'neutral',0,t,front=lambda c,a,b:fo(c,skia.Path().addRoundRect(R(-75,-190,150,100),8,8),'#8E1B2E',6),hands=((-75,-130),(75,-130)))
    char(c,'perla',300,1340,1.12,ep,m('PERLA'),t,lp,variant=vp,hands=hp,front=(lambda c,a,b:bouquet(c,b[0],b[1]-40,1.1)) if not hp else None)
    char(c,'limon',785,1340,1.12,el,m('LISANDRO'),t,ll,hands=hl)
def altar2(c,u,d,t,m,L):
    c.save(); z=1.08+.025*u; cam(c,540,850,z); altar_bg(c,0)
    e='happy' if u<d*.72 else 'shock'
    couple(c,t,m,e,'smug',vp='vestido velo tiara perlas',lp=(.7,0) if e=='happy' else (-.2,.2))
    guests(c,t,0 if e=='happy' else 1); c.restore(); petals(c,t); vig(c)
def altar3(c,u,d,t,m,L):
    c.save(); cam(c,600,830,1.32+.03*u); altar_bg(c,0)
    couple(c,t,m,'sad','angry' if u>d*.4 else 'sad',lp=(.8,-.1),ll=(-.8,0) if u<d*.4 else (.9,0),hl=((-215,-250),(250,-330)) if u>d*.4 else ((-210,-200),(120,-190)),hp=((-120,-150),(90,-190)))
    c.restore(); petals(c,t,12); vig(c)
def altar4(c,u,d,t,m,L):
    c.save(); cam(c,540,850,1.2+.04*u)
    c.save(); c.translate(W,0); c.scale(-1,1); altar_bg(c,0); c.restore(); guests(c,t,1)
    pt=ease(u/.3)
    char(c,'sandia',540,1350,1.4,'angry' if L['id']=='b1b' else 'smug',m('SANDRA'),t,(-.8,0),hands=((-175-95*pt,-200-150*pt),(130,-150)))
    c.restore(); vig(c)
def altar5(c,u,d,t,m,L):
    close_bg(c,t,'#C9638A','#3B1030')
    s=6*max(0,1-u/.4)
    c.save(); cam(c,540,700,1.0+.04*u,s*sin(u*60),0); e='cry' if L['id']=='c1' else 'shock' if m('PERLA')<.08 else 'worried'
    char(c,'perla',540,1500,2.05,'cry' if L['id']=='c1' else e if e=='shock' else 'sad',m('PERLA'),t,(.5,0),variant='vestido velo tiara perlas',hands=((-90,-120),(110,-130)))
    c.restore(); vig(c)
def altar6(c,u,d,t,m,L):
    a3=L['id']=='a3'
    close_bg(c,t,'#E8A33A' if a3 else '#7A1030','#4A1C10' if a3 else '#120208')
    c.save(); s=(10 if a3 else 0)*max(0,1-u/.5); cam(c,540,700,1.0+.06*u,s*sin(u*60),0)
    if a3: char(c,'limon',540,1500,2.0,'shock',m('LISANDRO'),t,(-.6,.1),hands=((-190,-330),(190,-330)))
    else: char(c,'limon',540,1500,2.0,'evil',m('LISANDRO'),t,(-.5,.2),hands=((-60,-165),(60,-155)),tilt=3*sin(t*1.4))
    c.restore()
    if a3: lines(c,t,a=80)
    vig(c,200)
def title(c,u,d,t,m,L):
    c.save(); cam(c,540,820,1.1); altar_bg(c,0); c.restore(); c.drawRect(R(0,0,W,H),P(C('#2A0620',165)))
    a=back(u/.45); b=back((u-.15)/.45)
    char(c,'limon',850+500*(1-a),1390,1.15,'evil',0,t,(-.7,0)); char(c,'sandia',250-500*(1-a),1390,1.08,'angry',0,t,(.8,0),hands=((-210,-170),(250,-300)))
    char(c,'perla',545,1440,1.2,'cry',0,t,(0,.2),variant='vestido velo tiara perlas',hands=((-90,-130),(90,-130)))
    bigtitle(c,400,k=max(.01,b))
    k=ease((u-.9)/.3)
    if k>0:
        c.save(); c.translate(540,680); c.scale(k,k); fo(c,skia.Path().addRoundRect(R(-330,-52,660,104),52,52),'#D3122E',8,C('#FFE9A8')); text(c,'CAP. 1: LA BODA',0,24,'title',70); c.restore()
    petals(c,t,18); flash(c,.8-u/.2)
def flash1(c,u,d,t,m,L):
    c.drawRect(R(0,0,W,H),P(None,sh=lin(0,0,0,1200,['#1C2238','#3E4E6E','#7C89A0'])))
    for i,(x,y,r) in enumerate(((150,260,150),(380,200,190),(700,240,210),(980,290,170),(560,330,150))): ell(c,x+20*sin(t*.5+i),y,r*1.2,r*.62,P(C('#2A3048' if i%2 else '#3A425E',240)))
    li=(u%1.7)<.12
    if li: c.drawPath(poly([(690,330),(610,560),(670,560),(590,820),(740,500),(680,500),(760,330)]),P('#FFF8C8'))
    gone=ease((u-d*.50)/.7)
    wave(c,1010,34,0,'#2F4A6E',t)
    bx,by=540,1060+26*sin(t*2.1)+gone*560
    c.save(); c.translate(bx,by); c.rotate(9*sin(t*1.7)+gone*38)
    c.drawLine(40,-60,40,-470,P(OUT,sw=26)); c.drawLine(40,-60,40,-470,P('#8A5A32',sw=14))
    q=skia.Path(); q.moveTo(56,-460); q.quadTo(300,-330,270,-120); q.lineTo(56,-120); q.close(); fo(c,q,'#F6EBD2',7); text(c,'P',145,-190,'title',120,'#8DB02B')
    char(c,'peral',-95,-20,.72,'shock',0,t,(0,-.4),hands=((-200,-420),(60,-330)))
    q=skia.Path(); q.moveTo(-300,-100); q.lineTo(300,-100); q.quadTo(250,70,150,80); q.lineTo(-170,80); q.quadTo(-260,50,-300,-100); q.close(); fo(c,q,P(None,sh=lin(0,-100,0,80,['#B5753F','#6B3A1C'])),9)
    c.drawLine(-284,-50,284,-50,P('#F6EBD2',sw=12)); text(c,'LA DULZURA',0,30,'title',56,'#FFE9A8')
    c.restore()
    wave(c,1130,44,2,'#23395A',t)
    if gone>.6:
        k=ease((gone-.6)/.4); x,y=540+20*sin(t),1190+14*sin(t*2.1)+(1-k)*80
        c.save(); c.translate(x,y); c.rotate(8*sin(t*1.6)); c.scale(1.5,1.5); fo(c,oval(0,0,150,26),'#D8B46A',7); fo(c,smooth([(-80,-4),(-70,-74),(0,-92),(70,-74),(80,-4),(0,4)]),'#E6C680',7); c.drawLine(-78,-18,78,-18,P('#7A3A1C',sw=15)); c.restore()
    wave(c,1260,40,4,'#172A47',t)
    rain(c,t,90,130); flash(c,.35 if li else 0); sepia(c,u)
def sepia(c,u):
    vig(c,210,'#2A1606'); flash(c,.9-u/.35,'#FFF3D0')
    k=skia.Path().addRoundRect(R(50,236,520,84),42,42); c.drawPath(k,P(C('#2A1606',190))); text(c,'HACE 5 AÑOS' if u>=0 else '',310,297,'title',58,'#FFE9A8')
def heart(c,x,y,s,col):
    q=skia.Path(); q.moveTo(0,10); q.cubicTo(-40,-25,-18,-50,0,-26); q.cubicTo(18,-50,40,-25,0,10); c.save(); c.translate(x,y); c.scale(s,s); c.drawPath(q,P(col)); c.restore()
def flash2(c,u,d,t,m,L):
    c.save(); cam(c,540,880,1.1+.012*u); hac_bg(c,0); a=ease((u-d*.46)/.7); e='sad' if a<.6 else ('love' if u<d*.86 else 'worried')
    char(c,'perla',320,1350,1.15,e if e!='worried' else 'shock',0,t,(0,.7) if a<.5 else (.8,0),variant='')
    def fl(c,hl,hr): bouquet(c,hl[0],hl[1]-30,1.25,('#FF3B55','#FF8FA8','#FFD6E2'))
    late=u>d*.8
    def fr(c,hl,hr):
        fl(c,hl,hr)
        if late:
            c.save(); c.translate(hr[0],hr[1]-10); fo(c,skia.Path().addRoundRect(R(-30,-30,60,60),8,8),'#8E1B2E',6); c.drawCircle(0,-46,18,P('#F5C542',sw=8)); ell(c,0,-68,11,9,P('#BFF2FF')); c.restore()
    char(c,'limon',800+620*(1-a),1350,1.15,'smug',0,t,(-.7,0),walk=1 if 0<a<1 else 0,hands=((-190,-240),(180,-300 if late else -170)),front=fr)
    c.restore()
    if a>=1:
        for i in range(7): v=((t*.45+i/7)%1); heart(c,420+i*45+20*sin(t*2+i),880-v*460,(.6+.5*(i%3)/2),C('#FF4A78',230*(1-v)))
    petals(c,t,10); sepia(c,u+.4)
def ring(c,u,d,t,m,L):
    c.drawRect(R(0,0,W,H),P(None,sh=rad(540,760,1100,['#B04A78','#4A1238','#16040F'])))
    r=random.Random(1)
    for i in range(26):
        x,y=r.random()*W,r.random()*1500; s=4+10*abs(sin(t*2+i)); ell(c,x,y,s,s,P(C('#FFE9F2',60),blur=4))
    z=1+.35*ease(u/3.2)
    c.save(); c.translate(540,790); c.scale(z,z); c.rotate(3*sin(t))
    limb(c,-430,900,-282,120,SP['perla']['limb'],w=100,bend=50,hand=False); limb(c,430,900,282,120,SP['perla']['limb'],w=100,bend=-50,hand=False)
    q=skia.Path(); q.addOval(skia.Rect(-290,-190,290,250)); q.addOval(skia.Rect(-222,-118,222,166)); q.setFillType(skia.PathFillType.kEvenOdd)
    c.drawOval(skia.Rect(-250,-160,250,215),P(None,sh=lin(0,-160,0,215,['#A86A12','#FFE08A','#D8952A'])))
    c.drawOval(skia.Rect(-222,-40,222,235),P(None,sh=rad(0,60,300,['#7A2A58','#3A0F2C'])))
    c.save(); c.clipPath(oval(0,28,250,187),True); k=ease((u-2.2)/.8)
    tp=skia.Path(); tp.moveTo(-236,20); tp.quadTo(0,-212,236,20)
    f=font('hand',74); s='Para Sandra, por siempre'
    w=f.measureText(s); pm=skia.PathMeasure(tp,False); Ln=pm.getLength(); sc=min(1,Ln*.86/w); x=(Ln-w*sc)/2; f=font('hand',74*sc)
    for ch in s:
        cw=f.measureText(ch); pos,tan=pm.getPosTan(x+cw/2)
        c.save(); c.translate(pos.x(),pos.y()+34); c.rotate(math.degrees(math.atan2(tan.y(),tan.x()))); c.drawString(ch,-cw/2,0,f,P(C('#FFF6C8',int(150*k)),sw=10,blur=6)); c.drawString(ch,-cw/2,0,f,P(C('#5A1208',int(255*k)))); c.drawString(ch,-cw/2,0,f,P(C('#5A1208',int(255*k)),sw=2.5)); c.restore(); x+=cw
    c.restore()
    c.drawOval(skia.Rect(-270,-176,270,232),P('#8A5210',sw=52)); c.drawOval(skia.Rect(-270,-176,270,232),P(None,sw=38,sh=lin(-290,0,290,0,['#F2B93A','#FFF2B0','#E0A02A','#FFE08A','#C8862A'])))
    fo(c,poly([(-70,-250),(-40,-300),(40,-300),(70,-250),(0,-176)]),P(None,sh=lin(0,-300,0,-176,['#FFFFFF','#7FDDF5'])),7); c.drawLine(-70,-250,70,-250,P('#4AA9C9',sw=4)); c.drawLine(-20,-250,0,-180,P('#4AA9C9',sw=4)); c.drawLine(20,-250,0,-180,P('#4AA9C9',sw=4))
    for x,y in((-284,100),(284,100)): ell(c,x,y,82,74,P(OUT)); ell(c,x,y,74,66,P(SP['perla']['limb']))
    s=.5+.5*sin(t*5); c.save(); c.translate(48,-292)
    for a in(0,90): c.rotate(a); c.drawPath(poly([(0,-60*s-10),(8,0),(0,60*s+10),(-8,0)]),P('#FFFFFF'))
    c.restore(); c.restore(); vig(c,200)
def deed(c,u,d,t,m,L):
    out=ease((u-d*.62)/.5)
    sh=10*max(0,1-u/.5)
    c.save(); cam(c,540,850,1.12+.03*u,sh*sin(u*70),0); altar_bg(c,0); c.drawRect(R(-100,-100,W+300,H+300),P(C('#3A0418',90)))
    char(c,'perla',300+120*out,1345,1.05,'cry' if out>.2 else 'shock',0,t,(.7,-.3),variant='vestido velo tiara perlas',hands=((-190,-330),(190,-330)) if out>.3 else None,tilt=4*sin(t*12)*(out>.3))
    if out>0: char(c,'coco',130-520*(1-out),1350,1.0,'angry',0,t,hands=((-190,-170),(230,-230)),walk=1 if out<1 else 0)
    up=back(u/.35)
    def doc(c,hl,hr):
        c.save(); c.translate(hl[0]-10,hl[1]-120); c.rotate(-8+2*sin(t*3)); fo(c,skia.Path().addRect(R(-115,-165,230,300)),'#FFF9E6',7); text(c,'VENTA',0,-108,'title',58,'#B3122A')
        text(c,'Hacienda',0,-62,'sub',30,'#3A1F1A'); text(c,'La Dulzura',0,-28,'sub',30,'#3A1F1A')
        for i in range(3): c.drawLine(-84,6+i*22,84-(i==2)*60,6+i*22,P(C('#9A8A78'),sw=5))
        text(c,'Perla',-20,108,'hand',60,'#2A3FA0'); ell(c,74,90,26,26,P('#D3122E')); c.restore()
    char(c,'limon',790,1350,1.22,'evil' if m('LISANDRO')>.08 else 'laugh',m('LISANDRO'),t,(-.6,.1),hands=((-175,-250-130*up),(190,-150 if out<=0 else -330)),front=doc)
    guests(c,t,1); c.restore(); vig(c,190); flash(c,.9-u/.15,'#FF3B55')
def storm(c,t):
    li=(t%3.1)<.1 or .18<(t%3.1)<.24
    rain(c,t,140,150); flash(c,.4 if li else 0,'#DCE8FF')
def rain1(c,u,d,t,m,L):
    c.save(); cam(c,540,880,1.02+.03*u); gate_bg(c,0); gate(c,t)
    f=ease(u/.7); char(c,'perla',540,1150+230*f,1.12,'cry',0,t,(0,.6),variant='vestido velo mojado',hands=((-110,-110),(110,-110)),tilt=-18*(1-f))
    c.restore(); storm(c,t); vig(c,200,'#02030F')
def gate_s(c,u,d,t,m,L):
    c.save(); cam(c,540,800,1.25+.04*u); gate_bg(c,0); char(c,'limon',540,1290,1.35,'evil' if m('LISANDRO')>.08 else 'laugh',m('LISANDRO'),t,(0,.2),hands=((-170,-190),(225,-390+36*sin(t*10))),front=lambda c,a,b:(c.drawCircle(b[0],b[1]-38,22,P('#F5C542',sw=8)),c.drawLine(b[0],b[1]-16,b[0],b[1]+44,P('#F5C542',sw=9)),c.drawLine(b[0],b[1]+40,b[0]+18,b[1]+40,P('#F5C542',sw=9))))
    gate(c,t,0); c.restore(); storm(c,t); vig(c,200,'#02030F')
def rain2(c,u,d,t,m,L):
    c.save(); cam(c,540,700,1.0+.05*u); c.save(); c.translate(0,-120); gate_bg(c,0); c.restore(); c.drawRect(R(-200,-200,W+400,H+400),P(C('#0B1030',120)))
    char(c,'perla',540,1500,2.0,'cry',m('PERLA'),t,(.1,-.7),variant='vestido velo mojado',hands=((-50,-135),(50,-135)))
    c.restore(); storm(c,t); vig(c,200,'#02030F')
def rain3(c,u,d,t,m,L):
    c.save(); cam(c,540,870,1.12+.012*u); gate_bg(c,0); gate(c,t)
    a=ease(u/1.2); give=ease((u-1.6)/.5)
    char(c,'perla',290,1370,1.12,'shock' if u<1.5 else 'sad',m('PERLA'),t,(.8,0),variant='vestido velo mojado',hands=((-110,-120),(110+60*give,-130-70*give)))
    def fr(c,hl,hr): envelope(c,hl[0]-30,hl[1]-34,1.1); umb(c,hr[0],hr[1])
    char(c,'kike',780+500*(1-a),1370,1.2,'worried' if m('KIKE')>.08 else 'sad',m('KIKE'),t,(-.8,0),walk=1 if a<1 else 0,hands=((-150-60*give,-220),(120,-250)),front=fr)
    c.restore(); storm(c,t); vig(c,190,'#02030F')
TXT=["Hija:","no te cases con","ese limón.","Él me tiró al mar.","Estoy vivo...","y más cerca de lo","que crees."]
def letter(c,u,d,t,m,L):
    c.drawRect(R(0,0,W,H),P(None,sh=rad(540,760,1200,['#3A4470','#0B1030'])))
    c.save(); cam(c,540,800,1.0+.02*u); c.translate(540,790); c.rotate(-3+sin(t*1.1))
    c.drawRect(R(-400,-520,820,1060),P(C('#000000',120),blur=20)); fo(c,skia.Path().addRect(R(-410,-540,820,1050)),P(None,sh=lin(-400,-500,400,500,['#FFF9E6','#F0DDB0'])),8)
    for i in range(11): c.drawLine(-360,-400+i*84,360,-400+i*84,P(C('#C9A86A',90),sw=3))
    n=sum(map(len,TXT)); k=int(n*min(1,u/(d*.83))*1.04)
    for i,s in enumerate(TXT):
        if k<=0: break
        f=font('hand',102); p=s[:k]; c.drawString(p,-350,-420+i*118,f,P('#1F3A8A')); c.drawString(p,-350,-420+i*118,f,P('#1F3A8A',sw=3)); k-=len(s)
    for x,y,r in((250,330,40),(-280,400,28),(320,-380,24)): ell(c,x,y,r,r*.9,P(C('#7FA8D8',70)))
    if u>d*.8:
        z=back((u-d*.8)/.3); c.save(); c.translate(250,400); c.scale(z*.36,z*.36); c.rotate(12); body=smooth(SP['perla']['b']); c.translate(0,330); c.drawPath(body,P('#3E6E1C',sw=26)); c.drawLine(0,-556,8,-640,P('#3E6E1C',sw=26)); c.restore()
    limb(c,-560,700,-380,380,SP['perla']['limb'],w=90,bend=20); limb(c,560,700,395,300,SP['perla']['limb'],w=90,bend=-20)
    c.restore(); rain(c,t,50,90); vig(c,200,'#02030F')
def shock(c,u,d,t,m,L):
    c.drawRect(R(0,0,W,H),P(None,sh=rad(540,760,1200,['#5A6AB0','#0B1030'])))
    s=16*max(0,1-u/.6); c.save(); cam(c,540,700,1.0+.12*ease(u/1.4),s*sin(u*70),s*cos(u*55)); char(c,'perla',540,1500,2.05,'shock',m('PERLA'),t,(0,0),variant='vestido velo mojado',hands=((-215,-350),(215,-350))); c.restore()
    lines(c,t,a=90); rain(c,t,70,120); vig(c,190,'#02030F'); flash(c,1-u/.25)
def shock2(c,u,d,t,m,L):
    c.save(); cam(c,540,870,1.12+.02*u); gate_bg(c,0); gate(c,t)
    k=ease((u-.8)/.6); sil(c,935,1290+200*(1-k),.8,t); bush(c,945,1270,1.15)
    char(c,'perla',270,1370,1.1,'shock',0,t,(.9,0),variant='vestido velo mojado')
    char(c,'kike',600,1375,1.12,'shock' if m('KIKE')<.08 else 'worried',m('KIKE'),t,(.9,0),hands=((-190,-220),(120,-250)),front=lambda c,a,b:umb(c,b[0],b[1]))
    c.restore(); storm(c,t); vig(c,200,'#02030F')
def end(c,u,d,t,m,L):
    c.drawRect(R(0,0,W,H),P(None,sh=rad(540,700,1200,['#4A5AA8','#141C48','#05070F'])))
    ell(c,540,620,330,330,P(C('#E8EEFF',60),blur=40)); ell(c,540,620,270,270,P('#F4F2DC')); ell(c,440,560,40,34,P('#E0DCC0')); ell(c,620,700,54,44,P('#E0DCC0'))
    sil(c,540,1180-10*ease(u/3),1.15+.03*u,t); bush(c,300,1180,1.3); bush(c,790,1190,1.35); bush(c,540,1250,1.1)
    c.drawRect(R(0,1290,W,700),P('#0B1A14')); rain(c,t,80,100); vig(c,190,'#02030F')
    k=back(u/.4); c.save(); c.translate(540,250); c.scale(k,k); text(c,'¿DÓNDE SE ESCONDE',0,0,'title',92,'#FFFFFF','#1A0614',26); text(c,'DON PERAL?',0,112,'title',122,'#FFD23C','#1A0614',30); c.restore()
    w=u-1.75
    if w>0:
        k=back(w/.4)*(1+.03*sin(t*6)); c.save(); c.translate(540,1395); c.scale(k,k); fo(c,skia.Path().addRoundRect(R(-400,-78,800,156),78,78),P(None,sh=lin(0,-78,0,78,['#FF4A78','#C4123F'])),10,C('#FFFFFF')); text(c,'Comenta PERA',0,32,'title',100,'#FFFFFF','#6B0A26',12); c.restore()
        text(c,'para el CAPÍTULO 2',540,1555,'title',78,'#FFE9A8','#1A0614',20)
    flash(c,.8-u/.2)
S={k:v for k,v in globals().items() if callable(v)}; S['gate']=gate_s
