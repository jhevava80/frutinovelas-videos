# Música y efectos de La Voz Robada Cap. 7 (correr en la carpeta de trabajo con T.json y v/)
from mixlib import *
from story import SING
def melody(a,b,g=.13,up=12):
    # melodía de "Corazón de mora" en piano (sintetizada, original; la misma del Cap. 1)
    ns=[64,67,69,67,64,62,60,62,64,67,72,71,69,67]; t=a;i=0
    while t<b-.2: add(mus,piano(ns[i%len(ns)]+up,1.2),t,g); t+=.42;i+=1
def claps(t0,n=20,d=3,g=.13):
    for i in range(n): add(fx,filt(noise(.04),[1500,6000],'band')*np.exp(-tt(.04)*70),t0+rng.random()*d,g)
sec(0,s('h2'),[Am,F,Dm,E],.5,0,.9)                       # confesión
sec(s('h2'),s('t1'),[Dm,Bb,E],.42,1,1.0,1,1)
sec(s('t1'),s('g1'),[Dm,Bb,E],.36,1,1.3)
sec(s('g1'),s('g3'),[Am,F,Dm,E],.5,1,.8)
sec(s('g3'),s('g4'),[Dm,E],.4,0,1.0,1,1)
sec(s('g4'),s('p1'),[F,G,C_,Am],.45,1,.85)
sec(s('p1'),s('v1'),[Am,F,G,E],.4,1,.95)
sec(s('v1'),s('p4'),[C_,Am,F,G],.42,0,.5); melody(s('v1'),s('p4'),.11)
sec(s('p4'),s('p7'),[Dm,Bb,E],.42,1,1.0,1,1)
sec(s('p7'),s('p9'),[Dm,E],.4,0,1.0,1,1)                  # la grabación de Maracuyá
sec(s('p9'),s('p12'),[Am,F,G,E],.36,1,1.1,1,1)            # abucheos y huida
sec(s('p12'),s('p14'),[F,G,C_,C_],.45,1,.8)               # registro anulado
sec(s('p14'),s('w1'),[C_,G,Am,F],.32,1,.75)               # castigo (más ligero)
sec(s('w1'),s('w4'),[C_,G,F,G],.42,1,.9)                  # ganadora
sec(s('w4'),s('s1'),[F,G,C_,Am],.45,1,.8)
sec(s('s1'),s('l1'),[C_,Am,F,G],.42,0,.6); melody(s('s1'),s('l1'),.15)
sec(s('l1'),s('e1'),[F,C_,G,Am],.55,1,.7)                 # amor
sec(s('e1'),TOT,[C_,G,F,C_],.45,1,.9)
sting(.15,(45,57,60,64,68),1.2,.4)
whoosh(s('h2')); sting(s('h2')+2.8,(44,51,56,59),1.0,.35)
whoosh(s('t1')); sting(s('t1'),(45,57,60,64,69),1.6,.5)
sting(s('g1')+2.2,(44,50,56,59,62),1.2,.35)
gasp(s('g1')+3.6,.25)
dun(s('g3')+.3)
sting(s('g4')+2.8,(48,55,60,64,67),1.4,.35)
slam(s('p2')+3.0,.4)                                       # botón PLAY
add(fx,filt(noise(1.2),[2000,7000],'band')*.3,s('v1')-.3,.15)   # siseo de cinta
sting(s('p4')+2.4,(45,57,60,64,69),1.2,.35)
dun(s('p5')+.3)
add(fx,filt(noise(5),[2000,7000],'band')*.25,s('p7')-.2,.12)
sting(s('p8')+.2,(44,50,56,59,62),1.6,.55)
for i in range(18): add(fx,filt(noise(.3),[250,1500],'band')*np.exp(-tt(.3)*5),s('p9')+.2+rng.random()*3,.1)   # abucheos
whoosh(s('p10')+1.5)
steps(s('p11')+.2,8,.22,.3); slam(s('p11')+2.6,.8); add(fx,hit(),s('p11')+2.6,.4)   # tropezón
sting(s('p12')+.3,(45,57,60,64,68),1.2,.35)
slam(s('p13')+.8,.7); sting(s('p13')+.8,(48,55,60,64,67,72),1.4,.4)    # sello ANULADO
whoosh(s('p14'))
for i in range(4): add(fx,filt(noise(.35),[800,4000],'band')*np.exp(-tt(.35)*6),s('p14')+.6+i*.55,.1)  # escoba
dun(s('p15')+.3)
sting(s('w1')+2.0,(48,55,60,64,67,72),1.8,.5); claps(s('w1')+2.0,40,4)
claps(s('w2'),30,4)
sting(s('w3')+.2,(48,55,60,64,67),1.4,.3)
claps(s('w4')+1,20,3)
claps(s('s2')+1.6,50,3.5,.14)
whoosh(s('l1'))
sting(s('l3')+3.0,(48,55,60,64,67,72),1.8,.35)
sting(s('e1')+.2,(48,55,60,64,67,72),2.0,.5)
finish(SING)
