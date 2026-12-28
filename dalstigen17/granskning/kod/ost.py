from jam import *
import itertools
def hornmark(b,fg): return [round(float(z(x,y))-fg,2) for x,y in ((b[0],b[1]),(b[2],b[1]),(b[2],b[3]),(b[0],b[3]))]
print('hörn: SV SO NO NV, mark mot golv')
for x0,y0 in itertools.product((10.2,10.4),(-5.0,-4.7,-4.4)):
    b=(x0,y0,x0+6.8,y0+8.6); q=box(*b)
    for fg in (-.36,-.54,-.72,-.9):
        s=schakt(*b,botten=-.65+fg); om=np.array([q.exterior.interpolate(t,normalized=True).coords[0] for t in np.linspace(0,1,60)[:-1]]); m=float(z(om[:,0],om[:,1]).mean())
        print((x0,y0),'golv',fg,'grans %.2f'%P.exterior.distance(q),'schakt %.0f fyll %.0f'%s[:2],'hojd %.2f'%(5.05+fg-m),hornmark(b,fg))
b=(10.4,-4.7,17.2,3.9)
for fg in (-.54,-.72):
    H=[GAMLA,hus(*b,5.05+fg,7.45+fg,'y')]; q=box(*b); TT=np.array([t for t in TR if q.distance(Point(t[0],t[1]))>=3.5]); print('träd bort',[tuple(np.round(t[:2],1)) for t in TR if q.distance(Point(t[0],t[1]))<3.5])
    for n,p,v in (('glasrum',rut(3.9,8.0,-4.2,-.3,.6,4),None),('uteplats',rut(-1.5,3.2,-5.2,-.6,.6,4),None),('gräsmatta',rut(5,14,10,20,-1.5,5),None),('köksfönster S',KOKF,(0,-1,0)),('köksfönster Ö',np.array([(8.96,y,1.4) for y in (1.9,2.4,3.0,3.5)]),(1,0,0)),('vardagsrum S',np.array([(x,-4.76,.9) for x in (11.6,13,15,16.2)]),(0,-1,0)),('vardagsrum Ö',np.array([(17.26,y,.9) for y in (-3,-2,-1)]),(1,0,0))): print('  ',n.ljust(14),sol(p,H,TT,v))
for fg,b,a in ((0,ALT['A']['ny'],'x'),):
    H=[GAMLA,hus(*b,5.05,7.45,a)]; print('A',[(n,sol(p,H,TR,v)) for n,p,v in (('köksfönster Ö',np.array([(8.96,y,1.4) for y in (1.9,2.4,3.0,3.5)]),(1,0,0)),('gräsmatta',rut(5,14,10,20,-1.5,5),None))])
