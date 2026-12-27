# Portada La Voz Robada Cap. 3 (1080x1920, todo el texto entre y=260 y y=1660)
from scenes import *
sf_=skia.Surface(W,H);c=sf_.getCanvas();t=2.0
c.save();cam(c,540,1000,1.0);contest_bg(c,0);c.drawRect(R(120,470,840,250),P(C('#3A0A44'),blur=18));spot(c,540,70);c.restore()
c.drawRect(R(0,0,W,H),P(C('#140818',110)))
confetti(c,t,0,50,1)
char(c,'maracuya',850,1390,.9,'evil',0,t,(-.8,0),hands=((-200,-150),(240,-300)))
char(c,'granada',230,1390,.88,'shock',0,t,(.8,0))
ell(c,540,1100,330,330,P(C('#FFD0F0',60),blur=50))
char(c,'mora',540,1450,1.2,'happy',0,t,(0,.1),hands=((-200,-150),(200,-420)),front=MASKMIC)
vig(c,160,'#05020A')
bigt(c,425,.86);fo(c,skia.Path().addRoundRect(R(130,608,820,90),45,45),'#6A2C9A',8,C('#FFE9A8'));text(c,'CAPÍTULO 3: LA AUDICIÓN',540,674,'title',60,maxw=770)
text(c,'¿QUIÉN ES',540,1518,'title',100,'#FFFFFF','#1A0614',30,maxw=980);text(c,'LA ENMASCARADA?',540,1630,'title',108,'#FFD23C','#1A0614',34,maxw=980)
sf_.makeImageSnapshot().save('portada.png',skia.kPNG)
