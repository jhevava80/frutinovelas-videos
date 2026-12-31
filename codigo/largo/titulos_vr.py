# Video largo "La Voz Robada | Historia completa": títulos de capítulo (1920x1080, transparentes) y portada 1280x720.
# Uso (carpeta de trabajo con las fuentes): PYTHONPATH=codigo:codigo/vr07 python3 codigo/largo/titulos_vr.py
from scenes import *
CAPS=['La canción','El cuaderno','La audición','La trampa','El secreto de Gianna','La final','El gran final']
def panel(k,s1,s2,x):
    k.save(); k.translate(x,540)
    fo(k,skia.Path().addRoundRect(R(-270,-150,540,300),40,40),C('#1E0A2E',215),8,C('#FFD23C'))
    text(k,s1,0,-30,'title',78,'#FFD23C','#1A0614',16,maxw=480); text(k,s2,0,80,'title',68,'#FFFFFF','#1A0614',14,maxw=480)
    k.restore()
for i,n in enumerate(CAPS,1):
    s=skia.Surface(1920,1080); k=s.getCanvas(); k.clear(0x00000000)
    panel(k,f'CAPÍTULO {i}',n.upper(),328); panel(k,'LA VOZ','ROBADA',1592)
    s.makeImageSnapshot().save(f'titulo{i}.png',skia.kPNG)
# portada horizontal
bg=skia.Surface(W,H); b=bg.getCanvas(); b.save(); cam(b,540,1000,1.0); stage_bg(b,0); b.restore()
s=skia.Surface(1280,720); k=s.getCanvas()
k.drawImageRect(bg.makeImageSnapshot(),skia.Rect(0,280,1080,280+608),skia.Rect(0,0,1280,720),skia.SamplingOptions(skia.FilterMode.kLinear))
k.drawRect(R(0,0,1280,720),P(C('#140818',100)))
t=2.0
char(k,'tomate',170,760,.62,'love',0,t,(.5,0),variant='audif')
char(k,'granada',390,750,.62,'happy',0,t,(.3,0))
char(k,'maracuya',1110,760,.62,'evil',0,t,(-.5,0))
char(k,'mora',820,780,.8,'love',0,t,(-.2,-.2),hands=((-200,-150),(240,-480)),front=lambda c,hl,hr:trophy(c,hr[0],hr[1]-60,.6,t))
k.drawRect(R(0,0,1280,720),P(None,sh=lin(0,0,0,720,[C('#140818',235),C('#140818',120),C('#140818',0)],[0,.5,1])))
k.save(); k.translate(640,0); k.scale(.62,.62); k.translate(-540,0); bigt(k,250,1); k.restore()
fo(k,skia.Path().addRoundRect(R(390,268,500,76),38,38),'#6A2C9A',7,C('#FFE9A8')); text(k,'HISTORIA COMPLETA',640,322,'title',50,maxw=450)
s.makeImageSnapshot().save('portada_larga.png',skia.kPNG)
