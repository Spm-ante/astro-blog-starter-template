from lage import *
r=[]
G=box(0,0,8.9,5.5); F=box(2.9,5.5,6.1,7.7)
for ax,(w,d) in (('x',(8.6,6.8)),('y',(6.8,8.6)),('x',(10,5.8)),('y',(5.8,10))):
    for x0 in np.arange(-16,22,.5):
        for y0 in np.arange(-24,16,.5):
            q=box(x0,y0,x0+w,y0+d)
            if not OK.contains(q): continue
            a=q.distance(G)
            if a<1.5 or a>8: continue
            s=schakt(x0,y0,x0+w,y0+d); r.append((s[0],s[1],s[2],ax,w,d,x0,y0,a,P.exterior.distance(q)))
print(len(r),'lägen'); 
for ax,w in (('x',8.6),('y',6.8),('x',10),('y',5.8)):
    q=[k for k in r if k[3]==ax and k[4]==w]; q.sort(key=lambda k:k[0]*1.0+k[1]*.35); vald=[]
    for k in q:
        if all(abs(k[6]-v[6])+abs(k[7]-v[7])>4 for v in vald): vald.append(k)
        if len(vald)>=7: break
    for k in vald:
        x0,y0=k[6],k[7]; H=[GAMLA,hus(x0,y0,x0+k[4],y0+k[5],5.05,7.45,ax)]; u=soltim(rut(1,8,-5,-.6,.1),H); print(ax,k[4],'x',k[5],'x0',x0,'y0',y0,f'schakt {k[0]:.0f} fyll {k[1]:.0f} hogst {k[2]:+.1f} avst {k[8]:.1f} grans {k[9]:.1f}  gårdssol mar {u["mar"][0]} jun {u["jun"][0]} okt {u["okt"][0]}')
