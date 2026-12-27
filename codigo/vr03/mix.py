# Música y efectos de La Voz Robada Cap. 3 (correr en la carpeta de trabajo con T.json y v/)
from mixlib import *
from story import SING
def melody(a,b,g=.13):
    # melodía de "Luna de mercado" en piano (sintetizada, original)
    ns=[69,72,74,76,74,72,69,67,69,72,76,79,77,76,74,72]; t=a;i=0
    while t<b-.2: add(mus,piano(ns[i%len(ns)]+12,1.3),t,g); t+=.4;i+=1
sec(0,s('h2'),[Dm,E],.42,0,1.1,1,1)
sec(s('h2'),s('t1'),[Am,F,G,E],.5,1,.85)
sec(s('t1'),s('r1'),[Dm,Bb,E],.36,1,1.3)
sec(s('r1'),s('r4'),[Am,F,Dm,E],.55,1,.7)
sec(s('r4'),s('r5'),[C_,G,Am,F],.45,1,.75)
sec(s('r5'),s('r7'),[Am,F,G,E],.55,1,.7)
sec(s('r7'),s('a1'),[C_,G,Am,F],.45,1,.8)
sec(s('a1'),s('a3'),[C_,G,Am,F],.42,1,.6)
sec(s('a3'),s('a5'),[Dm,E],.42,0,.9,1,1)
sec(s('a5'),s('a6'),[Am,F,G,E],.5,1,.5)
sec(s('a6'),s('a7'),[Am,F,C_,G],.4,0,.7); melody(s('a6'),s('a7'))
sec(s('a7'),s('b2'),[C_,G,Am,F],.42,1,.95)
sec(s('b2'),s('b3'),[Dm,E],.42,0,1.0,1,1)
sec(s('b3'),s('c1'),[Am,F,G,E],.55,1,.7)
sec(s('c1'),s('c4'),[Am,F,Dm,E],.45,1,.85,1,1)
sec(s('c4'),s('e1'),[Dm,Bb,E],.4,1,1.1,1,1)
sec(s('e1'),TOT,[Dm,Bb,E,E],.42,1,1.0,1,1)
sting(.15,(45,57,60,64,68),1.2,.45); slam(.05,.45)
whoosh(s('h2')); amb(s('h2'),s('t1'),.05,500,5000)
whoosh(s('t1')); sting(s('t1'),(45,57,60,64,69),1.6,.5)
amb(s('r1'),s('a1'),.03,200,2000)
creak(s('r3'),1.0,.15); steps(s('r3')+.2,4,.3,.2)
whoosh(s('r4')); for_=[bell(s('r4')+.3+i*.2,84+i*4,.05) for i in range(4)]
sting(s('r5')+1.5,(44,51,56,59),1.0,.3)
whoosh(s('r7'),.5); [bell(s('r7')+.2+i*.15,88+i*3,.06) for i in range(6)]
[bell(s('r8')+1.0+i*.15,84+i*4,.05) for i in range(4)]
amb(s('a1'),s('a3'),.06,400,4000)
dun(s('a3')+2.5)
steps(s('a5')-.6,5,.3,.25)
add(fx,filt(noise(4),[300,4000],'band')*np.minimum(1,tt(4)/1.0)*np.minimum(1,(4-tt(4))/1.5),s('a7')+2.0,.35)   # aplausos
for i in range(30): add(fx,filt(noise(.03),[800,5000],'band')*np.exp(-tt(.03)*80),s('a7')+2.0+rng.random()*3.5,.25)
gasp(s('a8')+.2,.2)
add(fx,filt(noise(.08),[100,800],'band')*np.exp(-tt(.08)*30),s('a9')+.6,.6)
sting(s('a9')+.62,(48,55,60,64,67),1.4,.5); [bell(s('a9')+.7+i*.12,84+(i*4)%12,.07) for i in range(10)]
add(fx,filt(noise(3),[300,4000],'band')*np.minimum(1,tt(3)/.3)*np.minimum(1,(3-tt(3))/1.2),s('a9')+.7,.3)
sting(s('b2')+2.0,(44,51,56,59),1.0,.35)
steps(s('b3'),8,.3,.2); amb(s('b3'),s('c1'),.03,200,2000)
creak(s('c1')+.3,1.0,.15); for_=[bell(s('c1')+2.5+i*.25,72+(i*5)%12,.03) for i in range(8)]
whoosh(s('c3')); dun(s('c3')+.3)
sting(s('c4')+2.4,(44,50,56,59,62),1.6,.5)
sting(s('e1')+1.0,(45,57,60,64,69),1.6,.45)
finish(echo=SING)
