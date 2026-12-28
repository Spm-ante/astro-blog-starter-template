# The 3D model as drawing geometry: same source (v2/house.py), but without chamfers and tile relief. Keeps every closed body for cutting.
import sys, os, math, ctypes, numpy as np
V2=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','v2'); sys.path.insert(0,V2)
import lib
SOL=[]; _rec=[None]; _skar=[None]; _obj=[0]; TRI=[]     # TRI: (layer, material, V(3n,3), object id or -1)
_emit,_box,_prism,_lathe,_tube_,_skar_=lib.emit,lib.box,lib.prism,lib.lathe,lib._tube,lib.skar
def emit(m,V,N,U,F):
    V=np.asarray(V,float); F=np.asarray(F,np.int64)
    if len(F)==0: return
    if F.shape[1]==4: F=np.concatenate([F[:,[0,1,2]],F[:,[0,2,3]]])
    M=lib.STATE['M']; T=(V@M[:3,:3].T+M[:3,3])[F]
    if _rec[0] is not None: _rec[0].append(T)
    if _skar[0]: T=klipp(T,*_skar[0])
    if len(T): TRI.append((lib.STATE['layer'],m,T,_slat[0]))
_slat=[-1]
def klipp(T,planes,inside):
    """Remove (or keep) the part of the triangles inside the convex region n.p <= d."""
    N=np.array([p[:3] for p in planes],float); D=np.array([p[3] for p in planes],float); ut=[]
    for t in T:
        h=t@N.T-D
        if (h>=-1e-7).all(0).any():
            if not inside: ut.append(t)
            continue
        if (h<=1e-7).all():
            if inside: ut.append(t)
            continue
        poly=[p for p in t]; behall=[]
        for n,d in zip(N,D):
            lo,hi=[],[]; g=[p@n-d for p in poly]
            for i in range(len(poly)):
                a,c,da,dc=poly[i],poly[(i+1)%len(poly)],g[i],g[(i+1)%len(poly)]
                if da<=0: lo.append(a)
                if da>=0: hi.append(a)
                if da*dc<0: m=a+(c-a)*da/(da-dc); lo.append(m); hi.append(m)
            if not inside and len(hi)>2: behall.append(hi)
            poly=lo
            if len(poly)<3: break
        if inside and len(poly)>2: behall.append(poly)
        for q in behall: ut+=[np.array([q[0],q[i],q[i+1]]) for i in range(1,len(q)-1)]
    return np.array(ut).reshape(-1,3,3)
def solid(fn,m,*a,**k):
    if _rec[0] is not None: return fn(*a,**k)
    _rec[0]=[]
    try: fn(*a,**k)
    finally:
        if _rec[0]: SOL.append(dict(lay=lib.STATE['layer'],m=m,T=np.concatenate(_rec[0]),skar=_skar[0]))
        _rec[0]=None
def box(x,y,z,m,b=0,grain=None,world=False,skip=()): solid(lambda:_box(x,y,z,m,0,grain,True),m)
def prism(poly,axis,a,b,m,*r,**k): solid(lambda:_prism(poly,axis,a,b,m,*r,**k),m)
def mjuk(fn):
    def g(*a,**k):
        if _slat[0]>=0: return fn(*a,**k)
        _obj[0]+=1; _slat[0]=_obj[0]
        try: return fn(*a,**k)
        finally: _slat[0]=-1
    return g
from contextlib import contextmanager
@contextmanager
def skar(*planes,inside=False):
    o=_skar[0]; _skar[0]=(planes,inside)
    try: yield
    finally: _skar[0]=o
lib.emit,lib.box,lib.prism,lib.lathe,lib._tube,lib.skar=emit,box,prism,mjuk(_lathe),mjuk(_tube_),skar
lib.WEB[0]=False; lib.TAT=1
import house as Hu
def tilesheet(x0,x1,e,r,m,cl=.335,tw=.205):
    e,r=np.array(e,float),np.array(r,float); L=np.linalg.norm(r-e); d=(r-e)/L; n=np.array([-d[1],d[0]]); n=n if n[1]>0 else -n; nc=max(1,math.ceil(L/cl)); cl=L/nc
    for c in range(nc):
        s0,s1=c*cl,(c+1)*cl; P=lambda s,h:e+d*s+n*h; A,B,C=P(s0,.060),P(s1,.030),P(s0,.030 if c else 0)
        q=np.array([[x0,*A],[x1,*A],[x1,*B],[x0,*B]]); emit(m,q,q,q[:,:2],[(0,1,2,3)]); q=np.array([[x0,*C],[x1,*C],[x1,*A],[x0,*A]]); emit(m,q,q,q[:,:2],[(0,1,2,3)])
    for x in (x0,x1):
        q=np.array([[x,*P(0,0)],[x,*P(L,0)],[x,*P(L,.03)],[x,*P(0,.06)]]); emit(m,q,q,q[:,:2],[(0,1,2,3)])
Hu.tilesheet=tilesheet
def bygg():
    # the belt board runs straight across the stair window in the 3D model; the drawings stop it at the casing
    listen=Hu.box
    def box(x,y,z,m,*a,**k):
        if m=='trimw' and abs(z[0]-2.5)<1e-6 and abs(z[1]-2.62)<1e-6 and abs(x[0]-Hu.NX1)<1e-6:
            o=Hu.OPE[2]; listen(x,(y[0],o[0]-.105),z,m,*a,**k); return listen(x,(o[1]+.105,y[1]),z,m,*a,**k)
        return listen(x,y,z,m,*a,**k)
    Hu.box=box
    try: Hu.build()
    finally: Hu.box=listen
    return TRI,SOL
_c=ctypes.CDLL(os.path.join(os.path.dirname(os.path.abspath(__file__)),'hlr.so')); dp=np.ctypeslib.ndpointer(np.float64,flags='C'); ip=np.ctypeslib.ndpointer(np.int32,flags='C'); fp=np.ctypeslib.ndpointer(np.float32,flags='C')
_c.rast.argtypes=[ctypes.c_int,dp,ctypes.c_int,ctypes.c_int,fp,ip]; _c.kanter.argtypes=[ctypes.c_int,dp,ctypes.c_int,ctypes.c_int,ip,dp,ip,ip,ctypes.c_double,dp,ctypes.c_int]; _c.kanter.restype=ctypes.c_int; _c.satt.argtypes=[ctypes.c_double]
def rast(Q,W,H): z=np.full(W*H,1e9,np.float32); i=np.full(W*H,-1,np.int32); _c.rast(len(Q),np.ascontiguousarray(Q.reshape(-1,9)),W,H,z,i); return z,i
AX=dict(S=((1,0,0),(0,1,0)),N=((-1,0,0),(0,-1,0)),W=((0,-1,0),(1,0,0)),E=((0,1,0),(-1,0,0)),T=None)
def vy(tri,rikt,u0,u1,v0,v1,px=.004,mat=None,djup=None,fram=None,farg=None,sol=(-.55,.62,-.56),utan=()):
    """Visible edges seen from S/N/W/E (facade) or T (from above). Returns segments in metres (u,v) and, with farg, a tinted picture.
    djup = keep only triangles whose depth is within (d0,d1) after clipping at d0."""
    U,D=(np.array(a,float) for a in (AX[rikt] or ((1,0,0),(0,0,-1)))); Vx=np.array([0,0,1.]) if rikt!='T' else np.array([0,1.,0]); R=np.stack([U,Vx,D])
    Q,M,O,ML=[],[],[],{}
    for lay,m,T,o in tri:
        if mat and not mat(lay,m): continue
        P=T@R.T
        if djup is not None:
            d=P[...,2]; k=(d.max(1)>djup[0]+1e-6)&(d.min(1)<djup[1]-1e-6); P=P[k]
            if len(P) and P[...,2].min()<djup[0]: P=klipp(P,((0,0,1,djup[0]),),False)
        if len(P)==0: continue
        Q.append(P); M+= [ML.setdefault(m,len(ML))]*len(P); O+=[o]*len(P)
    Q=np.concatenate(Q).copy(); M=np.array(M,np.int32); O=np.array(O,np.int32); Q[...,0]=(Q[...,0]-u0)/px; Q[...,1]=(Q[...,1]-v0)/px; W,H=int((u1-u0)/px),int((v1-v0)/px)
    z,i=rast(Q,W,H)
    A=np.concatenate([Q[...,:2],np.ones((len(Q),3,1))],-1); det=np.linalg.det(A); bra=np.abs(det)>1e-6; pl=np.zeros((len(Q),3)); pl[bra]=np.linalg.solve(A[bra],Q[bra][...,2:3])[...,0]
    E=np.concatenate([Q[:,[0,1]],Q[:,[1,2]],Q[:,[2,0]]]).reshape(-1,6); key=np.round(E.reshape(-1,2,3)*np.array([4,4,1000.])).astype(np.int64); sw=np.array([tuple(a)>tuple(b) for a,b in key]) if len(key)<1 else ((key[:,0]-key[:,1])@np.array([1<<40,1<<20,1])>0); key[sw]=key[sw][:,::-1]; 
    nz=np.cross(Q[:,1]*[px,px,1]-Q[:,0]*[px,px,1],Q[:,2]*[px,px,1]-Q[:,0]*[px,px,1]); nz/=np.linalg.norm(nz,axis=1,keepdims=True)+1e-15; nz=np.concatenate([nz]*3); _,ix,inv,cnt=np.unique(key.reshape(-1,6),axis=0,return_index=True,return_inverse=True,return_counts=True); inv=inv.ravel()
    o=np.argsort(inv,kind='stable'); st0=np.concatenate([[0],np.cumsum(cnt)[:-1]]); tva=cnt==2; pl2=np.zeros(len(cnt),bool); i0,i1=o[st0[tva]],o[st0[tva]+1]; pl2[tva]=np.abs((nz[i0]*nz[i1]).sum(1))>.99999; E=E[ix[~pl2]]; _c.satt(px)
    ut=np.zeros((400000,4)); n=_c.kanter(len(E),np.ascontiguousarray(E),W,H,i,np.ascontiguousarray(pl),M,O,.0025,ut,400000); S=ut[:n]*px+np.array([u0,v0,u0,v0]); S=slå(S,px)
    if not farg: return S
    # tint: material colour, soft light and a cast shadow (sun over the viewer's left shoulder)
    names={v:k for k,v in ML.items()}; tab=np.array([farg(names[j]) for j in range(len(ML))],float); nn=np.cross(Q[:,1]-Q[:,0],Q[:,2]-Q[:,0]); nn/=np.linalg.norm(nn,axis=1,keepdims=True)+1e-12; nn[nn[:,2]>0]*=-1
    s=np.array(sol,float)*[1,-1,-1]; s/=np.linalg.norm(s); s=np.array([-s[0]*0+.52,-.60,.61]); s/=np.linalg.norm(s)     # light travels right, down, inwards
    lj=np.clip(-(nn@s),0,1); a=np.cross(s,[0,1.,0]); a/=np.linalg.norm(a); b=np.cross(a,s); G=np.stack([a,b,s]); L=Q.reshape(-1,3)@G.T; lo=L.min(0); f=.5; L2=(L-lo)*[f,f,1]; W2,H2=int(L2[:,0].max())+2,int(L2[:,1].max())+2; zs,_=rast(L2.reshape(-1,3,3),W2,H2)
    st=2; ii=i.reshape(H,W)[::st,::st]; zz=z.reshape(H,W)[::st,::st]; yy,xx=np.meshgrid(np.arange(0,H,st)+.5,np.arange(0,W,st)+.5,indexing='ij'); ok=ii>=0; p=np.stack([xx[ok],yy[ok],zz[ok]/1.0],-1); p3=p.copy(); q=(p3@G.T-lo)*[f,f,1]; gx,gy=np.clip(q[:,0].astype(int),0,W2-1),np.clip(q[:,1].astype(int),0,H2-1); sk=zs.reshape(H2,W2)[gy,gx]<q[:,2]-.03/px*0-8
    im=np.ones(ii.shape+(3,)); t=ii[ok]; im[ok]=tab[M[t]]*(.90+.10*np.clip(lj[t]/.75,0,1.1))[:,None]*np.where(sk,.80,1.0)[:,None]; return S,(np.clip(im[::-1],0,1)*255).astype(np.uint8)
def slå(S,px):
    """Merge collinear, overlapping or touching pieces."""
    if len(S)==0: return S
    d=S[:,2:]-S[:,:2]; L=np.hypot(d[:,0],d[:,1]); k=L>px*2; S,d,L=S[k],d[k],L[k]; a=np.arctan2(d[:,1],d[:,0])%math.pi; a=np.where(a>math.pi-2e-3,0,a); n=np.stack([-np.sin(a),np.cos(a)],1); u=np.stack([np.cos(a),np.sin(a)],1); c=(S[:,:2]*n).sum(1); t0=(S[:,:2]*u).sum(1); t1=(S[:,2:]*u).sum(1); lo,hi=np.minimum(t0,t1),np.maximum(t0,t1)
    ka=np.round(a/.004).astype(int); kc=np.round(c/(px*.9)).astype(int); o=np.lexsort((lo,kc,ka)); ut=[]; cur=None
    for i in o:
        if cur is not None and cur[0]==ka[i] and cur[1]==kc[i] and lo[i]<=cur[3]+px*1.6: cur[3]=max(cur[3],hi[i]); continue
        if cur is not None: ut.append(cur)
        cur=[ka[i],kc[i],lo[i],hi[i],i]
    ut.append(cur); R=[]
    for _,_,l,h,i in ut: R.append(np.concatenate([u[i]*l+n[i]*c[i],u[i]*h+n[i]*c[i]]))
    return np.array(R)
def snitt(axel,c,sol=None,mat=None):
    """Cut every closed body with the plane axel=c. Returns [(layer, material, shapely polygon)] in (u,v): x-plane -> (y,z), y-plane -> (x,z), z-plane -> (x,y)."""
    from shapely.geometry import MultiLineString, Polygon, box as sb
    from shapely.ops import polygonize, unary_union
    k='xyz'.index(axel); ij=[j for j in range(3) if j!=k]; ut=[]; c=c+1.3e-5
    for s in (sol or SOL):
        T=s['T']
        if mat and not mat(s['lay'],s['m']): continue
        if T[...,k].min()>=c or T[...,k].max()<=c: continue
        seg=[]
        for t in T:
            h=t[:,k]-c
            if (h>0).all() or (h<0).all(): continue
            p=[]
            for a,b in ((0,1),(1,2),(2,0)):
                if h[a]*h[b]<0: q=t[a]+(t[b]-t[a])*h[a]/(h[a]-h[b]); p.append(tuple(np.round(q[ij],6)))
            if len(p)==2 and p[0]!=p[1]: seg.append(p)
        if not seg: continue
        g=unary_union(list(polygonize(unary_union(MultiLineString(seg)))))
        if s['skar'] and not g.is_empty:
            pl,ins=s['skar']; x0,y0,x1,y1=g.bounds; reg=sb(x0-1,y0-1,x1+1,y1+1)
            for nx,ny,nz,d in pl:
                nn=np.array([nx,ny,nz],float); a=nn[ij]; dd=d-nn[k]*c; F=[]; B=list(reg.exterior.coords)[:-1] if not reg.is_empty else []
                for i in range(len(B)):
                    p,q=np.array(B[i]),np.array(B[(i+1)%len(B)]); hp,hq=p@a-dd,q@a-dd
                    if hp<=0: F.append(tuple(p))
                    if hp*hq<0: F.append(tuple(p+(q-p)*hp/(hp-hq)))
                reg=Polygon(F) if len(F)>2 else Polygon()
            g=g.intersection(reg) if ins else g.difference(reg)
        if not g.is_empty and g.area>1e-7: ut.append((s['lay'],s['m'],g))
    return ut
