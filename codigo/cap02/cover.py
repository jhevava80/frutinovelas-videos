# Portada Cap. 2 (1080x1920, todo el texto entre y=260 y y=1660)
from scenes import *
sf_=skia.Surface(W,H);c=sf_.getCanvas();t=2.0
c.save();cam(c,540,1000,1.05);shed_bg(c,0);boatd(c,540,1080,1.05,hole=1);c.restore();c.drawRect(R(0,0,W,H),P(C('#140818',130)))
char(c,'limon',860,1380,1.0,'evil',0,t,(-.8,0))
char(c,'kike',215,1385,.95,'shock',0,t,(.8,0),hands=((-190,-220),(150,-250)))
char(c,'perla',545,1430,1.12,'shock',0,t,(0,-.1),variant='',hands=((-210,-330),(210,-330)))
vig(c,160,'#05020A')
bigtitle(c,425,k=.86);fo(c,skia.Path().addRoundRect(R(200,608,680,90),45,45),'#D3122E',8,C('#FFE9A8'));text(c,'CAPÍTULO 2: LA CARTA',540,674,'title',61)
text(c,'¡ALGUIEN QUISO',540,1518,'title',96,'#FFFFFF','#1A0614',32,maxw=980);text(c,'HUNDIR A PAPÁ!',540,1625,'title',112,'#FFD23C','#1A0614',34,maxw=980)
sf_.makeImageSnapshot().save('portada.png',skia.kPNG)
