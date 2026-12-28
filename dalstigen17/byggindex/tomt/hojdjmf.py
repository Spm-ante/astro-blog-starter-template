import numpy as np, contextlib, io
from scipy.interpolate import RegularGridInterpolator as RG
d=np.load('hojdtat.npz'); G=RG((d['Y'],d['X']),d['Z']); h=lambda x,y:G(np.stack([np.ravel(y),np.ravel(x)],1))
if __name__=='__main__':
    with contextlib.redirect_stdout(io.StringIO()): from terr import R1
    for n,(x0,x1,y0,y1) in dict(gamla=(0,8.9,0,5.5),forhall=(2.9,6.1,5.5,7.7),vinter=(3.6,8.75,-5.5,0),nya=(.8,9.4,-12.3,-5.5),gard=(-1.6,3.6,-5.5,0),soder5=(.8,9.4,-17.3,-16.8),norr5=(0,8.9,10,11),ost=(9.5,14,-12.3,-5.5)).items():
        X,Y=np.meshgrid(np.linspace(x0,x1,25),np.linspace(y0,y1,25)); z=h(X,Y); o=R1(np.stack([X.ravel(),Y.ravel()],1)); print(f'{n:8s} LM medel {z.mean():.2f} min {z.min():.2f} max {z.max():.2f} | kurvor 2004 {o.mean():.2f} {o.min():.2f} {o.max():.2f} | skillnad {(z-o).mean():+.2f} spridning {(z-o).std():.2f}')
    for y in range(12,-20,-2): print(y,[round(float(h([x],[y])[0]),1) for x in range(-5,20,2)])
