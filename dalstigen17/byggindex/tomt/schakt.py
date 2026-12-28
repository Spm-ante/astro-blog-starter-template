# Cut and fill under the new parts for different floor levels, from the plan map's contours
import numpy as np
from terr import *
def H(x0,x1,y0,y1,n=60):
    X,Y=np.meshgrid(np.linspace(x0,x1,n),np.linspace(y0,y1,n)); return R1(np.stack([X.ravel(),Y.ravel()],1)).reshape(n,n),(x1-x0)*(y1-y0)/n**2
old=H(0,8.9,0,5.5)[0]; print('gamla huset mark min/medel/max',old.min().round(2),old.mean().round(2),old.max().round(2))
for off in (.35,.45,.6):
  FFL=old.mean()+off; print(f'\nGolv gamla huset ~{FFL:.2f} ({off} över medelmark)')
  for lyft in (0,.36,.54,.9):
    z,d=H(.8-.9,9.4+.9,-12.3-.9,-5.5); bot=FFL+lyft-.70   # slab .10 + 300 mm insulation + .15 drainage + .15 bärlager
    cut=np.clip(z-bot,0,None).sum()*d; fill=np.clip(bot-z,0,None).sum()*d; zw,dw=H(3.6,8.75,-5.5,0); bw=FFL-.70; cw=np.clip(zw-bw,0,None).sum()*dw
    s=R1(np.array([[x,-13.2] for x in np.linspace(.8,9.4,20)])); e=R1(np.array([[10.3,y] for y in np.linspace(-12.3,-5.5,20)])); g=FFL+lyft-.15
    print(f'  nya huset +{lyft:.2f}: schakt {cut:5.1f} m3 (max djup {(z-bot).max():.2f}), fyll {fill:4.1f}, vinterträdg. {cw:4.1f} m3 | mark ovan färdig marknivå söder {np.clip(s-g,0,None).mean():.2f} medel, max {(s-g).max():.2f}; öster max {(e-g).max():.2f}')
