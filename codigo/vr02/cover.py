# Portada La Voz Robada Cap. 2 (1080x1920, todo el texto entre y=260 y y=1660)
from scenes import *
sf_=skia.Surface(W,H);c=sf_.getCanvas();t=2.0
c.save();cam(c,760,1000,1.0);office_bg(c,1);machine(c,900,1250,1.0,t,1);c.restore()
c.drawRect(R(0,0,W,H),P(C('#140818',110)))
glow(c,540,1000,700,60,'#5AFF8A')
char(c,'maracuya',840,1390,.9,'evil',0,t,(-.8,0),hands=((-200,-150),(240,-300)),front=lambda c,hl,hr:flashlight(c,hr[0],hr[1]-20,1.3,-20))
char(c,'tomate',230,1390,.88,'shock',0,t,(.8,0),variant='audif')
ell(c,540,1100,330,330,P(C('#FFD0F0',60),blur=50))
char(c,'mora',540,1450,1.2,'shock',0,t,(0,.1),hands=((-200,-120),(200,-120)),front=lambda c,hl,hr:notebook(c,0,hr[1]-20,1.0,0))
vig(c,160,'#05020A')
bigt(c,425,.86);fo(c,skia.Path().addRoundRect(R(130,608,820,90),45,45),'#6A2C9A',8,C('#FFE9A8'));text(c,'CAPÍTULO 2: EL CUADERNO',540,674,'title',60,maxw=770)
text(c,'¡LA MÁQUINA QUE',540,1518,'title',100,'#FFFFFF','#1A0614',30,maxw=980);text(c,'ROBA VOCES!',540,1630,'title',116,'#FFD23C','#1A0614',34,maxw=980)
sf_.makeImageSnapshot().save('portada.png',skia.kPNG)
