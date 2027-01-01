# Motor de personajes de frutinovelas (aspecto fijo de cada personaje).
# Igual al del Cap. 1 de La Pera Traicionada; no cambiar para mantener el mismo aspecto.
import skia, math, random
from math import sin,cos,pi
W,H=1080,1920
OUT=0xFF3A1F1A
def C(h,a=255):
    h=h.lstrip('#'); return skia.Color(int(h[0:2],16),int(h[2:4],16),int(h[4:6],16),int(a))
def P(col,**k):
    p=skia.Paint(AntiAlias=True)
    if isinstance(col,str): col=C(col)
    if col is not None: p.setColor(col)
    if 'sw' in k:
        p.setStyle(skia.Paint.kStroke_Style); p.setStrokeWidth(k['sw']); p.setStrokeCap(skia.Paint.kRound_Cap); p.setStrokeJoin(skia.Paint.kRound_Join)
    if 'sh' in k: p.setShader(k['sh'])
    if 'blur' in k: p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,k['blur']))
    return p
def lin(x0,y0,x1,y1,cols,pos=None):
    return skia.GradientShader.MakeLinear([skia.Point(x0,y0),skia.Point(x1,y1)],[C(c) if isinstance(c,str) else c for c in cols],pos)
def rad(x,y,r,cols,pos=None):
    return skia.GradientShader.MakeRadial(skia.Point(x,y),r,[C(c) if isinstance(c,str) else c for c in cols],pos)
def R(x,y,w,h): return skia.Rect.MakeXYWH(x,y,w,h)
def ell(c,x,y,rx,ry,p): c.drawOval(skia.Rect(x-rx,y-ry,x+rx,y+ry),p)
def poly(pts,close=True):
    q=skia.Path(); q.moveTo(*pts[0]); [q.lineTo(*a) for a in pts[1:]]
    if close:q.close()
    return q
def smooth(pts):
    """catmull-rom cerrada"""
    q=skia.Path(); n=len(pts); q.moveTo(*pts[0])
    for i in range(n):
        p0,p1,p2,p3=pts[i-1],pts[i],pts[(i+1)%n],pts[(i+2)%n]
        q.cubicTo(p1[0]+(p2[0]-p0[0])/6,p1[1]+(p2[1]-p0[1])/6,p2[0]-(p3[0]-p1[0])/6,p2[1]-(p3[1]-p1[1])/6,*p2)
    q.close(); return q
def fo(c,q,fill,sw=7,out=OUT):
    c.drawPath(q,fill if isinstance(fill,skia.Paint) else P(fill))
    if sw: c.drawPath(q,P(out,sw=sw))
def ease(x): x=max(0,min(1,x)); return x*x*(3-2*x)
def back(x):
    x=max(0,min(1,x)); return 1+2.7*(x-1)**3+1.7*(x-1)**2
G='/usr/share/fonts/truetype/google-fonts/'
_f={}
def font(name,size):
    k=(name,round(size,1))
    if k not in _f: _f[k]=skia.Font(skia.Typeface.MakeFromFile(FN[name]),size)
    return _f[k]
FN=dict(title='LilitaOne-Regular.ttf',hand='Caveat.ttf',sub=G+'Poppins-Bold.ttf',black=G+'ofl/archivoblack/ArchivoBlack-Regular.ttf')
def text(c,s,x,y,name,size,fill='#FFFFFF',stroke=None,sw=0,maxw=None,align='c',sh=None):
    f=font(name,size); w=f.measureText(s)
    if maxw and w>maxw: f=font(name,size*maxw/w); w=f.measureText(s)
    X=x-w/2 if align=='c' else x
    if stroke: c.drawString(s,X,y,f,P(stroke,sw=sw))
    c.drawString(s,X,y,f,P(fill,sh=sh) if sh else P(fill))
    return w

# ---------- CUERPOS ----------
pear=[(0,-560),(58,-540),(88,-480),(108,-410),(160,-320),(172,-225),(130,-130),(50,-96),(-50,-96),(-130,-130),(-172,-225),(-160,-320),(-108,-410),(-88,-480),(-58,-540)]
lemon=[(0,-590),(34,-560),(90,-520),(150,-430),(166,-330),(140,-210),(80,-130),(26,-98),(-26,-98),(-80,-130),(-140,-210),(-166,-330),(-150,-430),(-90,-520),(-34,-560)]
banana=[(36,-650),(70,-628),(112,-560),(146,-460),(158,-350),(150,-240),(118,-150),(52,-100),(-52,-100),(-122,-150),(-150,-250),(-148,-370),(-120,-480),(-66,-578),(0,-636)]
def oval(cx,cy,rx,ry):
    q=skia.Path(); q.addOval(skia.Rect(cx-rx,cy-ry,cx+rx,cy+ry)); return q
def ol(rx,ry,cy): return [(rx*sin(a*pi/8),cy-ry*cos(a*pi/8)) for a in range(16)]
SP={
 'perla':dict(b=pear,g=('#F4F59A','#C9DD4B','#8DB02B'),fy=-345,ex=52,iris='#3E8E5A',lash=1,lip='#E0506E',brow='#5A4A1A',es=1.0,sh=(118,-245),limb='#B9D043'),
 'limon':dict(b=lemon,g=('#FFF79A','#FFDF2E','#E0A80C'),fy=-400,ex=52,iris='#6B4A1E',lash=0,lip='#8A2B22',brow='#1B1414',es=.92,sh=(135,-270),limb='#F5CF25'),
 'sandia':dict(b=ol(185,215,-315),g=('#7EDB6B','#3FA64A','#1F6E35'),fy=-365,ex=62,iris='#7A3B12',lash=1,lip='#D3122E',brow='#12301A',es=1.05,sh=(160,-255),limb='#4DB356'),
 'kike':dict(b=ol(140,170,-280),g=('#C99A5F','#9A6B38','#6A4420'),fy=-315,ex=48,iris='#3F7D2A',lash=0,lip='#7A2E22',brow='#3B2410',es=.98,sh=(120,-240),limb='#9A6B38'),
 'peral':dict(b=pear,g=('#E9E58A','#B9BE45','#7C8A28'),fy=-345,ex=50,iris='#3E8E5A',lash=0,lip='#8A3B2E',brow='#E8E4DA',es=.88,sh=(118,-245),limb='#A9B23C'),
 'coco':dict(b=ol(165,180,-300),g=('#9A6A45','#6B4326','#3F2413'),fy=-350,ex=54,iris='#222222',lash=0,lip='#5A1E16',brow='#22120A',es=.9,sh=(145,-250),limb='#6B4326'),
 'aguacate':dict(b=pear,g=('#7FA64A','#4C7A2C','#2C5218'),fy=-345,ex=48,iris='#4A3218',lash=0,lip='#6A2E22',brow='#1F300F',es=.85,sh=(118,-245),limb='#4C7A2C'),
 # La Voz Robada (desde el 2026-12-25)
 'mora':dict(b=ol(150,178,-292),g=('#A266C8','#5E2C88','#2E0E4A'),fy=-352,ex=52,iris='#D08A2E',lash=1,lip='#FF5C9A',brow='#1A0A24',es=1.0,sh=(128,-245),limb='#6A3A92'),
 'tomate':dict(b=ol(172,158,-275),g=('#FF8A72','#E8261E','#A40E10'),fy=-330,ex=50,iris='#5A3A1E',lash=0,lip='#7A1A12',brow='#3A1A0A',es=.95,sh=(150,-232),limb='#E8261E'),
 'granada':dict(b=ol(180,182,-300),g=('#FF7A96','#D0103A','#7A0624'),fy=-356,ex=54,iris='#7A2A6A',lash=1,lip='#FF1A5A',brow='#3A0010',es=1.02,sh=(156,-250),limb='#D0103A'),
 # La Naranja Prohibida (desde el 2027-01-01)
 'naranja':dict(b=ol(160,170,-290),g=('#FFD27A','#FF8C1A','#C45208'),fy=-350,ex=52,iris='#2E8A4A',lash=1,lip='#E8305A',brow='#5A2A08',es=1.0,sh=(138,-245),limb='#F08A1E'),
 'banano':dict(b=banana,g=('#FFF6A0','#F7D524','#C99A0A'),fy=-420,ex=48,iris='#5A3A1A',lash=0,lip='#7A3A12',brow='#3A2208',es=.94,sh=(128,-250),limb='#E8C21E'),
 'toronja':dict(b=ol(184,188,-305),g=('#FFC0A0','#F0705A','#A8322A'),fy=-362,ex=54,iris='#2A7A3A',lash=1,lip='#9A0A3E',brow='#2A0A0A',es=1.0,sh=(160,-255),limb='#E0604A'),
 'naranjo':dict(b=ol(172,176,-296),g=('#FFB860','#E0701A','#8A3A08'),fy=-352,ex=50,iris='#3A2A10',lash=0,lip='#6A2A12',brow='#D8D4CC',es=.9,sh=(150,-250),limb='#E0701A'),
 'maracuya':dict(b=ol(158,172,-290),g=('#B884A8','#6E3A62','#3E1A3A'),fy=-345,ex=46,iris='#C9A400',lash=0,lip='#3A0A1A',brow='#120610',es=.88,sh=(136,-245),limb='#6E3A62'),
}
def eye(c,x,y,s,side,emo,blink,look,D):
    rx,ry=40*s,50*s
    if emo=='shock': rx*=1.14;ry*=1.2
    if emo in('evil','angry','laugh'): ry*=.82
    if blink>.6 or (emo=='laugh'):
        q=skia.Path(); up=-1 if emo=='laugh' else 1
        q.moveTo(x-rx,y); q.quadTo(x,y+up*26*s,x+rx,y); c.drawPath(q,P(OUT,sw=8*s))
        return
    ell(c,x,y,rx,ry,P('#FFFFFF'))
    c.save(); q=oval(x,y,rx,ry); c.clipPath(q,True)
    ir=27*s*(.72 if emo=='shock' else 1); lx,ly=x+look[0]*15*s,y+look[1]*17*s
    ell(c,lx,ly,ir,ir*1.1,P(None,sh=rad(lx,ly+8*s,ir*1.2,[D['iris'],'#150B08'])))
    ell(c,lx,ly,ir*.52,ir*.58,P('#0B0606'))
    ell(c,lx-9*s,ly-11*s,9*s,10*s,P('#FFFFFF')); ell(c,lx+9*s,ly+10*s,4.5*s,4.5*s,P(C('#FFFFFF',220)))
    if emo in('sad','cry','love'): ell(c,x,y+ry*.95,rx*.95,ry*.34,P(C('#BFE6FF',190)))
    lid={'evil':.42,'angry':.3,'sad':.24,'cry':.2,'smug':.45}.get(emo,.08)
    lid=max(lid,blink)
    c.save(); c.translate(x,y-ry+2*ry*lid); c.rotate({'evil':14,'angry':20,'sad':-14,'cry':-14}.get(emo,0)*side*-1)
    c.drawRect(R(-rx*2,-ry*3,rx*4,ry*3),P(D['g'][1])); c.drawLine(-rx*2,0,rx*2,0,P(OUT,sw=7*s)); c.restore()
    c.restore()
    c.drawPath(q,P(OUT,sw=6*s))
    if D['lash']:
        for k in(0,1,2):
            a=(-.15+.42*k); sx=side
            x0=x+sx*rx*cos(a+.1);y0=y-ry*sin(a+.35)
            c.drawLine(x0,y0,x0+sx*24*s*cos(a),y0-(10+12*k*.6)*s,P(OUT,sw=6*s))
def face(c,D,emo='neutral',mouth=0,blink=0,look=(0,0),t=0,wet=0):
    fy,ex,s=D['fy'],D['ex'],D['es']
    for sd in(-1,1): ell(c,sd*(ex+34),fy+62*s,26*s,15*s,P(C('#FF6B6B',95 if D is not SP['sandia'] else 130),blur=6))
    for sd in(-1,1): eye(c,sd*ex,fy,s,sd,emo,blink,look,D)
    br={'neutral':(0,0),'happy':(-6,-8),'love':(-10,-14),'sad':(4,-18),'cry':(4,-22),'angry':(14,22),'evil':(10,20),'shock':(-26,-10),'laugh':(-8,10),'smug':(0,12)}.get(emo,(0,0))
    for sd in(-1,1):
        c.save(); c.translate(sd*ex,fy-74*s+br[0]*s); c.rotate(-br[1]*sd)
        if emo=='smug' and sd==1: c.translate(0,-18*s)
        q=skia.Path(); q.moveTo(-36*s,6*s); q.quadTo(0,-14*s,36*s,6*s); c.drawPath(q,P(D['brow'],sw=(15 if not D['lash'] else 9)*s)); c.restore()
    my=fy+92*s; lip=D['lip']
    m=mouth
    if m>.08:
        w=(34+16*min(1,m))*s; h=(10+46*m)*s
        if emo in('shock',): w*=.8;h*=1.2
        q=skia.Path(); q.moveTo(-w,my-4)
        if emo in('happy','evil','laugh','love','smug'): q.quadTo(0,my+6,w,my-4); q.cubicTo(w*.8,my+h*1.3,-w*.8,my+h*1.3,-w,my-4)
        else: q.cubicTo(-w*.7,my-h*.7,w*.7,my-h*.7,w,my-4); q.cubicTo(w*.8,my+h,-w*.8,my+h,-w,my-4)
        q.close(); c.drawPath(q,P('#4A0D14')); c.save(); c.clipPath(q,True)
        ell(c,0,my+h*.85,w*.6,h*.45,P('#F0677A')); c.drawRect(R(-w,my-h*.75,2*w,h*.42+4),P('#FFFFFF')); c.restore()
        c.drawPath(q,P(lip if D['lash'] else OUT,sw=(9 if D['lash'] else 6)*s))
    elif emo=='shock':
        ell(c,0,my+8,18*s,26*s,P('#4A0D14')); c.drawOval(skia.Rect(-18*s,my+8-26*s,18*s,my+8+26*s),P(lip if D['lash'] else OUT,sw=8*s))
    else:
        k={'happy':24,'love':26,'evil':22,'laugh':30,'smug':16,'sad':-20,'cry':-24,'angry':-18}.get(emo,8)*s
        q=skia.Path(); q.moveTo(-34*s,my-k*.4); q.quadTo(0 if emo not in('evil','smug') else 18*s,my+k,34*s,my-k*.4-(12*s if emo in('evil','smug') else 0)); c.drawPath(q,P(lip if D['lash'] else OUT,sw=(11 if D['lash'] else 7)*s))
    if emo=='cry' or wet:
        for sd in(-1,1):
            for j in(0,.5):
                u=(t*.8+j+.2*sd)%1
                x=sd*(ex+20*s); y=fy+44*s+u*130
                q=skia.Path(); q.moveTo(x,y-20); q.cubicTo(x+14,y,x+11,y+14,x,y+14); q.cubicTo(x-11,y+14,x-14,y,x,y-20)
                c.drawPath(q,P(C('#8FD8FF',int(230*(1-u*.7))))); c.drawPath(q,P(C('#2E7FB8',int(200*(1-u*.7))),sw=3))
def limb(c,x0,y0,x1,y1,col,w=26,bend=30,hand=True,handcol=None):
    mx,my=(x0+x1)/2,(y0+y1)/2; dx,dy=x1-x0,y1-y0; L=math.hypot(dx,dy)+1e-6
    q=skia.Path(); q.moveTo(x0,y0); q.quadTo(mx-dy/L*bend,my+dx/L*bend,x1,y1)
    c.drawPath(q,P(OUT,sw=w+12)); c.drawPath(q,P(col,sw=w))
    if hand:
        ell(c,x1,y1,w*.86+6,w*.86+6,P(OUT)); ell(c,x1,y1,w*.86,w*.86,P(handcol or col))
def legs(c,D,walk,t,shoe='#2A1A1A',trouser=None):
    for sd in(-1,1):
        l=walk*sin(t*14+(0 if sd>0 else pi))
        x=sd*52; fx=x+l*46; fy=-14-max(0,l)*26*(1 if walk else 0)
        c.drawLine(x,-120,fx,fy,P(OUT,sw=38)); c.drawLine(x,-120,fx,fy,P(trouser or D['limb'],sw=26))
        q=oval(fx+12,fy+2,36,18); fo(c,q,shoe,6)
def path2(p):
    q=skia.Path(); q.moveTo(*p[0]); q.quadTo(*p[1],*p[2]); return q
def char(c,k,x,y,s=1,emo='neutral',mouth=0,t=0,look=(0,0),hands=None,flip=1,walk=0,variant='',tilt=0,behind=None,front=None):
    D=SP[k]
    import zlib; seed=zlib.crc32(k.encode())%37/10
    bl=1 if ((t+seed)%3.3)<.12 else 0
    if emo=='shock': bl=0
    br=1+.012*sin(t*3+seed)+mouth*.018
    c.save(); c.translate(x,y)
    ell(c,0,4,150*s,22*s,P(C('#000000',80),blur=10))
    c.scale(s*flip,s); c.rotate(tilt)
    if walk: c.translate(0,-abs(sin(t*14))*14)
    sx,sy=D['sh']
    hl,hr=hands or ((-sx-50,sy+95+4*sin(t*2+seed)),(sx+50,sy+95+4*sin(t*2+seed+1)))
    c.scale(1/br**.5,br)
    if behind: behind(c)
    body=smooth(D['b'])
    if k=='perla' and 'velo' in variant:
        q=smooth([(0,-600),(120,-560),(190,-380),(250,-120),(230,-10),(0,-30),(-230,-10),(-250,-120),(-190,-380),(-120,-560)])
        c.drawPath(q,P(C('#FFFFFF',130))); c.drawPath(q,P(C('#D8C8E8',200),sw=4))
    if k=='sandia':
        q=smooth([(0,-560),(150,-530),(225,-400),(235,-230),(190,-160),(0,-200),(-190,-160),(-235,-230),(-225,-400),(-150,-530)]); fo(c,q,P(None,sh=lin(0,-560,0,-160,['#3A1420','#7A1E34'])))
    if k in('limon','coco','aguacate'): legs(c,D,walk,t,'#15100F','#22222E' if k!='aguacate' else '#4B3A66')
    elif k=='peral': legs(c,D,walk,t,'#5A3A1C','#6B5A3A')
    elif k=='kike': legs(c,D,walk,t,'#7A3A1C','#2F5C8F')
    elif k=='sandia': legs(c,D,walk,t,'#D3122E')
    elif k=='perla' and 'gala' in variant: legs(c,D,walk,t,'#FFD23C')
    elif k=='perla' and 'vestido' not in variant: legs(c,D,walk,t,'#E77FA0')
    elif k=='mora': legs(c,D,walk,t,'#E8343A')
    elif k=='tomate': legs(c,D,walk,t,'#F2F2F2','#3A3A4A')
    elif k=='granada': legs(c,D,walk,t,'#FFD23C')
    elif k=='maracuya': legs(c,D,walk,t,'#15100F','#2A1030')
    elif k=='naranja': legs(c,D,walk,t,'#2FA88A')
    elif k=='banano': legs(c,D,walk,t,'#5A3A1C','#3A4A6A')
    elif k=='toronja': legs(c,D,walk,t,'#2A0A1A')
    elif k=='naranjo': legs(c,D,walk,t,'#4A2A12','#4A3A2A')
    c.drawPath(body,P(None,sh=rad(-50,-420,330,D['g'],[0,.5,1])))
    c.save(); c.clipPath(body,True)
    if k in('perla','peral'):
        rnd=random.Random(3)
        for i in range(34): ell(c,rnd.uniform(-160,160),rnd.uniform(-540,-110),3.5,3.5,P(C('#7E8E22',120)))
    if k=='sandia':
        for i in range(-3,4):
            q=skia.Path(); xx=i*62
            q.moveTo(xx*.4,-540)
            for j in range(1,10): q.lineTo(xx*(1.1 if 2<j<8 else .8)+(9 if j%2 else -9),-540+j*50)
            c.drawPath(q,P(C('#15592B',110),sw=20))
        ell(c,0,-345,140,112,P(C('#8FE07A',235),blur=10))
    if k in('kike','coco'):
        rnd=random.Random(5)
        for i in range(90 if k=='kike' else 70):
            a,b=rnd.uniform(-160,160),rnd.uniform(-480,-110); c.drawLine(a,b,a+rnd.uniform(-5,5),b+13,P(C(D['g'][2],130),sw=3))
    if k=='aguacate': ell(c,0,-250,120,130,P('#E9EDA0'))
    if k=='mora':
        for j in range(9):
            for i in range(-4,5):
                x=i*40+(20 if j%2 else 0); y=-458+j*40
                ell(c,x,y,19,19,P(C('#24083A',70),sw=4)); ell(c,x-6,y-7,6,5,P(C('#E6C8FF',90)))
    if k=='granada':
        rnd=random.Random(6)
        for i in range(26): ell(c,rnd.uniform(-160,160),rnd.uniform(-470,-230),5,4,P(C('#FFD0DA',90)))
    if k=='maracuya':
        rnd=random.Random(12)
        for i in range(45): ell(c,rnd.uniform(-150,150),rnd.uniform(-450,-230),4,4,P(C('#F2D8EA',110)))
    if k=='tomate':
        rnd=random.Random(2)
        for i in range(12): ell(c,rnd.uniform(-140,140),rnd.uniform(-420,-260),5,3,P(C('#FFD0C0',70)))
    if k in('naranja','naranjo','toronja'):
        rnd=random.Random(11)
        for i in range(40): ell(c,rnd.uniform(-160,160),rnd.uniform(-470,-220),4,4,P(C(D['g'][2],70)))
    if k=='banano':
        for xx in(-70,10,90): c.drawPath(path2([(xx*.5,-620),(xx*1.15,-380),(xx*.9,-110)]),P(C('#C99A0A',110),sw=6))
    if k=='limon':
        rnd=random.Random(8)
        for i in range(40): ell(c,rnd.uniform(-160,160),rnd.uniform(-560,-200),4,3,P(C('#D59E08',110)))
    ell(c,-78,-455 if k!='kike' else -400,20,46,P(C('#FFFFFF',120),blur=7))
    if k in('limon','coco'):
        jc=('#1E1E2E','#34344A') if k=='limon' else ('#111111','#2A2A2A')
        c.drawRect(R(-200,-245,400,200),P(None,sh=lin(-160,0,160,0,[jc[1],jc[0]])))
        c.drawPath(poly([(-62,-250),(62,-250),(0,-120)]),P('#FFFFFF'))
        c.drawPath(poly([(-62,-250),(-110,-250),(-14,-100),(0,-120)]),P('#4A4A66')); c.drawPath(poly([(62,-250),(110,-250),(14,-100),(0,-120)]),P('#4A4A66'))
        c.drawLine(-200,-247,200,-247,P(OUT,sw=6))
    if k=='sandia':
        c.drawRect(R(-200,-215,400,200),P(None,sh=lin(0,-215,0,-100,['#FF3B55','#B80F2C'])))
        for i in range(7):
            for j in range(3): ell(c,-165+i*55+(27 if j%2 else 0),-185+j*38,5,9,P('#2A0A0E'))
        c.drawLine(-200,-217,200,-217,P('#F7F7E8',sw=10))
    if k=='kike':
        c.drawRect(R(-200,-205,400,200),P('#3C78B8')); c.drawLine(-200,-206,200,-206,P(OUT,sw=6)); c.drawLine(-110,-260,90,-100,P('#6B4520',sw=18))
    if k=='aguacate':
        c.drawRect(R(-200,-240,400,200),P('#3A2B57')); c.drawPath(poly([(-40,-242),(40,-242),(0,-170)]),P('#FFFFFF')); c.drawLine(-200,-242,200,-242,P(OUT,sw=6))
    if k=='peral':
        c.drawRect(R(-200,-215,400,200),P('#8A5A32')); c.drawPath(poly([(-50,-217),(50,-217),(0,-130)]),P('#F2E3C0')); c.drawLine(-200,-217,200,-217,P(OUT,sw=6))
    if k=='mora':
        c.drawRect(R(-200,-212,400,200),P(None,sh=lin(0,-212,0,-20,['#FFD24A','#E8961A'])))
        for i in range(6):
            x=-150+i*60; y=-170+(i%2)*50; ell(c,x,y,9,7,P(C('#FFFFFF',200))); c.drawLine(x+8,y,x+8,y-28,P(C('#FFFFFF',200),sw=4))
        c.drawLine(-200,-213,200,-213,P('#E8343A',sw=12))
    if k=='tomate':
        c.drawRect(R(-200,-215,400,200),P('#2F6E8F'))
        c.drawPath(poly([(-60,-150),(-30,-185),(0,-130),(30,-185),(60,-150)],False),P('#FFD23C',sw=8)); c.drawLine(-200,-216,200,-216,P(OUT,sw=6))
    if k=='granada' and 'calle' in variant:   # Gianna joven, cuando cantaba en la calle (Cap. 5)
        c.drawRect(R(-200,-222,400,210),P(None,sh=lin(0,-222,0,-20,['#7FB8D8','#3F7EA6'])))
        for i in range(5): c.drawLine(-200,-200+i*40,200,-200+i*40,P(C('#FFFFFF',60),sw=6))
        fo(c,skia.Path().addRect(R(60,-150,60,50)),'#E8B04A',4)
        c.drawLine(-200,-223,200,-223,P(OUT,sw=6))
    elif k=='granada':
        c.drawRect(R(-200,-222,400,210),P(None,sh=lin(-160,-222,160,-20,['#FFF0A0','#F2BE3A','#C98A10'])))
        rnd=random.Random(4)
        for i in range(30): ell(c,rnd.uniform(-180,180),rnd.uniform(-210,-30),5,5,P(C('#FFFFFF',rnd.randint(120,230))))
        c.drawLine(-200,-223,200,-223,P('#FFFFFF',sw=8))
    if k=='maracuya':
        c.drawRect(R(-200,-245,400,230),P(None,sh=lin(-160,0,160,0,['#3A1A44','#1A0820'])))
        c.drawPath(poly([(-56,-250),(56,-250),(0,-120)]),P('#F7E9C0'))
        c.drawPath(poly([(-56,-250),(-104,-250),(-14,-100),(0,-120)]),P('#5A2A66')); c.drawPath(poly([(56,-250),(104,-250),(14,-100),(0,-120)]),P('#5A2A66'))
        c.drawLine(-200,-247,200,-247,P(OUT,sw=6))
    if k=='naranja':
        c.drawRect(R(-200,-212,400,200),P(None,sh=lin(0,-212,0,-20,['#3FC4A0','#1F8A6E'])))
        for i in range(6):
            x=-150+i*60; y=-160+(i%2)*46
            for a in range(5): ell(c,x+9*cos(a*1.257),y+9*sin(a*1.257),7,7,P(C('#FFFFFF',220)))
            ell(c,x,y,4,4,P('#FFE36B'))
        c.drawLine(-200,-213,200,-213,P('#FFFFFF',sw=12))
    if k=='banano':
        c.drawRect(R(-200,-250,400,240),P('#F4EEDC'))
        for sd in(-1,1): c.drawPath(poly([(sd*200,-250),(sd*62,-250),(sd*70,-10),(sd*200,-10)]),P('#7A4A22'))
        for y in(-200,-150): ell(c,0,y,7,7,P('#8A6A4A'))
        c.drawLine(-200,-252,200,-252,P(OUT,sw=6))
    if k=='toronja':
        c.drawRect(R(-210,-232,420,230),P(None,sh=lin(0,-232,0,-10,['#4A1A4A','#1E0A22'])))
        for i in range(9): c.drawPath(path2([(-200+i*50,-232),(-175+i*50,-205),(-150+i*50,-232)]),P(C('#000000',200),sw=6))
        c.drawLine(-210,-234,210,-234,P(OUT,sw=6))
    if k=='naranjo':
        c.drawRect(R(-200,-225,400,220),P('#F4F0E2'))
        for x in(-110,-55,55,110): c.drawLine(x,-225,x,-10,P(C('#C8C0A8',200),sw=5))
        for y in(-190,-140,-90): ell(c,0,y,7,7,P('#8A7A5A'))
        c.drawRect(R(-200,-40,400,34),P('#5A3A1C')); fo(c,skia.Path().addRoundRect(R(-26,-44,52,42),6,6),'#D8A830',4)
        c.drawLine(-200,-227,200,-227,P(OUT,sw=6))
    c.restore()
    c.drawPath(body,P(OUT,sw=8))
    if k=='perla' and 'vestido' in variant:
        dirty='mojado' in variant
        w1,w2=('#FFFFFF','#D9CFEA') if not dirty else ('#D9D6E6','#9C97B8')
        q=skia.Path(); q.moveTo(-158,-215); q.quadTo(0,-170,158,-215); q.cubicTo(190,-130,225,-60,240,-8)
        n=8
        for i in range(n):
            xa=240-480*(i+1)/n; q.quadTo(xa+30,14,xa,-8)
        q.cubicTo(-225,-60,-190,-130,-158,-215); q.close()
        fo(c,q,P(None,sh=lin(0,-215,0,0,[w1,w2])),8)
        for i in(-2,-1,0,1,2):
            q2=skia.Path(); q2.moveTo(i*45,-178); q2.quadTo(i*62,-90,i*88,-16); c.drawPath(q2,P(C('#A99BC8',150),sw=4))
        for i in range(9):
            xx=-150+i*37.5; yy=-205+26*(1-(xx/158)**2); ell(c,xx,yy,9,9,P('#FFFFFF')); c.drawCircle(xx,yy,9,P(C('#A99BC8'),sw=3))
        if dirty:
            for a,b,r in((-120,-30,26),(40,-24,34),(150,-40,20),(-30,-60,14)): ell(c,a,b,r,r*.5,P(C('#6B4A2C',150)))
    elif k=='perla' and 'gala' in variant:
        # disfraz de inversionista (Cap. 4): vestido morado con brillos dorados
        c.save(); c.clipPath(body,True); c.drawRect(R(-200,-215,400,205),P(None,sh=lin(0,-215,0,-10,['#8E44C0','#4A1A72'])))
        for i in range(8):
            for j in range(3): ell(c,-160+i*46+(23 if j%2 else 0),-185+j*36,4,4,P('#FFD23C'))
        c.restore(); c.drawLine(-166,-213,166,-213,P('#FFD23C',sw=10)); c.drawPath(body,P(OUT,sw=8))
    elif k=='perla':
        c.save(); c.clipPath(body,True); c.drawRect(R(-200,-210,400,200),P('#F28BB0'))
        for i in range(8):
            for j in range(3): ell(c,-160+i*46+(23 if j%2 else 0),-185+j*36,7,7,P('#FFFFFF'))
        c.restore(); c.drawLine(-166,-208,166,-208,P('#FFFFFF',sw=10)); c.drawPath(body,P(OUT,sw=8))
    if k in('perla','peral'):
        c.drawLine(0,-556,8,-604,P(OUT,sw=20)); c.drawLine(0,-556,8,-604,P('#7A5228',sw=11))
        if k=='perla':
            q=skia.Path(); q.moveTo(6,-580); q.cubicTo(40,-650,120,-640,140,-590); q.cubicTo(100,-560,50,-560,6,-580); fo(c,q,P(None,sh=lin(10,-600,140,-600,['#5DB13A','#A4DE5A'])),6); c.drawLine(20,-582,110,-600,P('#3E8A28',sw=4))
            if 'tiara' in variant:
                q=poly([(-84,-492),(-74,-546),(-44,-518),(0,-572),(44,-518),(74,-546),(84,-492)]); fo(c,q,P(None,sh=lin(0,-570,0,-490,['#FFF6C8','#F2BE3A'])),6)
                for a,b in((0,-536),(-48,-508),(48,-508)): ell(c,a,b,9,9,P('#FF5C8A')); ell(c,a-3,b-3,3,3,P('#FFFFFF'))
            else:
                for a in range(5): ell(c,-70+16*cos(a*1.257),-505+16*sin(a*1.257),13,13,P('#FF86AE'))
                ell(c,-70,-505,10,10,P('#FFE36B'))
    if k=='limon':
        q=smooth([(0,-598),(70,-575),(128,-510),(142,-452),(92,-498),(20,-518),(-60,-500),(-140,-448),(-132,-520),(-70,-580)]); fo(c,q,P(None,sh=lin(0,-600,0,-450,['#3A3448','#0F0C14'])),6)
        c.drawPath(path2([(-70,-560),(-10,-590),(60,-556)]),P(C('#8E86B0',160),sw=7))
        fo(c,poly([(-46,-262),(0,-240),(46,-262),(46,-214),(0,-236),(-46,-214)]),'#B3122A',5); ell(c,0,-238,11,11,P('#7A0A1C'))
        ell(c,105,-212,15,15,P('#FFFFFF')); ell(c,105,-212,6,6,P('#F5C400'))
    if k=='sandia':
        q=oval(0,-505,225,42); fo(c,q,P(None,sh=lin(0,-545,0,-465,['#E8203F','#8E0B22'])),7)
        q=smooth([(-105,-510),(-95,-590),(-40,-622),(40,-622),(95,-590),(105,-510),(0,-496)]); fo(c,q,P(None,sh=lin(0,-620,0,-500,['#FF4A63','#B80F2C'])),7)
        c.drawLine(-102,-528,102,-528,P('#1C0A0E',sw=20))
        for sd in(-1,1): ell(c,sd*178,-300,14,14,P('#F5C542')); ell(c,sd*178,-276,9,14,P('#F5C542'))
    if k=='kike':
        q=smooth([(-125,-402),(-110,-462),(0,-492),(110,-462),(125,-402),(0,-418)]); fo(c,q,P(None,sh=lin(0,-490,0,-400,['#5E9CD6','#2F66A3'])),7)
        q=smooth([(-130,-404),(0,-424),(130,-404),(150,-384),(0,-396),(-150,-384)]); fo(c,q,'#234F80',6)
        ell(c,0,-446,24,24,P('#8CC63F')); ell(c,0,-446,10,10,P('#F7F9D8'))
        for a in range(8): ell(c,16*cos(a*pi/4),-446+16*sin(a*pi/4),2.5,2.5,P('#1C1C1C'))
        fo(c,skia.Path().addRoundRect(R(62,-150,100,74),12,12),'#A9713A',6); c.drawLine(62,-122,162,-122,P(OUT,sw=5))
    if k=='peral':
        q=oval(0,-500,170,30); fo(c,q,'#D8B46A',7); q=smooth([(-84,-506),(-72,-585),(0,-604),(72,-585),(84,-506),(0,-496)]); fo(c,q,'#E6C680',7); c.drawLine(-82,-520,82,-520,P('#7A3A1C',sw=16))
    if k=='coco':
        for a in(-30,-10,10,30): c.drawLine(a,-474,a*1.6,-520,P('#3F2413',sw=9))
    if k=='mora':
        c.drawLine(0,-466,4,-512,P(OUT,sw=16)); c.drawLine(0,-466,4,-512,P('#5A8A2A',sw=8))
        for a in range(5):
            an=-pi/2+(a-2)*.62; q=smooth([(0,-462),(70*cos(an-.25),-462+44*sin(an-.25)),(96*cos(an),-462+60*sin(an)),(70*cos(an+.25),-462+44*sin(an+.25))]); fo(c,q,'#6CB83A',5)
        if 'pañuelo' not in variant:
            for a in range(5): ell(c,-92+15*cos(a*1.257),-430+15*sin(a*1.257),12,12,P('#FF5C5C'))
            ell(c,-92,-430,9,9,P('#FFE36B'))
    if k=='tomate':
        c.drawLine(0,-430,6,-478,P(OUT,sw=16)); c.drawLine(0,-430,6,-478,P('#3E8A28',sw=8))
        for a in range(6):
            an=a*pi/3+.3; fo(c,smooth([(0,-432),(60*cos(an-.3),-432+26*sin(an-.3)),(92*cos(an),-432+34*sin(an)),(60*cos(an+.3),-432+26*sin(an+.3))]),'#4FA83A',5)
    if k=='granada' and 'calle' in variant:
        c.save(); c.translate(0,-468); fo(c,oval(0,0,150,30),'#E8343A',5); c.restore()   # pañoleta roja en vez de corona
    elif k=='granada':
        q=poly([(-58,-470),(-62,-540),(-36,-512),(-18,-556),(0,-520),(18,-556),(36,-512),(62,-540),(58,-470)]); fo(c,q,P(None,sh=lin(0,-556,0,-470,['#FFE9A0','#E0A82A'])),6)
        for a,b in((0,-500),(-36,-492),(36,-492)): ell(c,a,b,8,8,P('#FF3B8A'))
        for sd in(-1,1): c.drawCircle(sd*178,-300,22,P('#FFD23C',sw=7))
    if k=='maracuya':
        c.save(); c.translate(-20,-450); c.rotate(-10)
        fo(c,oval(0,0,120,22),'#15100F',6); fo(c,skia.Path().addRoundRect(R(-72,-96,144,100),26,26),'#15100F',6); c.drawRect(R(-72,-30,144,20),P('#FFD23C')); c.restore()
    if k in('naranja','naranjo'):
        top=D['b'][0][1]
        c.drawLine(0,top+8,4,top-34,P(OUT,sw=16)); c.drawLine(0,top+8,4,top-34,P('#5A8A2A',sw=8))
        if k=='naranja':
            q=skia.Path(); q.moveTo(4,top-22); q.cubicTo(40,top-80,110,top-74,128,top-30); q.cubicTo(90,top-6,44,top-4,4,top-22); fo(c,q,P(None,sh=lin(10,top-40,128,top-40,['#3E9A2A','#8CD050'])),6)
    if k=='naranja' and 'sinflor' not in variant:
        for a in range(5): ell(c,-96+15*cos(a*1.257),-432+15*sin(a*1.257),13,13,P('#FFFFFF'))
        ell(c,-96,-432,9,9,P('#FFD23C'))
    if k=='banano':
        fo(c,skia.Path().addRoundRect(R(22,-690,34,52),10,10),'#6A4A1E',5)
        q=skia.Path(); q.moveTo(-150,-262); q.quadTo(0,-222,150,-262); q.lineTo(120,-232); q.quadTo(0,-200,-120,-232); q.close(); fo(c,q,'#D8302A',5)
        fo(c,poly([(60,-238),(110,-180),(70,-176)]),'#D8302A',5)
    if k=='toronja':
        c.save(); c.translate(30,-470); c.rotate(12)
        fo(c,oval(0,0,110,20),'#1A0A14',5); fo(c,skia.Path().addRoundRect(R(-60,-60,120,64),18,18),'#1A0A14',5)
        c.drawPath(path2([(40,-50),(110,-130),(150,-110)]),P('#8A2A8A',sw=12)); c.drawPath(path2([(40,-50),(110,-130),(150,-110)]),P(C('#D88AD8',160),sw=4))
        c.drawRect(R(-60,-22,120,14),P('#8A2A8A')); c.restore()
        for i in range(13):
            a=-84+i*14; yy=-222+18*(1-(a/86)**2)
            ell(c,a,yy,9,9,P('#FFFFFF')); c.drawCircle(a,yy,9,P(C('#B9A9CF'),sw=2.5))
    if k=='naranjo':
        c.save(); c.translate(0,-462)
        fo(c,oval(0,0,200,34),'#8A5A2A',7); q=smooth([(-96,-8),(-90,-90),(-40,-118),(0,-100),(40,-118),(90,-90),(96,-8),(0,4)]); fo(c,q,'#A8703A',7)
        c.drawLine(-94,-24,94,-24,P('#4A2A12',sw=16)); c.restore()
    face(c,D,emo,mouth,bl,look,t)
    if k=='naranjo':
        yy=D['fy']+74*D['es']
        for sd in(-1,1):
            q=skia.Path(); q.moveTo(0,yy-10); q.cubicTo(sd*34,yy-34,sd*80,yy-16,sd*90,yy+18); q.cubicTo(sd*60,yy+16,sd*26,yy+14,0,yy+4); q.close(); c.drawPath(q,P('#EDE8DC')); c.drawPath(q,P(OUT,sw=4))
    if k=='toronja' and 'lentes' in variant:
        yy=D['fy']
        for sd in(-1,1): c.drawCircle(sd*54,yy,46,P('#1A0A14',sw=6))
        c.drawLine(-8,yy,8,yy,P('#1A0A14',sw=6))
    if k in('limon','peral'):
        yy=D['fy']+72*D['es']; col='#15100F' if k=='limon' else '#F3EFE4'
        for sd in(-1,1):
            q=skia.Path(); q.moveTo(0,yy-8)
            if k=='limon': q.cubicTo(sd*26,yy-22,sd*50,yy+10,sd*76,yy-24); q.cubicTo(sd*56,yy+22,sd*22,yy+14,0,yy+2)
            else: q.cubicTo(sd*30,yy-30,sd*70,yy-6,sd*78,yy+22); q.cubicTo(sd*50,yy+24,sd*22,yy+20,0,yy+4)
            q.close(); c.drawPath(q,P(col)); c.drawPath(q,P(OUT,sw=4))
    if k=='coco':
        yy=D['fy']
        for sd in(-1,1): fo(c,skia.Path().addRoundRect(R(sd*58-46,yy-32,92,62),18,18),'#0A0A0A',5); c.drawLine(sd*58-24,yy-14,sd*58-4,yy-20,P(C('#FFFFFF',160),sw=6))
        c.drawLine(-14,yy-10,14,yy-10,P('#0A0A0A',sw=12))
    if k=='maracuya':
        yy=D['fy']+76*D['es']
        for sd in(-1,1):
            q=skia.Path(); q.moveTo(0,yy-4); q.cubicTo(sd*30,yy-18,sd*60,yy-4,sd*70,yy-26); q.cubicTo(sd*60,yy+8,sd*26,yy+6,0,yy+4); q.close(); c.drawPath(q,P('#120610'))
        c.drawPath(poly([(-8,-246),(8,-246),(14,-150),(0,-128),(-14,-150)]),P('#FFD23C')); c.drawLine(-8,-246,8,-246,P(OUT,sw=4))
    if k=='tomate' and 'audif' in variant:
        c.drawPath(path2([(-176,-330),(0,-560),(176,-330)]),P(OUT,sw=26)); c.drawPath(path2([(-176,-330),(0,-560),(176,-330)]),P('#3A3A4A',sw=16))
        for sd in(-1,1): fo(c,skia.Path().addRoundRect(R(sd*176-30,-380,60,100),24,24),'#2A2A34',6); ell(c,sd*176,-330,14,30,P('#2FC0C0'))
    if k=='aguacate':
        yy=D['fy']
        for sd in(-1,1): c.drawCircle(sd*48,yy,46,P('#E5B84A',sw=7))
        c.drawLine(-4,yy,4,yy,P('#E5B84A',sw=7))
    if k=='perla' and 'perlas' in variant:
        for i in range(11):
            a=-70+i*14; yy=D['fy']+128+22*(1-(a/75)**2)
            ell(c,a,yy,10,10,P('#FFFFFF')); c.drawCircle(a,yy,10,P('#B9A9CF',sw=2.5))
    hc={'limon':'#FFFFFF','coco':None,'maracuya':'#FFFFFF'}.get(k)
    sl={'naranjo':'#F4F0E2','banano':'#F4EEDC','toronja':'#2E0E30','limon':'#2A2A3C','coco':'#1A1A1A','kike':'#3C78B8','aguacate':'#3A2B57','peral':'#8A5A32','tomate':'#2F6E8F','maracuya':'#2A1030'}.get(k,D['limb'])
    limb(c,-sx,sy,hl[0],hl[1],sl,bend=24,handcol=hc or D['limb']); limb(c,sx,sy,hr[0],hr[1],sl,bend=-24,handcol=hc or D['limb'])
    if k=='sandia':
        for h in(hl,hr): ell(c,h[0],h[1],22,22,P('#D3122E'))
    if front: front(c,hl,hr)
    c.restore()
