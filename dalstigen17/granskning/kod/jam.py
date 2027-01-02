from trad import *
from shapely.geometry import Point
ALT={
 'A':dict(ny=(.8,-12.3,9.4,-5.5),ax='x',fg=0.,vint=(3.6,-5.5,8.75,0),ute=(-1.5,3.2,-5.2,-.6),fon=[((x,-12.36,1.3),(0,-1,0)) for x in (2.4,3.3,4.2)]+[((.74,y,1.4),(-1,0,0)) for y in (-10.6,-7.2)]),
 'B':dict(ny=(-1.8,-10.4,5.,-1.8),ax='y',fg=.18,vint=(5.9,-4.2,8.9,0),ute=(5.6,10,-9.5,-5),fon=[((x,-10.46,1.5),(0,-1,0)) for x in (0,1.,2.)]+[((5.06,y,1.5),(1,0,0)) for y in (-9.5,-7)]),
 'C':dict(ny=(-10.6,1.5,-2.,8.3),ax='x',fg=.36,vint=(3.6,-4.2,8.75,0),ute=(-2,3.2,-5.2,-.6),fon=[((x,1.44,1.7),(0,-1,0)) for x in (-9,-8,-7)]+[((-10.66,y,1.7),(-1,0,0)) for y in (3,6)]),
 'D':dict(ny=(10.4,-3.,16.2,7.),ax='y',fg=-.72,vint=(3.6,-4.2,8.75,0),ute=(-1.5,3.2,-5.2,-.6),fon=[((x,-3.06,.6),(0,-1,0)) for x in (12,13.3,14.6)]+[((16.26,y,.6),(1,0,0)) for y in (-1,1.5)]),
}
def sol(P_,H,TT,vand=None):
    hz=np.array([horisont(p) for p in P_]); r={}
    for d in ('mar','maj','jun','sep'):
        s=k=0
        for h,az,el in SOL[d]:
            v=vec(az,el)
            if vand is not None and v@np.array(vand)<.05: continue
            f=float(((~skugga(P_,v,H))*(hz[:,int(round(az/5))%72]<el)*tradsol(P_,v,TT)).mean()); s+=.25*f; k+=.25*f if h>=16 else 0
        r[d]=(round(s,1),round(k,1))
    return r
if __name__=='__main__':
    for n,a in ALT.items():
        b=a['ny']; q=box(*b); H=[GAMLA,hus(*b,5.05+a['fg'],7.45+a['fg'],a['ax'])]; bort=[t for t in TR if q.distance(Point(t[0],t[1]))<3.5]; TT=np.array([t for t in TR if q.distance(Point(t[0],t[1]))>=3.5]); s=schakt(*b,botten=-.65+a['fg']); v=a['vint']; u=a['ute']
        print(n,'ok',OK.covers(q),'grans %.1f'%P.exterior.distance(q),'schakt %.0f fyll %.0f'%s[:2],'träd bort',len(bort))
        for nn,r in (('glasrum',sol(rut(v[0]+.3,v[2]-.3,v[1]+.3,v[3]-.3,.6,4),H,TT)),('uteplats',sol(rut(u[0],u[1],u[2],u[3],.6,4),H,TT)),('köksfönster',sol(KOKF,H,TT,(0,-1,0)))): print('   ',nn.ljust(12),r)
        S_=[a_ for a_ in a['fon'] if a_[1]==(0,-1,0)]; print('    vardagsrum s ',sol(np.array([k[0] for k in S_]),H,TT,(0,-1,0)))
        w=a['fon'][-1][1]; print('    vardagsrum sida',w,sol(np.array([k[0] for k in a['fon'] if k[1]==w]),H,TT,w))
    H=[GAMLA]; print('utan nytt hus: glasrum',sol(rut(3.9,8.4,-5.2,-.3,.6,4),H,TR)); print('gräsmattan',sol(rut(6,15,11,20,-1.5,4),H,TR))
    gr=[(-8.1,-5.9),(-12.4,-1.5)]
    from shapely.geometry import LineString
    print('till grannens byggnad',{n:round(box(*a['ny']).distance(LineString(gr)),1) for n,a in ALT.items()})
