# Portada La Naranja Prohibida Cap. 1 (1080x1920, todo el texto entre y=260 y y=1660)
from scenes import *
sf_=skia.Surface(W,H);c=sf_.getCanvas();t=2.0
fill(c,'#3E7A2A'); c.save();cam(c,540,1050,1.0);shore_bg(c,0);c.restore()
c.drawRect(R(0,0,W,H),P(C('#2A0A02',110)))
char(c,'toronja',190,1330,.82,'evil',0,t,(.8,0),variant='lentes')
char(c,'naranjo',890,1330,.82,'angry',0,t,(-.8,0))
ell(c,540,1100,360,330,P(C('#FFD0B0',60),blur=50))
char(c,'naranja',400,1450,1.05,'love',0,t,(1,-.1)); char(c,'banano',690,1450,1.0,'love',0,t,(-1,-.1))
hearts(c,1.3,6,'#FF5C8A',540,1050)
vig(c,160,'#140402')
bigt(c,425,.86); fo(c,skia.Path().addRoundRect(R(150,608,780,90),45,45),'#FF8C1A',8,C('#FFF3C0')); text(c,'CAPÍTULO 1: EL PUENTE',540,674,'title',60,maxw=730)
text(c,'¡AMOR ENTRE',540,1518,'title',110,'#FFFFFF','#1A0614',32,maxw=980); text(c,'FAMILIAS ENEMIGAS!',540,1630,'title',104,'#FFB23C','#1A0614',34,maxw=980)
sf_.makeImageSnapshot().save('portada.png',skia.kPNG)
