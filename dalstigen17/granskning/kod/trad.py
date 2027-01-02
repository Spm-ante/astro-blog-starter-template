# trees read from the leaning aerial photo: seen crown centre (px in the 1800 px image), crown radius px, height m. Tops lean 0.56 m per m towards the image's left.
from lage import *
LUT=np.array([-18.3,4.0])/33.5*0.56/ .56   # px displacement per metre height at 37.4 px/m -> about -18 px, +4 px
SEDDA=[(1180,900,115,12),(1290,980,70,10),(1170,1240,85,14),(1285,1170,110,15),(1400,1290,130,16),(1280,1420,110,15),(1460,1430,100,15),(1330,1630,110,15),(1450,1640,100,15),(1520,1760,110,15),(640,1560,70,13),(720,1710,110,14),(590,1660,80,13),
 (140,1000,85,15),(270,1040,85,15),(390,1050,60,14),(80,1150,120,17),(200,1130,110,17),(330,1150,70,14),(90,1390,120,17),(110,1570,130,17),(230,1700,130,17),(60,1300,90,16),
 (420,350,90,12),(400,450,100,12),(520,520,100,12),(590,600,75,11),(840,400,60,7),(330,300,80,12),(230,60,120,15),(600,80,120,15),(740,60,100,15),(560,180,90,14),(1200,60,80,12),
 (1690,720,90,11),(1700,860,90,11),(1790,860,80,11),(1770,990,80,12),(1790,1200,90,14),(1790,350,60,8),(1690,1290,90,14),(1660,1500,100,14)]
def till_modell(u,v): a,b=u-828.,v-730.; return (a*32.5+b*18.4)/1395,(a*18.4-b*32.5)/1395
TR=[]
for u,v,r,h in SEDDA:
    c=.62*h; x,y=till_modell(u+18.3*c,v-4.0*c); g=float(z(x,y)); g=g if np.isfinite(g) else 0.; TR.append((x,y,r/37.4,h,g))
TR=np.array(TR)
def tradsol(P_,v,T_=TR,slapp=.3):   # share of sun that gets through the crowns (ellipsoids from 35 % to 100 % of the height)
    ut=np.ones(len(P_))
    for x,y,r,h,g in T_:
        c=np.array([x,y,g+.67*h]); s=np.array([r,r,.33*h]); o=(P_-c)/s; w=v/s; A=w@w; B=o@w; C=(o*o).sum(1)-1; D=B*B-A*C; t=(-B+np.sqrt(np.clip(D,0,None)))/A; ut*=np.where((D>0)&(t>0),slapp,1)
    return ut
if __name__=='__main__':
    from PIL import Image,ImageDraw
    I=Image.open('hamtat/orto-nara.png').convert('RGB'); A=np.clip(np.asarray(I)/255.,0,1)**.55
    n=300; U,V=np.meshgrid((np.arange(n)+.5)*6,(np.arange(n)+.5)*6); X,Y=till_modell(U,V); Zg=z(X,Y); Zg=np.where(np.isfinite(Zg),Zg,0); Q=np.stack([X.ravel(),Y.ravel(),Zg.ravel()+.1],1)
    lum=A.mean(2).reshape(n,6,n,6).mean((1,3)); 
    for el in (36,40,44,48):
        v=vec(239,el); s=tradsol(Q,v)*(~skugga(Q,v,[GAMLA])); s=s.reshape(n,n)
        m=(U>560)&(U<1700)&(V>150)&(V<1500)   # open ground and shade near the house
        print(el,'överensstämmelse',round(float(((s>.6)==(lum>.42))[m].mean()),3))
    v=vec(239,42); s=(tradsol(Q,v)*(~skugga(Q,v,[GAMLA]))).reshape(n,n); S=Image.fromarray((s*255).astype('uint8')).resize((900,900)); O=Image.new('RGB',(1800,900)); O.paste(Image.fromarray((A*255).astype('uint8')).resize((900,900)),(0,0)); O.paste(Image.merge('RGB',[S,S,S]),(900,0)); d=ImageDraw.Draw(O)
    def px(x,y): return (828+32.5*x+18.4*y)/2,(730+18.4*x-32.5*y)/2
    for q in ([(0,0),(8.9,0),(8.9,5.5),(0,5.5)],[tuple(g) for g in T.GRANS]):
        for k in (0,900): u=[(px(*p)[0]+k,px(*p)[1]) for p in q]; d.line(u+[u[0]],fill='red',width=2)
    for x,y,r,h,g in TR: a,b=px(x,y); R=r*37.4/2; d.ellipse([a+900-R,b-R,a+900+R,b+R],outline='lime')
    O.save('trad.jpg',quality=85); print('träd inom 3 m från', {n_:[(round(float(t[0]),1),round(float(t[1]),1)) for t in TR if box(*b).distance(__import__('shapely').geometry.Point(t[0],t[1]))<3] for n_,b in dict(A=(.8,-12.3,9.4,-5.5),B=(-1.8,-10.4,5,-1.8),C=(-10.6,1.5,-2,8.3),D=(10.4,-3,16.2,7)).items()})
