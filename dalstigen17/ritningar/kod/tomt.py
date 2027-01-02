# plot, ground heights and placement in model coordinates (x along the old house, y towards the entrance side). North = 29.5 degrees clockwise from model +y ... see mark.py
import sys, os, io, json, contextlib, numpy as np
S=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'); T=S+'/tomt'
_o=os.getcwd(); os.chdir(T); sys.path.insert(0,T)
with contextlib.redirect_stdout(io.StringIO()): import mark as Mk; from hojdjmf import h as _h
from scipy.interpolate import RegularGridInterpolator as RG
nz=np.load('hojdnat.npz'); os.chdir(_o)
FG=16.05
_hn=RG((nz['Y'],nz['X']),nz['Z'],bounds_error=False,fill_value=None)
dz=np.load(T+'/hojdtat.npz')
def z(x,y):
    x,y=np.atleast_1d(np.asarray(x,float)),np.atleast_1d(np.asarray(y,float)); inn=(x>=dz['X'].min())&(x<=dz['X'].max())&(y>=dz['Y'].min())&(y<=dz['Y'].max()); ut=_hn(np.stack([y,x],-1))
    if inn.any(): ut[inn]=_h(x[inn],y[inn])
    return ut
GRANS=np.stack(Mk.back(np.array(Mk.B,float)),-1)
if __name__=='__main__':
    print('grans',np.round(GRANS,2).tolist()); print('tat',dz['X'].min(),dz['X'].max(),dz['Y'].min(),dz['Y'].max(),'nat',nz['X'].min(),nz['X'].max(),nz['Y'].min(),nz['Y'].max())
    from shapely.geometry import Polygon,box; P=Polygon(GRANS); print('area',P.area)
    hus=dict(nya=box(.8,-12.3,9.4,-5.5),vinter=box(3.6,-5.5,8.75,0),gamla=box(0,0,8.9,5.5),forhall=box(2.9,5.5,6.1,7.7))
    for n,q in hus.items():
        print(n,'grans',[round(__import__('shapely').geometry.LineString([GRANS[i],GRANS[(i+1)%5]]).distance(q),2) for i in range(5)],'mark hörn',[round(float(z(*p)[0])-FG,2) for p in list(q.exterior.coords)[:-1]])
