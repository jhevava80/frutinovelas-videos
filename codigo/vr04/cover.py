# Portada La Voz Robada Cap. 4 (1080x1920, todo el texto entre y=260 y y=1660)
from scenes import *
sf_=skia.Surface(W,H);c=sf_.getCanvas();t=2.0
c.save();cam(c,540,1000,1.0);dressroom(c);c.restore()
c.drawRect(R(0,0,W,H),P(C('#140818',120)))
glow(c,540,1050,700,70,'#FF4A2A')
char(c,'maracuya',860,1390,.9,'evil',0,t,(-.8,0),hands=((-230,-150),(240,-300)),front=lambda c,hl,hr:ajijar(c,hr[0],hr[1]-40,.9,12))
char(c,'tomate',220,1390,.85,'shock',0,t,(.8,0),variant='audif')
char(c,'mora',540,1450,1.2,'cry',0,t,(0,.1),hands=((-120,-330),(120,-330)),front=MASK)
vig(c,160,'#05020A')
bigt(c,425,.86);fo(c,skia.Path().addRoundRect(R(130,608,820,90),45,45),'#6A2C9A',8,C('#FFE9A8'));text(c,'CAPÍTULO 4: LA TRAMPA',540,674,'title',60,maxw=770)
text(c,'¡LE ROBARON',540,1518,'title',100,'#FFFFFF','#1A0614',30,maxw=980);text(c,'LA VOZ!',540,1630,'title',120,'#FF5C3A','#1A0614',34,maxw=980)
sf_.makeImageSnapshot().save('portada.png',skia.kPNG)
