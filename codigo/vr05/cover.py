# Portada La Voz Robada Cap. 5 (1080x1920, todo el texto entre y=260 y y=1660)
from scenes import *
sf_=skia.Surface(W,H);c=sf_.getCanvas();t=2.0
c.save();cam(c,540,1000,1.0);dressroom(c);c.restore()
c.drawRect(R(0,0,W,H),P(C('#140818',120)))
glow(c,540,1050,700,70,'#FFD23C')
cage(c,330,860,750,1500,.55)
char(c,'tomate',870,1400,.82,'shock',0,t,(-.8,0),variant='audif')
char(c,'mora',210,1400,.82,'shock',0,t,(.8,0),front=MASK)
char(c,'granada',540,1450,1.15,'cry',0,t,(0,.2),hands=((-120,-330),(120,-330)))
vig(c,160,'#05020A')
bigt(c,425,.86);fo(c,skia.Path().addRoundRect(R(90,608,900,90),45,45),'#6A2C9A',8,C('#FFE9A8'));text(c,'CAPÍTULO 5: EL SECRETO DE GIANNA',540,674,'title',56,maxw=840)
text(c,'¡LA ESTRELLA',540,1518,'title',100,'#FFFFFF','#1A0614',30,maxw=980);text(c,'NO SABE CANTAR!',540,1630,'title',108,'#FFD23C','#1A0614',34,maxw=980)
sf_.makeImageSnapshot().save('portada.png',skia.kPNG)
