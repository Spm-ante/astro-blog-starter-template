# Cut under the new parts from Lantmäteriet's ground model (RH 2000), for some floor levels; assumed: old floor .35-.60 m above the mean ground around the old house
import numpy as np
from hojdjmf import h
def H(x0,x1,y0,y1,n=70):
    X,Y=np.meshgrid(np.linspace(x0,x1,n),np.linspace(y0,y1,n)); return h(X,Y),(x1-x0)*(y1-y0)/n**2
ring=np.concatenate([h(np.linspace(-1,9.9,20),np.full(20,v)) for v in (-1,6.5)]+[h(np.full(12,v),np.linspace(-1,6.5,12)) for v in (-1,9.9)]); print('mark runt gamla huset: medel',ring.mean().round(2),'min',ring.min().round(2),'max',ring.max().round(2))
def kub(FFL,lyft,B=.70):
    z,d=H(-.1,10.3,-13.2,-5.5); b=FFL+lyft-B; c=np.clip(z-b,0,None); zw,dw=H(3.6,8.75,-5.5,0); cw=np.clip(zw-FFL+B,0,None); zf,df=H(2.9,6.1,5.5,7.7)
    s=h(np.linspace(-.1,10.3,30),np.full(30,-13.2)); e=h(np.full(30,10.3),np.linspace(-13.2,-5.5,30)); g=FFL+lyft-.15
    return dict(nya=c.sum()*d,djup=c.max(),over1=(c>1).mean(),fyll=np.clip(b-z,0,None).sum()*d,vinter=cw.sum()*dw,soder=np.clip(s-g,0,None).mean(),sodermax=(s-g).max(),oster=np.clip(e-g,0,None).mean(),ostermax=(e-g).max(),forhall=(FFL-.15-zf).mean())
if __name__=='__main__':
    for F in (15.9,16.05,16.2):
        for l in (0,.36,.54):
            r=kub(F,l); print(f'golv {F} +{l:.2f}',{k:round(float(v),2) for k,v in r.items()})
