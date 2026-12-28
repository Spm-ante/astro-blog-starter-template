# Small drawing layer: sheets in paper millimetres, views in model metres. The same strokes go to PDF (exact scale, A3) and to DXF (1:1, millimetres).
import math, io, numpy as np
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.utils import ImageReader
from shapely.geometry import Polygon, MultiPolygon, LineString, MultiLineString, box as sbox, Point
from shapely.ops import unary_union
import os
H_=os.path.dirname(os.path.abspath(__file__))
for k,f in dict(R='Regular',M='Medium',S='SemiBold',B='Bold',I='Italic').items(): pdfmetrics.registerFont(TTFont(k,f'{H_}/typ/{f}.ttf'))
MM=72/25.4; W,H=420,297
INK='#1c211f'; MORK='#3b433f'; GRA='#7a827e'; LJUS='#b4bab6'; SVAG='#dfe2df'; ROD='#b23c22'; BLA='#2f5d7c'; GRON='#5d7359'; VIT='#ffffff'
PEN=dict(snitt=.50,kraft=.35,mellan=.25,tunn=.18,har=.13,hint=.09)
DASH=dict(streck=(2.2,1.2),kort=(1.0,.8),punkt=(5,1,.6,1),riv=(1.6,1.0),prick=(.3,.9))
def tw(t,h,f='R'): return pdfmetrics.stringWidth(t,f,h)
def nr(v,d=1): return f'{v:.{d}f}'.replace('.',',').replace('-','−')
class Ark:
    def __init__(s,nr,titel,skala,rubrik2=''): s.nr,s.titel,s.skala,s.r2=nr,titel,skala,rubrik2; s.ops=[]; s.bb=[]; s.vyer=[]; s.lnk=[]
    # --- paper primitives
    def poly(s,p,w=None,c=INK,fill=None,dash=None,close=True,holes=(),cap=0,alpha=1): s.ops.append(('p',[tuple(q) for q in p],w,c,fill,dash,close,[list(h) for h in holes],cap,alpha))
    def line(s,*p,w=.18,c=INK,dash=None,cap=0): s.poly(p,w,c,None,dash,False,cap=cap)
    def rect(s,x,y,b,h,w=.18,c=INK,fill=None,dash=None): s.poly([(x,y),(x+b,y),(x+b,y+h),(x,y+h)],w,c,fill,dash)
    def circ(s,x,y,r,w=.18,c=INK,fill=None,dash=None): s.ops.append(('c',x,y,r,w,c,fill,dash))
    def arc(s,x,y,r,a0,a1,w=.13,c=INK,dash=None): n=max(4,int(abs(a1-a0)/6)); s.poly([(x+r*math.cos(math.radians(a0+(a1-a0)*k/n)),y+r*math.sin(math.radians(a0+(a1-a0)*k/n))) for k in range(n+1)],w,c,None,dash,False)
    def img(s,x,y,b,h,im): s.ops.append(('i',x,y,b,h,im))
    def text(s,x,y,t,h=2.6,f='R',a='l',rot=0,c=INK,halo=False,krock=True):
        """x,y = baseline point. a: l/c/r. halo: white band behind so the text stays readable over lines."""
        t=str(t); b=tw(t,h,f); x0=dict(l=0,c=-b/2,r=-b)[a]; r=math.radians(rot); R=lambda u,v:(x+u*math.cos(r)-v*math.sin(r),y+u*math.sin(r)+v*math.cos(r))
        q=[R(x0-.35,-.24*h),R(x0+b+.35,-.24*h),R(x0+b+.35,.80*h),R(x0-.35,.80*h)]
        if halo: s.poly(q,None,fill=VIT)
        if krock: s.bb.append((Polygon([R(x0,-.05*h),R(x0+b,-.05*h),R(x0+b,.72*h),R(x0,.72*h)]),t))
        s.ops.append(('t',x,y,t,h,f,x0,rot,c)); return b
    def para(s,x,y,t,bredd,h=2.6,f='R',lh=1.42,c=INK,punkt=None):
        """Wrapped text, returns the next baseline. **bold** words allowed."""
        if punkt is not None: s.text(x,y,punkt,h,'S',c=c); x+=punkt_b(punkt,h); bredd-=punkt_b(punkt,h)
        for st in t.split('\n'):
            rad,bw=[],0
            def ut():
                nonlocal rad,bw,y
                xx=x
                for o,ff in rad: s.ops.append(('t',xx,y,o,h,ff,0,0,c)); xx+=tw(o+' ',h,ff)
                if rad: s.bb.append((sbox(x,y-.05*h,x+bw-tw(' ',h,f),y+.72*h),' '.join(o for o,_ in rad)))
                y-=lh*h; rad,bw=[],0
            fet=False
            for o in st.split(' '):
                b=o.startswith('**'); fet=fet or b; ff='S' if fet else f; slut=o.rstrip('.,:;)').endswith('**'); o=o.replace('**',''); ob=tw(o+' ',h,ff)
                if rad and bw+ob-tw(' ',h,ff)>bredd: ut()
                rad.append((o,ff)); bw+=ob
                if slut: fet=False
            ut()
        return y
    def tabell(s,x,y,kol,rader,h=2.4,rad=5.2,huvud=True,fet0=True,linje=True,auto=True):
        """kol = [(title,width,align)]. Rows may wrap. Returns the y below the table."""
        B=sum(k[1] for k in kol); xs=[x]
        for k in kol: xs.append(xs[-1]+k[1])
        if huvud:
            for (t,b,a),xx in zip(kol,xs): s.text(xx+(1 if a=='l' else b-1 if a=='r' else b/2),y-rad+1.6,t,h*.92,'S',a,c=GRA)
            y-=rad; s.line((x,y),(x+B,y),w=.35)
        for R in rader:
            if isinstance(R,str): s.text(x+1,y-rad+1.2,R,h*1.05,'B'); y-=rad+.6; s.line((x,y),(x+B,y),w=.18); continue
            mx=1
            for j,(v,(t,b,a),xx) in enumerate(zip(R,kol,xs)):
                v='' if v is None else str(v); ord_=v.split(' '); rr=['']
                ff='S' if (j==0 and fet0) else 'R'
                for o in ord_:
                    prov=(rr[-1]+' '+o).strip()
                    if tw(prov,h,ff)>b-2 and rr[-1]: rr.append(o)
                    else: rr[-1]=prov
                for i,q in enumerate(rr): s.text(xx+(1 if a=='l' else b-1 if a=='r' else b/2),y-rad+1.6-i*h*1.32,q,h,ff,a)
                mx=max(mx,len(rr))
            y-=rad+(mx-1)*h*1.32
            if linje: s.line((x,y),(x+B,y),w=.09,c=LJUS)
        return y
    def rubrik(s,x,y,t,under=None,h=3.9):
        s.text(x,y,t,h,'B')
        if under: s.text(x,y-h*1.05,under,2.5,c=GRA)
    # --- output
    def pdf(s,c):
        c.setPageSize((W*MM,H*MM)); c.setLineJoin(0)
        for o in sorted(s.ops,key=lambda o:o[0]!='i'):     # pictures first, so they never cover text
            k=o[0]
            if k=='p':
                _,p,w,col,fill,dash,close,holes,cap,alpha=o; q=c.beginPath()
                for r in [p]+holes:
                    q.moveTo(r[0][0]*MM,r[0][1]*MM); [q.lineTo(a*MM,b*MM) for a,b in r[1:]]
                    if close: q.close()
                if w: c.setLineWidth(w*MM); c.setStrokeColor(col); c.setDash([d*MM for d in DASH[dash]] if dash else []); c.setLineCap(cap)
                if fill: c.setFillColor(fill); c.setFillAlpha(alpha)
                c.drawPath(q,stroke=1 if w else 0,fill=1 if fill else 0,fillMode=0)
                if fill and alpha<1: c.setFillAlpha(1)
            elif k=='c':
                _,x,y,r,w,col,fill,dash=o
                if w: c.setLineWidth(w*MM); c.setStrokeColor(col); c.setDash([d*MM for d in DASH[dash]] if dash else [])
                if fill: c.setFillColor(fill)
                c.circle(x*MM,y*MM,r*MM,stroke=1 if w else 0,fill=1 if fill else 0)
            elif k=='i': _,x,y,b,h,im=o; bf=io.BytesIO(); im.save(bf,'JPEG',quality=88); bf.seek(0); c.drawImage(ImageReader(bf),x*MM,y*MM,b*MM,h*MM)
            elif k=='t':
                _,x,y,t,h,f,x0,rot,col=o; c.saveState(); c.translate(x*MM,y*MM)
                if rot: c.rotate(rot)
                c.setFillColor(col); c.setFont(f,h*MM); c.drawString(x0*MM,0,t); c.restoreState()
        c.showPage()
def punkt_b(p,h): return max(tw(p+'  ',h,'S'),h*1.7)
class Vy:
    """Model window on a sheet. ox,oy (metres) land on x,y (paper mm). skala = 50 means 1:50."""
    def __init__(s,ark,x,y,skala,ox=0,oy=0,namn='',spegel=1): s.a,s.x,s.y,s.sk,s.ox,s.oy,s.k,s.namn=ark,x,y,skala,ox,oy,1000/skala,namn; s.dx=[]; ark.vyer.append(s)
    def X(s,x): return s.x+(x-s.ox)*s.k
    def Y(s,y): return s.y+(y-s.oy)*s.k
    def P(s,p): return [(s.X(a),s.Y(b)) for a,b in p]
    def poly(s,p,w=.18,c=INK,fill=None,dash=None,close=True,holes=(),lay='LINJE',cap=0,alpha=1,dxf=True):
        s.a.poly(s.P(p),w,c,fill,dash,close,[s.P(h) for h in holes],cap,alpha)
        if dxf and (w or lay.endswith('SNITT')): s.dx.append(('p',[tuple(q) for q in p],close,lay,dash,[list(h) for h in holes]))
    def line(s,*p,w=.18,c=INK,dash=None,lay='LINJE',cap=0): s.poly(p,w,c,None,dash,False,lay=lay,cap=cap)
    def rect(s,x0,x1,y0,y1,w=.18,c=INK,fill=None,dash=None,lay='LINJE'): s.poly([(x0,y0),(x1,y0),(x1,y1),(x0,y1)],w,c,fill,dash,lay=lay)
    def circ(s,x,y,r,w=.13,c=INK,fill=None,dash=None,lay='LINJE'):
        s.a.circ(s.X(x),s.Y(y),r*s.k,w,c,fill,dash)
        if w: s.dx.append(('c',x,y,r,lay,dash))
    def arc(s,x,y,r,a0,a1,w=.13,c=INK,dash=None,lay='LINJE'): n=max(6,int(abs(a1-a0)/5)); s.poly([(x+r*math.cos(math.radians(a0+(a1-a0)*k/n)),y+r*math.sin(math.radians(a0+(a1-a0)*k/n))) for k in range(n+1)],w,c,None,dash,False,lay=lay)
    def text(s,x,y,t,h=2.6,f='R',a='c',rot=0,c=INK,halo=False,dx=0,dy=0,lay='TEXT',krock=True):
        s.a.text(s.X(x)+dx,s.Y(y)+dy,t,h,f,a,rot,c,halo,krock); s.dx.append(('t',x+dx/s.k,y+dy/s.k,str(t),h*s.sk/1000*.72,a,rot,lay))
    def geom(s,g,w=.5,c=INK,fill=None,lay='VAGG_SNITT',dash=None,hatch=None,alpha=1):
        """Shapely area with optional hatch=(spacing mm on paper, angle, pen, colour)."""
        for q in (g.geoms if hasattr(g,'geoms') else [g]):
            if q.is_empty or q.geom_type!='Polygon': continue
            if hatch:
                if fill: s.poly(list(q.exterior.coords)[:-1],None,fill=fill,holes=[list(i.coords)[:-1] for i in q.interiors],dxf=False)
                s.skraff(q,*hatch)
                s.poly(list(q.exterior.coords)[:-1],w,c,None,dash,holes=[list(i.coords)[:-1] for i in q.interiors],lay=lay)
            else: s.poly(list(q.exterior.coords)[:-1],w,c,fill,dash,holes=[list(i.coords)[:-1] for i in q.interiors],lay=lay,alpha=alpha)
    def skraff(s,g,steg=1.2,vin=45,w=.09,c=GRA,lay='SKRAFF',dash=None):
        x0,y0,x1,y1=g.bounds; d=math.hypot(x1-x0,y1-y0)+.01; cx,cy=0,0; r=math.radians(vin); u=np.array([math.cos(r),math.sin(r)]); n=np.array([-u[1],u[0]]); st=steg/s.k
        m=np.array([(x0+x1)/2,(y0+y1)/2]); k0=int(math.floor((m@n-d/2)/st)); k1=int(math.ceil((m@n+d/2)/st)); L=[]
        for k in range(k0,k1+1): p=u*(m@u)+n*(k*st); L.append(LineString([p-u*d,p+u*d]))
        I=MultiLineString(L).intersection(g)
        for q in (I.geoms if hasattr(I,'geoms') else [I]):
            if q.geom_type=='LineString' and q.length>1e-6: s.line(*q.coords,w=w,c=c,dash=dash,lay=lay)
    def isol(s,g,steg=None,w=.09,c=GRA,hor=True):
        """Insulation: zigzag along the longer side of a rectangle-like area (polygon given as 4 points a,b,c,d with a-b the long side)."""
        a,b,cc,d=[np.array(q,float) for q in g]; L=np.linalg.norm(b-a); hh=np.linalg.norm(d-a); st=steg or hh*.62; n=max(2,int(round(L/st))); p=[]
        for k in range(n+1): t=k/n; p.append(tuple((a+(b-a)*t) if k%2==0 else (d+(cc-d)*t)))
        s.line(*p,w=w,c=c,lay='ISOL')
    # --- dimensions, in millimetres
    def matt(s,pts,pos,axel='x',h=2.25,lang=None,c=INK,stj=(),text=None,forl=1.2,sida=1,av=None,forled=None):
        """Dimension chain. axel 'x': pts are x values, line at y=pos. forl: extension beyond the line (mm). av = model coordinate that the extension lines start from."""
        pts=sorted(pts); k=s.k; g=lambda u,v:(u,v) if axel=='x' else (v,u); e=forl/k
        s.line(g(pts[0]-e,pos),g(pts[-1]+e,pos),w=.13,c=c,lay='MATT')
        for u in pts:
            t=.85/k; q=(u-t,pos-t),(u+t,pos+t); s.line(*[g(*r) for r in q],w=.3,c=c,lay='MATT')
            f=pos+(0 if av is None else (av-pos)); d=math.copysign(1,(av-pos)) if av is not None else 0
            if av is None: s.line(g(u,pos-1.0/k),g(u,pos+1.0/k),w=.13,c=c,lay='MATT')
            else: s.line(g(u,pos-d*1.0/k),g(u,av-d*1.2/k),w=.09,c=GRA,lay='MATT')
        alt=0
        for i,(a,b) in enumerate(zip(pts[:-1],pts[1:])):
            t=(text[i] if text and text[i] is not None else f'{round((b-a)*1000):d}')+('*' if stj is True or (stj and i in stj) else ''); br=tw(t,h,'M'); rum=(b-a)*k; m=(a+b)/2; up=.7
            if t in ('','0'): continue
            if br>rum-.8: alt=(alt+1)%2; up=.7+(h*.95 if alt else -2*h*.0-h*.95-1.35+.15)
            else: alt=0
            if axel=='x': s.text(m,pos,t,h,'M','c',0,c,halo=av is None,dy=up,lay='MATT')
            else: s.text(pos,m,t,h,'M','c',90,c,halo=av is None,dx=-up,lay='MATT')
    def niva(s,x,y,t,sida='r',lang=6,h=2.3,c=INK,fylld=True):
        """Level mark: triangle standing on the level line."""
        X,Y=s.X(x),s.Y(y); d=1 if sida=='r' else -1; s.a.line((X,Y),(X+d*lang,Y),w=.13,c=c); m=X+d*1.7; s.a.poly([(m,Y),(m-1.1,Y+1.7),(m+1.1,Y+1.7)],.13,c,c if fylld else VIT); s.text(x,y,t,h,'M','l' if d>0 else 'r',c=c,dx=d*3.6,dy=.75,lay='MATT'); s.dx.append(('p',[(x,y),(x+d*lang/s.k,y)],False,'MATT',None,[]))
    def pil(s,p,t,till,h=2.3,a=None,c=INK,rader=1,lh=1.32,f='R',prick=True,fet=True):
        """Leader from the thing (p, model) to text at till (model). Text lines split on newline."""
        x0,y0=s.X(p[0]),s.Y(p[1]); x1,y1=s.X(till[0]),s.Y(till[1]); a=a or ('l' if x1>=x0 else 'r'); d=1 if a=='l' else -1
        s.a.line((x0,y0),(x1-d*1.0,y1),w=.13,c=c); s.dx.append(('p',[tuple(p),tuple(till)],False,'TEXT',None,[]))
        if prick: s.a.circ(x0,y0,.42,None,fill=c)
        for i,r in enumerate(t.split('\n')): s.text(till[0],till[1],r,h,f if i or not fet else ('S' if '\n' in t else f),a,c=c,dy=-.32*h-i*h*lh)
    def tag(s,x,y,t,h=2.1,form='r',c=INK,fill=VIT,dx=0,dy=0):
        X,Y=s.X(x)+dx,s.Y(y)+dy; b=max(tw(t,h,'S')+1.8,4.6)
        if form=='r': s.a.rect(X-b/2,Y-1.75,b,3.5,.18,c,fill)
        else: s.a.circ(X,Y,max(b/2,2.3),.18,c,fill)
        s.text(x,y,t,h,'S','c',c=c,dx=dx,dy=dy-.36*h)
    def rum(s,x,y,nr_,namn,area,extra=None,h=3.0):
        s.text(x,y,namn,h,'B',halo=True,dy=1.2); s.text(x,y,f'{nr_}   {nr(area)} m²',2.4,'R',halo=True,dy=-2.6)
        if extra: s.text(x,y,extra,2.1,c=GRA,halo=True,dy=-5.8)
def norr(a,x,y,r=6,vin=0):
    """North arrow, vin = degrees from up on paper to north, clockwise positive."""
    q=math.radians(90-vin); u=(math.cos(q),math.sin(q)); n=(-u[1],u[0]); a.circ(x,y,r,.18); a.poly([(x+u[0]*r,y+u[1]*r),(x+n[0]*r*.32-u[0]*r*.55,y+n[1]*r*.32-u[1]*r*.55),(x-u[0]*r*.25,y-u[1]*r*.25)],.18,fill=INK); a.poly([(x+u[0]*r,y+u[1]*r),(x-n[0]*r*.32-u[0]*r*.55,y-n[1]*r*.32-u[1]*r*.55),(x-u[0]*r*.25,y-u[1]*r*.25)],.18,fill=VIT); a.text(x+u[0]*(r+2.6),y+u[1]*(r+2.6)-1,'N',3,'B','c')
def skalstock(a,x,y,sk,m):
    """Scale bar, m = list of metres."""
    k=1000/sk; h=1.3
    for i,(p,q) in enumerate(zip(m[:-1],m[1:])): a.rect(x+p*k,y,(q-p)*k,h,.13,fill=INK if i%2==0 else VIT)
    for p in m: a.text(x+p*k,y+2.2,f'{p:g}'.replace('.',','),2.1,'M','c')
    a.text(x+m[-1]*k+2.4,y+2.2,'m',2.1,'M','l'); a.text(x,y-2.9,f'Skala 1:{sk} (A3)',2.1,c=GRA)
DATUM='2026-12-28'; PROJ=('Dalstigen 17, Resarö','Överby 6:21, Vaxholm'); STATUS='Förfrågningsunderlag – ej bygghandling'
def stamp(a,n):
    a.rect(10,10,400,277,.35); a.line((10,28),(410,28),w=.35)
    for x in (92,232,316,352,381): a.line((x,10),(x,28),w=.18)
    a.text(13,21.4,PROJ[0],3.6,'B'); a.text(13,16.8,PROJ[1],2.6); a.text(13,12.6,'Tillbyggnad och ombyggnad av enbostadshus',2.2,c=GRA)
    a.text(95,21.4,a.titel,3.9,'B'); a.text(95,16.6,a.r2,2.5,c=GRA); a.text(95,12.4,'Mått i millimeter, höjder i meter. ±0,00 = färdigt golv entréplan.',2.2,c=GRA)
    a.text(235,23.4,STATUS,2.4,'S',c=ROD); a.text(235,19.6,'Bärande delar och grund: enligt konstruktören.',2.2); a.text(235,16.0,'Mått med * tas på plats innan något beställs.',2.2); a.text(235,12.4,'Mät i ritningen bara om mått saknas.',2.2,c=GRA)
    for x,r,v in ((319,'Skala (A3)',a.skala),(355,'Datum',DATUM)): a.text(x,23.4,r,2.1,c=GRA); a.text(x,17.2,v,3.2 if len(v)<9 else 2.9,'S')
    a.text(384,23.4,'Ritning',2.1,c=GRA); a.text(384,14.6,a.nr,6.2,'B'); a.text(355,12.4,f'Blad {n[0]} av {n[1]}',2.2,c=GRA)
def spara(ark,fil):
    c=canvas.Canvas(fil,pageCompression=1); c.setTitle('Dalstigen 17 – arkitektritningar, förfrågningsunderlag'); c.setAuthor(''); c.setSubject('Tillbyggnad och ombyggnad, Överby 6:21, Vaxholm')
    for i,a in enumerate(ark):
        stamp(a,(i+1,len(ark))); c.bookmarkPage(a.nr); c.addOutlineEntry(f'{a.nr}  {a.titel}',a.nr,0); a.pdf(c)
    c.save()
def krockar(a):
    """Texts that overlap each other or leave the frame."""
    from shapely.strtree import STRtree
    g=[b for b,_ in a.bb]; T=STRtree(g); ut=[]
    for i,q in enumerate(g):
        for j in T.query(q):
            if j>i and q.intersection(g[j]).area>.12: ut.append((a.nr,a.bb[i][1][:34],a.bb[j][1][:34],tuple(round(v) for v in q.centroid.coords[0])))
        x0,y0,x1,y1=q.bounds
        if x0<10.8 or x1>409.2 or y1>286.4 or y0<10.6: ut.append((a.nr,'UTANFÖR',a.bb[i][1][:40],(round(x0),round(y0))))
    return ut
