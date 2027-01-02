# shared: the model geometry once per run, facades and cuts
import numpy as np, geo, hus as h
from rit import *
from PIL import Image
from shapely.geometry import Polygon as Pg, box as B, LineString
from shapely.ops import unary_union as U
TRI,SOL=geo.bygg()
FARG=dict(ochre=(.93,.80,.56),extold=(.90,.87,.80),clay=(.84,.62,.52),glass=(.83,.89,.91),glassr=(.83,.89,.91),white=(.99,.99,.98),trimw=(.99,.99,.98),green=(.55,.63,.54),zinc=(.80,.82,.82),brick=(.80,.62,.54),concrete=(.86,.86,.84),granite=(.80,.80,.79),decking=(.86,.81,.73),pine=(.92,.84,.72),soffit=(.95,.93,.88),terracotta=(.85,.66,.55))
farg=lambda m:FARG.get(m,(.93,.93,.91))
def fas(a,x,y,sk,rikt,u0,u1,v0,v1,mat=None,djup=None,namn='',farga=True,ton=None,w=.13,lay='FASAD',kontur=True,c=INK,px=.004):
    """Facade or view from the model, lower left corner (u0,v0) at x,y on the sheet."""
    v=Vy(a,x,y,sk,u0,v0,namn); S,im=geo.vy(TRI,rikt,u0,u1,v0,v1,px=px,mat=mat,djup=djup,farg=ton or farg) if farga else (geo.vy(TRI,rikt,u0,u1,v0,v1,px=px,mat=mat,djup=djup),None)
    if im is not None: a.img(x,y,(u1-u0)*v.k,(v1-v0)*v.k,Image.fromarray(im))
    for q in S: v.line((q[0],q[1]),(q[2],q[3]),w=w,c=c,lay=lay)
    if kontur and im is not None:
        import contourpy; m=(im<254).any(2)[::-1].astype(float); m=np.pad(m,1); z=contourpy.contour_generator(z=m,line_type='Separate').lines(.5); st=(u1-u0)/im.shape[1]
        for L in z:
            if len(L)<60: continue
            q=LineString(np.stack([(L[:,0]-.5)*st+u0,(L[:,1]-.5)*st+v0],1)).simplify(.008); v.line(*q.coords,w=.3,c=c,lay=lay+'_KONTUR')
    return v
def mark(v,rikt,u,c0,d,ny,w=.5,vit=None):
    """Existing ground (dashed) along a line at depth coordinate c0 and new ground (solid polygon line ny = [(u,z)])."""
    import tomt
    uu=np.linspace(u[0],u[1],60); xy=dict(W=lambda t:(np.full_like(t,c0),-t),E=lambda t:(np.full_like(t,c0),t),S=lambda t:(t,np.full_like(t,c0)),N=lambda t:(-t,np.full_like(t,c0)))[rikt](uu); z=tomt.z(*xy)-tomt.FG
    p=[(a,b) for a,b in ny]; v.poly(p+[(p[-1][0],v.oy-.6 if vit is None else vit),(p[0][0],v.oy-.6 if vit is None else vit)],None,fill=VIT,dxf=False); v.line(*p,w=w,lay='MARK_NY'); v.line(*zip(uu,z),w=.25,c=ROD,dash='streck',lay='MARK_BEF')
    return uu,z
