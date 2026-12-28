# geometry of the fitted kitchen and wet rooms (v2/furn.py) on top of the house
import geo, lib; from lib import layer
import furn
def bygg():
    n=len(geo.TRI)
    basin=furn.basin       # bath 04: washbasin 130 mm further west, or the mirror covers the window casing
    furn.basin=lambda x,*a,**k: basin(1.62 if x==1.75 else x,*a,**k)
    with layer('F_old'): furn.kitchen(); furn.forhall()
    furn.basin=basin
    with layer('F_up'): furn.shower()
    with layer('F_new'):
        furn.hall()
        with lib.at(0,-5.8,0): furn.skapvagg(1.10,5.80)
    return geo.TRI
if __name__=='__main__':
    import collections; from PIL import Image, ImageDraw; geo.bygg(); n=len(geo.TRI); bygg(); print(len(geo.TRI)-n,sum(len(t[2]) for t in geo.TRI[n:])); print(collections.Counter(t[1] for t in geo.TRI[n:]).most_common(80))
    for nm,r,u,v,d in (('K1','S',(5.2,8.73),(0,2.35),(3.75,5.6)),('K2','N',(-7.7,-5.1),(0,1.1),(-3.7,-2.9)),('K3','W',(-4.1,-.17),(0,2.35),(8.0,8.95)),('D1','N',(-9.1,-6.05),(2.88,5.3),(10.55,12.2)),('D2','S',(6.05,9.1),(2.88,5.3),(-11.7,-10.3)),('T1','N',(-9.1,-6.05),(0,2.5),(10.7,12.2))):
        S,im=geo.vy(geo.TRI,r,*u,*v,px=.0025,djup=d,farg=lambda m:(.95,.95,.93)); I=Image.fromarray(im).resize((im.shape[1],im.shape[0])); K=I.width/(u[1]-u[0]); D=ImageDraw.Draw(I)
        for a,b,c,e in S: D.line([((a-u[0])*K,(v[1]-b)*K),((c-u[0])*K,(v[1]-e)*K)],fill=(20,20,20),width=1)
        I.save(f'ut/m_{nm}.png'); print(nm,len(S),I.size)
