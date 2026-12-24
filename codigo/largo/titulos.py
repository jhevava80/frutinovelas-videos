# Video largo "La Pera Traicionada | Historia completa": títulos de capítulo (1920x1080, transparentes) y portada 1280x720.
# Uso (carpeta de trabajo con las fuentes): PYTHONPATH=codigo python3 codigo/largo/titulos.py
from base import *
CAPS=['La boda','La carta','La otra esposa','La inversionista','El secreto de Kike','El regreso','El gran final']
def panel(k,s1,s2,x):
    k.save(); k.translate(x,540)
    fo(k,skia.Path().addRoundRect(R(-270,-150,540,300),40,40),C('#2A0614',215),8,C('#FFD23C'))
    text(k,s1,0,-30,'title',78,'#FFD23C','#1A0614',16,maxw=480); text(k,s2,0,80,'title',68,'#FFFFFF','#1A0614',14,maxw=480)
    k.restore()
for i,n in enumerate(CAPS,1):
    s=skia.Surface(1920,1080); k=s.getCanvas(); k.clear(0x00000000)
    panel(k,f'CAPÍTULO {i}',n.upper(),328); panel(k,'LA PERA','TRAICIONADA',1592)
    s.makeImageSnapshot().save(f'titulo{i}.png',skia.kPNG)
# portada horizontal
bg=skia.Surface(W,H); b=bg.getCanvas(); b.save(); cam(b,540,1000,1.0); hac_bg(b,0); b.restore()
s=skia.Surface(1280,720); k=s.getCanvas()
k.drawImageRect(bg.makeImageSnapshot(),skia.Rect(0,280,1080,280+608),skia.Rect(0,0,1280,720),skia.SamplingOptions(skia.FilterMode.kLinear))
k.drawRect(R(0,0,1280,720),P(C('#2A0614',110)))
t=2.0
for kk,x,v,e in(('sandia',150,'','angry'),('kike',340,'','love'),('perla',640,'','cry'),('peral',940,'','happy'),('limon',1130,'','evil')):
    k.save(); k.translate(0,0); char(k,kk,x,740 if kk!='perla' else 760,.62 if kk!='perla' else .78,e,0,t,(0,0),variant=v); k.restore()
k.drawRect(R(0,0,1280,720),P(None,sh=lin(0,0,0,720,[C('#2A0614',170),C('#2A0614',0),C('#2A0614',0)],[0,.45,1])))
k.save(); k.translate(100,0); bigtitle(k,150,k=.62); k.restore()
fo(k,skia.Path().addRoundRect(R(390,270,500,76),38,38),'#D3122E',7,C('#FFE9A8')); text(k,'HISTORIA COMPLETA',640,324,'title',50,maxw=450)
s.makeImageSnapshot().save('portada_larga.png',skia.kPNG)
