# scaled figures for the review page; writes SVG strings to fig.json and the photo crop
import os,io,contextlib,json,numpy as np
from trad import *; from orto import *
os.chdir(o+'/../ritning')
with contextlib.redirect_stdout(io.StringIO()): import hus as HU
os.chdir(o)
from shapely.geometry import box as B,Polygon,Point; from shapely.ops import unary_union as U; import shapely
Y0=-4.8; fl=lambda g:shapely.transform(g,lambda c:np.c_[4.9-c[:,1],c[:,0]-.8+Y0])
F={}; R=lambda x0,y0,x1,y1:[(x0,y0),(x1,y0),(x1,y1),(x0,y1)]
# --- photo
X0,Y0p,X1,Y1p=470,330,1370,1130
im=Image.open('hamtat/orto-Ortofoto_0.16.png').convert('RGB').resize((1800,1800),Image.LANCZOS).crop((X0,Y0p,X1,Y1p)); im.resize((1350,1200),Image.LANCZOS).save('sida/orto.jpg',quality=84,progressive=True,optimize=True)
def pp(poly,c,extra=''):
    q=px([p[0] for p in poly],[p[1] for p in poly]); return f'<polygon class="{c}" {extra} points="'+' '.join(f'{a-X0:.0f},{b-Y0p:.0f}' for a,b in q)+'"/>'
def pt(x,y): a=px([x],[y])[0]; return a[0]-X0,a[1]-Y0p
def tx(x,y,t,c=''): a,b=pt(x,y); return f'<text class="{c}" x="{a:.0f}" y="{b:.0f}">{t}</text>'
nD=R(10.4,-4.7,17.2,3.9)
s=f'<svg viewBox="0 0 {X1-X0} {Y1p-Y0p}" role="img" aria-label="Flygfoto över tomten med dagens läge och det nya läget inritade"><image href="orto.jpg" width="{X1-X0}" height="{Y1p-Y0p}" preserveAspectRatio="none"/>'
s+=pp([tuple(p) for p in T.GRANS],'grans')+pp(R(.8,-12.3,9.4,-5.5),'idag')+pp(R(0,0,8.9,5.5),'gam')+pp(R(3.9,-4.0,8.0,0),'glas')+pp(R(8.9,-.2,10.4,1.6),'lank')+pp(nD,'ny')
s+=tx(13.8,-.6,'Nya huset','m')+tx(4.4,2.4,'Lilla huset','m')+tx(5.1,-9.2,'Läget i dag','m')+tx(11,16,'Gräsmattan','m')+'</svg>'; F['foto']=s
# --- plan helpers
def svg(x0,y0,x1,y1,inn,lab,k=50): return f'<svg viewBox="0 0 {(x1-x0)*k:.0f} {(y1-y0)*k:.0f}" role="img" aria-label="{lab}">'+inn+'</svg>'
class Pl:
    def __init__(s,x0,y0,x1,y1,k=50): s.b=(x0,y0,x1,y1); s.k=k; s.u=''
    def p(s,x,y): return (x-s.b[0])*s.k,(s.b[3]-y)*s.k
    def g(s,geo,c):
        for a in getattr(geo,'geoms',[geo]):
            if a.is_empty or a.geom_type!='Polygon': continue
            d=''.join('M'+'L'.join('%.1f %.1f'%s.p(x,y) for x,y in r.coords[:-1])+'Z' for r in [a.exterior,*a.interiors]); s.u+=f'<path class="{c}" fill-rule="evenodd" d="{d}"/>'
        return s
    def l(s,pts,c): s.u+=f'<polyline class="{c}" points="'+' '.join('%.1f,%.1f'%s.p(*q) for q in pts)+'"/>'; return s
    def t(s,x,y,t,c='',a='middle'):
        q=s.p(x,y); rows=t.split('|'); s.u+=f'<text class="{c}" text-anchor="{a}" x="{q[0]:.0f}" y="{q[1]:.0f}">'+''.join(f'<tspan x="{q[0]:.0f}" dy="{0 if i==0 else 1.15}em">{r}</tspan>' for i,r in enumerate(rows))+'</text>'; return s
    def ut(s,lab): return svg(*s.b,s.u,lab,s.k)
R_=lambda n:HU.RUM[n][1]; ar=lambda n:('%.1f'%R_(n).area).replace('.',',')+' m²'
def mitt(g): c=g.representative_point() if not g.contains(g.centroid) else g.centroid; return c.x,c.y
def norr(P,x,y):
    v=np.array([-.4924,.8704]); a=np.array([x,y]); b=a+1.5*v; P.l([a,b],'n'); w=np.array([-v[1],v[0]]); P.l([b-.45*v+.25*w,b,b-.45*v-.25*w],'n'); P.t(*(b+.35*v),'N','s'); return P
# entrance floor, new position
P=Pl(-.6,-5.6,18.0,8.1)
P.g(B(0,0,8.9,5.5),'f').g(fl(HU.N_),'f').g(B(3.9,-4.0,8.0,0),'fg').g(B(8.9,-.1,10.4,1.75),'fl').g(R_('01').buffer(.25,join_style=2),'f')
for g in (B(5.27,2.25,7.53,3.6),B(8.32,1.75,8.73,3.96),B(5.4,4.68,8.73,5.33),B(3.02,3.0,3.68,4.45)): P.g(g,'mo')
P.g(fl(B(1.1,-6.4,5.9,-5.8)),'mo').g(B(5.0,-3.2,6.9,-2.2),'mo')
for n in range(17): x=10.7+3.6*n/16  # stair in the new house
st=fl(B(8.2,-9.5,9.1,-6.7)); st2=fl(B(7.4,-6.7,9.1,-5.8)); P.g(st,'mo').g(st2,'mo')
for i in range(1,11): a=st.bounds; x=a[0]+(a[2]-a[0])*i/11; P.l([(x,a[1]),(x,a[3])],'tr')
P.g(HU.GA_E.difference(B(8.6,.4,8.95,1.4)),'v').g(B(2.88,.17,2.97,5.33).difference(U([B(2.8,4.4,3.05,5.2),B(2.8,2.2,3.05,3.0)])),'v').g(B(.17,3.34,2.88,3.44),'v')
fh=R_('01').buffer(.25,join_style=2).difference(R_('01')).difference(B(3.9,5.2,5.1,5.9)).difference(B(3.9,7.4,4.9,7.9)); P.g(fh,'v')
P.g(fl(U([HU.NY_E,HU.IV_E])),'v')
ytt=B(3.9,-4.0,8.0,0); P.g(ytt.difference(B(3.98,-3.92,7.92,.1)),'vg'); P.g(U([B(8.9,1.55,10.4,1.75),B(8.9,-.1,10.4,.1)]),'v')
for x in (9.3,9.6,9.9): P.l([(x,.1),(x,1.55)],'tr')
for n,t in (('02','Kök och allrum'),('03','Sovrum'),('04','Bad'),('01','Förhall')): P.t(*({'02':(5.0,1.35),'03':(1.5,1.7),'04':(1.5,4.3),'01':(4.4,6.75)}[n]),t+'|'+ar(n),'r')
for n,t,(x,y) in (('07','Vardagsrum',(14.4,-2.1)),('06','Hall',(12.2,1.6)),('08','Tvätt, wc',(15.7,2.1))): P.t(x,y,t+'|'+ar(n),'r')
P.t(5.95,-1.35,'Uterum|16 m²','r').t(9.65,-.55,'Länk','s').t(1.6,-2.4,'Solig gård','s'); norr(P,17.3,5.3); P.l([(-.3,-5.2),(4.7,-5.2)],'n').t(2.2,-5.0,'5 m','s'); F['planD']=P.ut('Entréplan med nya huset öster om lilla huset, i skala')
# upper floor
Q=Pl(10.1,-5.1,17.5,4.2,72)
Q.g(fl(HU.N_),'f').g(st,'mo').g(st2,'mo')
for i in range(1,11): a=st.bounds; x=a[0]+(a[2]-a[0])*i/11; Q.l([(x,a[1]),(x,a[3])],'tr')
Q.g(fl(U([HU.NY_O,HU.IV_O])),'v')
for a in ((2.4,-7.8,3.2,-6.8),(6.0,-7.8,6.8,-6.8)): Q.g(fl(B(*a)),'tf')
for n,t in (('12','Sovrum 1'),('13','Sovrum 2'),('14','Sovrum 3'),('15','Dusch')): x,y=mitt(fl(R_(n))); Q.t(*{'12':(12.4,-3.6),'13':(12.4,-.02),'14':(16.0,-2.6),'15':(16.3,2.0)}[n],t+'|'+ar(n),'r')
F['planU']=Q.ut('Övervåningen, oförändrad plan med två nya takfönster')
# --- section A (along x=6), south to the left
S=Pl(-17,-3.0,9.5,8.6,40)
def sol(P,x,z0,sl,zb): P.l([(x,z0),(x+(z0-zb)/sl,zb)],'so')
gr=[(y,float(z(6,y))) for y in np.arange(-17,9.6,.5)]; hylla=[(y,(-.25 if -12.6<=y<=0 else h)) for y,h in gr]
sl=np.tan(np.radians(30.48))/np.cos(np.radians(29.5)); S.g(Polygon([(-5.5,-.2),(-5.5,5.05),(-8.9,7.45),(-8.9+7.65/sl,-.2)]),'sk')
S.g(Polygon([(-12.3,-.25),(-12.3,5.05),(-8.9,7.45),(-5.5,5.05),(-5.5,-.25)]),'hn').g(Polygon([(-5.5,-.25),(-5.5,3.16),(0,3.16),(0,-.25)]),'gl').g(Polygon([(0,-.25),(0,2.45),(2.75,4.86),(5.5,2.45),(5.5,-.25)]),'hg')
S.g(Polygon([(-5.5,3.16),(-5.5,4.15),(-4.2,3.55),(-1.5,3.4),(0,3.38),(0,3.16)]),'sn')
S.g(Polygon([(-17,-3)]+hylla+[(9.5,-3)]),'ma'); sol(S,-8.9,7.45,sl,-.2); S.l([(-8.9-1.4,7.45+1.4*sl),(-8.9,7.45)],'so')
S.l([(-5.5,2.68),(-12.3,2.68)],'tr').t(-8.9,3.9,'Nya huset','r k').t(-2.75,1.3,'Glasrum','r k').t(2.75,1.3,'Lilla huset','rl').t(-2.6,5.35,'Snön samlas här','r','start').t(-11.1,8.05,'Sol 21 mars','r','end').t(-13.9,.15,'Schakt','r'); F['sekA']=S.ut('Sektion genom dagens förslag. Nya huset skuggar glasrummet och snön samlas på glastaket')
# --- section D (along y=.9)
G=Pl(-4,-3.0,21,8.0,40); gr=[(x,float(z(x,.9))) for x in np.arange(-4,21.1,.5)]
G.g(Polygon([(10.4,-1.95),(10.4,4.51),(13.8,6.91),(17.2,4.51),(17.2,-1.95)]),'hn').g(Polygon([(10.3,-2.2),(10.3,-.7),(17.3,-.7),(17.3,-2.2)]),'gm').g(B(0,-.3,8.9,2.45),'hg').g(Polygon([(-.25,2.45),(-.25,2.6),(0,4.86),(8.9,4.86),(9.15,2.6),(9.15,2.45)]),'tk').g(Polygon([(8.9,-.7),(8.9,2.35),(10.4,2.2),(10.4,-.7)]),'lk')
G.g(Polygon([(-4,-3)]+gr+[(21,-3)]),'ma'); G.l([(8.0,0),(9.3,0),(9.3,-.18),(9.6,-.18),(9.6,-.36),(9.9,-.36),(9.9,-.54),(17.2,-.54)],'go').l([(10.4,2.34),(17.2,2.34)],'tr')
G.t(4.4,1.2,'Lilla huset','rl').t(13.8,3.3,'Nya huset','r k').t(13.8,.7,'Golvet 54 cm lägre','r k').t(9.65,3.15,'Länk','r'); F['sekD']=G.ut('Sektion genom det föreslagna läget. Nya huset följer marken ner åt öster')
# --- small site figures
def liten(ny,gl=None,lk=None,tak='',bort=True,lab=''):
    m=Pl(-13.5,-15.5,21,11.5,10); m.g(Polygon([tuple(p) for p in T.GRANS]).intersection(B(-13.5,-15.5,21,11.5)),'to'); q=B(*ny)
    for t in TR:
        c=Point(t[0],t[1]).buffer(t[2],16).intersection(B(-13.5,-15.5,21,11.5)); b=q.distance(Point(t[0],t[1]))<3.5 and bort; m.g(c,'tb' if b else 'tt')
    m.g(B(0,0,8.9,5.5),'hg').g(B(3.0,5.5,5.6,7.6),'hg')
    if gl: m.g(B(*gl),'gl')
    if lk: m.g(B(*lk),'lk')
    m.g(q,'hn'); return m.ut(lab)
F['lA']=liten((.8,-12.3,9.4,-5.5),(3.6,-5.5,8.75,0),bort=False,lab='Läge A i dag'); F['lA+']=liten((.8,-12.3,9.4,-5.5),None,(3.6,-5.5,8.75,0),bort=False,lab='Läge A med isolerat mellanhus')
F['lB']=liten((-1.8,-10.4,5,-1.8),(5.3,-4,8.9,0),(3,-1.8,4.9,0),lab='Läge B, vinkel'); F['lC']=liten((-10.6,1.5,-2,8.3),(3.9,-4,8,0),(-2,3.4,0,5.2),lab='Läge C, i rad'); F['lD']=liten((10.4,-4.7,17.2,3.9),(3.9,-4,8,0),(8.9,-.1,10.4,1.75),lab='Läge D, öster')
json.dump(F,open('fig.json','w'),ensure_ascii=False); print({k:len(v) for k,v in F.items()})
