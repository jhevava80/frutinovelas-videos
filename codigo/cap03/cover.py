# Portada Cap. 3 (1080x1920, todo el texto entre y=260 y y=1660)
from scenes import *
sf_=skia.Surface(W,H);c=sf_.getCanvas();t=2.0
ground(c);c.save();cam(c,540,1000,1.0);town_bg(c,0);c.restore()
for x,y,r in((150,880,-6),(930,860,5)): poster(c,x,y,.8,r,t)
c.drawRect(R(0,0,W,H),P(C('#140818',120)))
char(c,'limon',860,1390,1.0,'evil',0,t,(-.8,0))
char(c,'sandia',215,1395,.98,'angry',0,t,(.8,0),hands=((-180,-150),(200,-300)))
char(c,'perla',545,1440,1.12,'shock',0,t,(0,-.1),variant='',hands=((-210,-330),(210,-330)))
vig(c,160,'#05020A')
bigtitle(c,425,k=.86);fo(c,skia.Path().addRoundRect(R(150,608,780,90),45,45),'#D3122E',8,C('#FFE9A8'));text(c,'CAPÍTULO 3: LA OTRA ESPOSA',540,674,'title',58,maxw=730)
text(c,'¡SE UNIÓ A LA',540,1518,'title',100,'#FFFFFF','#1A0614',32,maxw=980);text(c,'OTRA ESPOSA!',540,1625,'title',112,'#FFD23C','#1A0614',34,maxw=980)
sf_.makeImageSnapshot().save('portada.png',skia.kPNG)
