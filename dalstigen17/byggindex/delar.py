# Counts panels, skirtings, doors and windows by recording the calls that build the house and the furniture
import sys, json, collections; sys.path.insert(0,'.')
import lib, house as H, furn as F
lib.WEB[0]=True; P=collections.defaultdict(float); S=collections.defaultdict(float); D=[]; W=[]
o1,o2,o3,o4=H.wainscot,H.skirting,H.door,H.window
def wa(axis,c,sg,a,b,z0,h,m,ops=(),**k):
    A=(b-a)*h-sum(max(0,min(b,q[1])-max(a,q[0]))*max(0,min(z0+h,q[3])-max(z0,q[2])) for q in ops); P[lib.STATE['layer'],m]+=A; return o1(axis,c,sg,a,b,z0,h,m,ops,**k)
def sk(axis,c,sg,a,b,z0,m,ops=(),**k): S[lib.STATE['layer']]+=(b-a)-sum(q[1]-q[0] for q in ops); return o2(axis,c,sg,a,b,z0,m,ops,**k)
def do(axis,d0,d1,u0,u1,h,m,*a,**k): D.append((lib.STATE['layer'],axis,round(d0,2),round(u0,2),round(u1-u0,2),h,m,'skjut' if k.get('slide') is not None else '')); return o3(axis,d0,d1,u0,u1,h,m,*a,**k)
def wi(axis,c,sg,th,u0,u1,z0,z1,**k): W.append((lib.STATE['layer'],axis,round(c,2),round(u1-u0,2),round(z1-z0,2),'dörr' if k.get('door') else '',k.get('nsash',2))); return o4(axis,c,sg,th,u0,u1,z0,z1,**k)
for m in (H,F):
    for n,f in dict(wainscot=wa,skirting=sk,door=do,window=wi).items():
        if hasattr(m,n): setattr(m,n,f)
H.build(); F.build()
print('PANEL m2',{f'{a}|{b}':round(v,1) for (a,b),v in P.items()}); print('SOCKLAR m',{k:round(v,1) for k,v in S.items()}); print('DÖRRAR'); [print(' ',d) for d in D]; print('FÖNSTER'); [print(' ',w) for w in W]
