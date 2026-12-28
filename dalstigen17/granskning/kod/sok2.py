from alt import *
import itertools
VG=(3.6,-4.5,8.75,0); VP=rut(3.9,8.45,-4.2,-.3,.1,4)
def prova(b,ax,fg,v=VP):
    q=box(*b)
    if not OK.covers(q): return None
    s=schakt(*b,botten=-.65+fg); om=np.array([q.exterior.interpolate(t,normalized=True).coords[0] for t in np.linspace(0,1,60)[:-1]]); m=float(z(om[:,0],om[:,1]).mean()); H=[GAMLA,hus(*b,5.05+fg,7.45+fg,ax)]; g=soltim(v,H,dagar=('mar','jun','okt')); return s[0],s[1],s[2]-fg,5.05+fg-m,g['mar'][0],g['jun'][0],g['okt'][0]
def skriv(t,L,n=8):
    print(t); L.sort(key=lambda k:k[0])
    vald=[]
    for k in L:
        if all(abs(k[1][0]-w[1][0])+abs(k[1][1]-w[1][1])+3*abs(k[2]-w[2])>1.2 for w in vald): vald.append(k)
        if len(vald)>=n: break
    for p,b,fg,r in vald: print('  ',tuple(round(float(x),1) for x in b),f'golv {fg:+.2f} schakt {r[0]:.0f} fyll {r[1]:.0f} hogst mark {r[2]:+.1f} hojd {r[3]:.2f} grans {P.exterior.distance(box(*b)):.1f} sol mar {r[4]} jun {r[5]} okt {r[6]}')
for (w,d,ax) in ((6.8,8.6,'y'),(5.8,10,'y')):
    L=[]
    for x0,y0,fg in itertools.product(np.arange(10.4,13,.5),np.arange(-5,6,1.),(-1.44,-1.26,-1.08,-.9,-.72,-.54,-.36)):
        b=(x0,y0,x0+w,y0+d)
        if y0+d<1.6: continue
        r=prova(b,ax,fg)
        if r and r[3]<5.7: L.append((r[0]+.6*r[1]-2.0*r[4],b,fg,r))
    skriv(f'Öster {w}x{d}',L)
for (w,d,ax) in ((6.8,8.6,'y'),(5.8,10,'y')):
    L=[]
    for x0,y1,fg in itertools.product(np.arange(-3,1.1,.4),(-1.5,-1.8,-2.2,-2.6),(0,.18,.36,.54)):
        b=(x0,y1-d,x0+w,y1); r=prova(b,ax,fg,rut(5.8,8.6,-4.2,-.3,.1,4))
        if r: L.append((r[0]+.6*r[1]-2.0*r[4],b,fg,r))
    skriv(f'Vinkel {w}x{d}',L)
for (w,d,ax) in ((8.6,6.8,'x'),(10,5.8,'x')):
    L=[]
    for x1,y0,fg in itertools.product((-1.6,-2,-2.5,-3),np.arange(-2,5,.5),(0,.18,.36,.54)):
        b=(x1-w,y0,x1,y0+d); r=prova(b,ax,fg)
        if r: L.append((r[0]+.6*r[1]-2.0*r[4],b,fg,r))
    skriv(f'Rad {w}x{d}',L)
L=[]
for y0,fg in itertools.product((-12.3,-11.8,-11.3,-10.8),(0,.18,.36,.54)):
    r=prova((.8,y0,9.4,y0+6.8),'x',fg); 
    if r: L.append((y0,(.8,y0,9.4,y0+6.8),fg,r))
skriv('Söder, dagens',L,16)
