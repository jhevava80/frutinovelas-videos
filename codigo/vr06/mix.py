# Música y efectos de La Voz Robada Cap. 6 (correr en la carpeta de trabajo con T.json y v/)
from mixlib import *
from story import SING
def melody(a,b,g=.13):
    # melodía de "Corazón de mora" en piano (sintetizada, original; la misma del Cap. 1)
    ns=[64,67,69,67,64,62,60,62,64,67,72,71,69,67]; t=a;i=0
    while t<b-.2: add(mus,piano(ns[i%len(ns)]+12,1.2),t,g); t+=.42;i+=1
sec(0,s('h2'),[Dm,E],.42,0,1.1,1,1)
sec(s('h2'),s('t1'),[Am,F,Dm,E],.5,1,.85)
sec(s('t1'),s('f1'),[Dm,Bb,E],.36,1,1.3)
sec(s('f1'),s('f4'),[C_,G,Am,F],.45,1,.8)                 # la gran noche
sec(s('f4'),s('f6'),[Dm,Bb,E],.42,1,1.0,1,1)
sec(s('f6'),s('v1'),[F,G,C_,Am],.42,1,.9)
sec(s('v1'),s('c1'),[C_,Am,F,G],.42,0,.6); melody(s('v1'),s('c1'))
sec(s('c1'),s('c4'),[Dm,E],.4,0,1.0,1,1)                  # micrófono apagado
sec(s('c4'),s('r1'),[Dm,Bb,E],.4,1,1.0,1,1)
sec(s('r1'),s('s1'),[Am,F,G,E],.36,1,1.1,1,1)             # carrera a la consola
sec(s('s1'),s('s2'),[C_,G,Am,F],.5,1,.7)
sec(s('s2'),s('s4'),[C_,Am,F,G],.42,0,.75); melody(s('s2'),s('s4'),.15)
sec(s('s4'),s('m1'),[F,G,C_,C_],.45,1,.8)
sec(s('m1'),s('m4'),[Dm,Bb,E],.4,1,1.1,1,1)
sec(s('m4'),s('m6'),[Am,F,Dm,E],.45,1,.85)
sec(s('m6'),TOT,[Dm,Bb,E,E],.42,1,1.0,1,1)
sting(.15,(45,57,60,64,68),1.2,.45)
whoosh(s('h2')); sting(s('h2')+3.0,(44,51,56,59),1.0,.35)
whoosh(s('t1')); sting(s('t1'),(45,57,60,64,69),1.6,.5)
amb(s('f1'),s('f3'),.05,400,4000)
for i in range(12): add(fx,filt(noise(.04),[1500,6000],'band')*np.exp(-tt(.04)*70),s('f1')+.5+rng.random()*3,.12)   # aplausos
steps(s('f4')+.6,6,.28,.25); dun(s('f4')+3.6)
sting(s('f5')+1.8,(44,50,56,59,62),1.4,.45)
for i in range(14): add(fx,filt(noise(.04),[1500,6000],'band')*np.exp(-tt(.04)*70),s('f6')+3.0+rng.random()*1.5,.12)
creak(s('c1')+2.4,.5,.25); slam(s('c1')+3.0,.6); add(fx,filt(noise(.5),[2000,6000],'band')*np.exp(-tt(.5)*8),s('c1')+3.0,.3)   # zumbido y corte
sting(s('c2')+.3,(44,50,56,59,62),1.2,.4)
dun(s('c3')+.4)
for i in range(16): add(fx,filt(noise(.3),[250,1500],'band')*np.exp(-tt(.3)*5),s('c4')+.4+rng.random()*3.5,.1)   # abucheos
gasp(s('c5'),.2)
whoosh(s('r1')); steps(s('r1')+.3,10,.2,.3)
slam(s('r2')+.2,.4)
sting(s('r3')+2.6,(45,57,60,64,68),1.1,.45)
whoosh(s('r4'))
sting(s('s1')+3.0,(48,55,60,64,67,72),1.6,.4)
for i in range(30): add(fx,filt(noise(.04),[1500,6000],'band')*np.exp(-tt(.04)*70),s('s3')+2.5+rng.random()*3,.13)
whoosh(s('m1')); slam(s('m1')+.2,.6)
sting(s('m2')+.4,(44,50,56,59,62),1.6,.5); slam(s('m2')+.5,.5)
gasp(s('m3'),.2)
sting(s('m5')+.4,(45,57,60,64,68),1.2,.4)
sting(s('m6')+2.0,(44,51,56,59,62),1.8,.55)
sting(s('e1')+1.0,(45,57,60,64,69),1.6,.45)
finish(SING)
