# Portada Cap. 5 (1080x1920, todo el texto entre y=260 y y=1660)
from scenes import *
sf_=skia.Surface(W,H);c=sf_.getCanvas();t=2.0
c.save();cam(c,540,1000,1.0);room_bg(c,0);c.restore()
c.drawRect(R(0,0,W,H),P(C('#140818',120)))
rnd=random.Random(5)
for i in range(12): letter_env(c,rnd.uniform(60,1020),rnd.uniform(800,1700),.8,rnd.uniform(-35,35),1)
char(c,'limon',870,1390,1.0,'evil',0,t,(-.8,0))
char(c,'kike',205,1395,.98,'sad',0,t,(.8,0),hands=((-180,-150),(200,-320)),front=lambda c,hl,hr:letter_env(c,hr[0],hr[1]-30,.6,10,1))
char(c,'perla',545,1440,1.12,'cry',0,t,(-.3,-.1),variant=GALA,hands=((-100,-190),(100,-190)),front=lambda c,hl,hr:letter_env(c,0,hl[1]-20,.75,-4,1))
vig(c,160,'#05020A')
bigtitle(c,425,k=.86);fo(c,skia.Path().addRoundRect(R(130,608,820,90),45,45),'#D3122E',8,C('#FFE9A8'));text(c,'CAPÍTULO 5: EL SECRETO DE KIKE',540,674,'title',56,maxw=770)
text(c,'¡SU MEJOR AMIGO',540,1518,'title',100,'#FFFFFF','#1A0614',32,maxw=980);text(c,'LE OCULTABA TODO!',540,1625,'title',104,'#FFD23C','#1A0614',34,maxw=980)
sf_.makeImageSnapshot().save('portada.png',skia.kPNG)
