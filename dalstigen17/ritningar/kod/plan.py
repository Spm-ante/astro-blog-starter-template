# Plan views. Every function draws in model metres into a view, det=False for 1:100.
from rit import *; import hus as h; from hus import H, B, U
NYF='#444c48'; GAF='#c9cdca'; INR='#5f6763'
def dorr(v,gang,mot,opp,w=.18,blad=True,c=INK,lay='DORR'):
    """gang = hinge point, mot = strike point, opp = unit vector the leaf opens towards."""
    g,m,o=(np.array(q,float) for q in (gang,mot,opp)); b=np.linalg.norm(m-g); a0=math.degrees(math.atan2(*(m-g)[::-1])); a1=math.degrees(math.atan2(*o[::-1])); d=(a1-a0+180)%360-180
    v.line(tuple(g),tuple(g+o*b),w=.3 if blad else w,c=c,lay=lay); v.arc(g[0],g[1],b,a0,a0+d,w=.13,c=c,lay=lay)
def fon(v,axis,ute,inne,a,b,bagar=2,dash=None,w=.18,smyg=True):
    """Window in a wall: outer face, inner face, jambs, frame and glass."""
    R=(lambda u0,u1,d0,d1,**k:v.rect(u0,u1,d0,d1,**k)) if axis=='x' else (lambda u0,u1,d0,d1,**k:v.rect(d0,d1,u0,u1,**k)); L=lambda u0,d0,u1,d1,**k:v.line(*(((u0,d0),(u1,d1)) if axis=='x' else ((d0,u0),(d1,u1))),**k)
    s=1 if inne>ute else -1; f0,f1=ute+s*.03,ute+s*min(.145,abs(inne-ute)-.02); k=dict(lay='FONSTER',dash=dash)
    L(a,ute,b,ute,w=.13,**k); L(a,inne,b,inne,w=.13,**k); L(a,ute,a,inne,w=w,**k); L(b,ute,b,inne,w=w,**k); R(a,b,min(f0,f1),max(f0,f1),w=.13,**k); g=(f0+f1)/2; L(a,g,b,g,w=.3,**k)
    for i in range(1,bagar): u=a+(b-a)*i/bagar; R(u-.03,u+.03,min(f0,f1),max(f0,f1),w=.13,**k)
def inr(v,*q,**k): k.setdefault('w',.13); k.setdefault('c',INR); [v.rect(*r,lay='INREDNING',**k) for r in q]
def sang(v,x0,x1,y0,y1,huvud,n=1):
    inr(v,(x0,x1,y0,y1)); t=.36
    if huvud in 'SN':
        a,b=(y0+.06,y0+t) if huvud=='S' else (y1-t,y1-.06); w=(x1-x0-.12)/n; [inr(v,(x0+.06+k*w+.02,x0+.06+(k+1)*w-.02,a,b)) for k in range(n)]; yy=y0+.62 if huvud=='S' else y1-.62; v.line((x0,yy),(x1,yy),w=.13,c=INR,lay='INREDNING')
    else:
        a,b=(x0+.06,x0+t) if huvud=='V' else (x1-t,x1-.06); w=(y1-y0-.12)/n; [inr(v,(a,b,y0+.06+k*w+.02,y0+.06+(k+1)*w-.02)) for k in range(n)]; xx=x0+.62 if huvud=='V' else x1-.62; v.line((xx,y0),(xx,y1),w=.13,c=INR,lay='INREDNING')
def garderob(v,x0,x1,y0,y1,n,lage):
    inr(v,(x0,x1,y0,y1),w=.18)
    for k in range(1,n):
        if x1-x0>y1-y0: u=x0+(x1-x0)*k/n; v.line((u,y0),(u,y1),w=.09,c=INR,lay='INREDNING')
        else: u=y0+(y1-y0)*k/n; v.line((x0,u),(x1,u),w=.09,c=INR,lay='INREDNING')
    if x1-x0>y1-y0: m=(y0+y1)/2; v.line((x0+.04,m),(x1-.04,m),w=.09,c=INR,dash='kort',lay='INREDNING')
    else: m=(x0+x1)/2; v.line((m,y0+.04),(m,y1-.04),w=.09,c=INR,dash='kort',lay='INREDNING')
def wc(v,x,y,rikt):   # x,y = middle of the wall edge, rikt = direction into the room
    d=dict(S=(0,-1),N=(0,1),V=(-1,0),O=(1,0))[rikt]; n=(-d[1],d[0]); Q=lambda a,b:(x+d[0]*a+n[0]*b,y+d[1]*a+n[1]*b); v.poly([Q(0,-.19),Q(.17,-.19),Q(.17,.19),Q(0,.19)],.13,INR,VIT,lay='INREDNING')
    v.poly([Q(.40+.25*math.cos(t)*(1.15 if math.cos(t)>0 else 1),.18*math.sin(t)) for t in np.linspace(0,2*math.pi,24,endpoint=False)],.13,INR,VIT,lay='INREDNING')
def handfat(v,x,y,rikt,b=.6,d=.44):
    dd=dict(S=(0,-1),N=(0,1),V=(-1,0),O=(1,0))[rikt]; n=(-dd[1],dd[0]); Q=lambda a,c:(x+dd[0]*a+n[0]*c,y+dd[1]*a+n[1]*c); v.poly([Q(0,-b/2),Q(d,-b/2),Q(d,b/2),Q(0,b/2)],.13,INR,VIT,lay='INREDNING'); q=Q(d*.53,0); v.circ(*q,.16,.13,INR,lay='INREDNING')
def brunn(v,x,y): v.circ(x,y,.055,.13,INK,lay='VVS'); v.line((x-.055,y),(x+.055,y),w=.09,lay='VVS'); v.line((x,y-.055),(x,y+.055),w=.09,lay='VVS')
def stolar(v,q,r=.2): [v.circ(x,y,r,.09,INR,lay='INREDNING') for x,y in q]
def riktpil(v,*p,t='UPP',c=INK,h=2.1,off=(0,0)):
    v.line(*p,w=.18,c=c,lay='TRAPPA'); a,b=np.array(p[-2]),np.array(p[-1]); d=(b-a)/np.linalg.norm(b-a); n=np.array([-d[1],d[0]]); s=1.6/v.k; v.poly([tuple(b),tuple(b-d*s*1.5+n*s*.6),tuple(b-d*s*1.5-n*s*.6)],None,fill=c,lay='TRAPPA'); v.circ(*p[0],.45/v.k,.18,c,VIT,lay='TRAPPA')
# ---------------- new house, entrance floor
def skap_vagg(v):
    X0,X1,d=1.10,5.80,.60; N0,N1=(X0+X1)/2-.55,(X0+X1)/2+.55; y=-5.8
    for a,b in ((X0,N0),(N1,X1)): garderob(v,a,b,y-d,y,3,'N')
    inr(v,(N0,N1,y-d-.025,y),w=.13)
def trappa_ny(v,plan):
    x0,y0,y1=7.2,-6.7,-5.8; T=dict(lay='TRAPPA')
    if plan=='E':
        for k in range(1,4): v.line((x0+.25*k,y0),(x0+.25*k,y1),w=.18,**T)
        v.line((x0,y1),(x0,y0),(8.2,y0),w=.25,**T); v.line((8.2,y0),(8.2,y1),w=.18,**T); v.line((8.2,y0),(9.1,y0),w=.18,**T); v.line((8.19,y0),(8.19,-7.42),w=.25,**T); v.line((8.23,y0),(8.23,-7.42),w=.13,**T)
        for k in range(1,3): v.line((8.23,y0-.25*k),(9.1,y0-.25*k),w=.18,**T)
        v.line((8.08,-7.62),(8.52,-7.46),(8.60,-7.62),(8.72,-7.32),(8.80,-7.40),(9.1,-7.29),w=.18,**T)
        for k in range(3,11): v.line((8.23,y0-.25*k),(9.1,y0-.25*k),w=.13,dash='kort',c=GRA,**T)
        v.line((8.19,-7.62),(8.19,-9.2),w=.25,**T); v.line((8.23,-7.62),(8.23,-9.2),w=.13,**T); v.line((8.19,-9.2),(9.1,-9.2),w=.25,**T); v.line((8.17,-9.12),(8.17,-8.42),w=.35,c=INR,**T); v.line((8.17,-8.36),(8.17,-7.66),w=.35,c=INR,**T)
        riktpil(v,(7.32,-6.25),(8.65,-6.25),(8.65,-7.2))
        for x,y in ((7.18,-6.7),(8.209,-6.7)): v.rect(x-.045,x+.045,y-.045,y+.045,w=.25,fill=VIT,lay='TRAPPA')
    else:
        for k in range(1,4): v.line((7.70+.25*(k-1),y0),(7.70+.25*(k-1),y1),w=.13,c=GRA,**T) if k>1 else None
        for k in range(0,10): v.line((8.23,y0-.25*k),(9.1,y0-.25*k),w=.18,**T)
        v.line((8.23,-9.2),(9.1,-9.2),w=.25,**T); v.line((8.2,y0),(8.2,-9.2),w=.18,**T); v.line((8.2,y0),(8.2,y1),w=.13,c=GRA,**T); v.line((7.70,y0),(8.2,y0),w=.18,**T)
        riktpil(v,(8.66,-9.32),(8.66,-6.25),(7.86,-6.25),t='NER')
def ny_entre(v,det=True):
    v.geom(h.NY_E,.5 if det else .35,INK,NYF,lay='VAGG_NY'); v.geom(h.IV_E,.35 if det else .25,INK,NYF,lay='VAGG_NY')
    for t,_,w,ax,o in h.FON[:6]:
        lo,hi={'S':(h.NYA,h.IYA),'V':(h.NX0,h.IX0),'Ö':(h.NX1,h.IX1)}[w]; fon(v,ax,lo,hi,o[0],o[1],1 if t=='F05' else 2,dash='kort' if t=='F03' else None)
    for x in (6.0,7.0): v.line((x,h.IYB),(x,h.NYB),w=.18,lay='DORR')
    v.line((6.0,h.NYB),(7.0,h.NYB),w=.13,lay='DORR'); v.line((6.0,h.IYB),(7.0,h.IYB),w=.13,lay='DORR')
    dorr(v,(7.978,-9.65),(7.122,-9.65),(0,1)); v.line((7.1,-9.65),(8.0,-9.65),w=.13,lay='DORR'); v.line((7.1,-9.75),(8.0,-9.75),w=.13,lay='DORR')
    trappa_ny(v,'E'); skap_vagg(v)
    v.line((5.95,-9.65),(5.95,-5.8),w=.13,dash='streck',c=GRA,lay='BALK')
    for a in (5.87,6.03): v.line((a,-9.75),(a,-5.8),w=.13,c=GRA,dash='streck',lay='BALK')
    for x in (2.55,4.05):
        for a in (x-.06,x+.06): v.line((a,-12),(a,-6.4),w=.13,c=GRA,dash='streck',lay='BALK')
    # laundry
    inr(v,(6.13,9.08,-11.985,-11.37),w=.18); [inr(v,(a,a+.6,-11.96,-11.40)) for a in (6.24,6.86)]; [v.circ(a+.3,-11.68,.19,.09,INR,lay='INREDNING') for a in (6.24,6.86)]; inr(v,(7.56,8.06,-11.86,-11.50)); brunn(v,7.45,-11.05)
    inr(v,(6.05,6.22,-10.95,-10.29)); wc(v,6.05,-10.62,'O'); handfat(v,8.60,-9.75,'S',.5,.36)
    if det:
        inr(v,(1.52,3.92,-11.91,-10.99),(1.52,3.92,-11.91,-11.70),(1.52,1.72,-11.91,-10.99),(3.72,3.92,-11.91,-10.99)); inr(v,(2.25,3.25,-10.50,-9.85)); [inr(v,(x-.36,x+.36,-9.52,-8.80)) for x in (1.95,3.75)]; inr(v,(5.60,5.93,-11.90,-9.98)); inr(v,(6.03,6.98,-9.62,-9.30))
        v.circ(3.42,-6.66,.2,.09,INR,lay='INREDNING')
# ---------------- new house, upper floor
def ny_over(v,det=True):
    v.geom(h.NY_O,.5 if det else .35,INK,NYF,lay='VAGG_NY'); v.geom(h.IV_O,.35 if det else .25,INK,NYF,lay='VAGG_NY')
    for t,_,w,ax,o in h.FON[6:12]+[h.FON[3]]:
        lo,hi={'S':(h.NYA,h.IYA),'N':(h.NYB,h.IYB),'V':(h.NX0,h.IX0),'Ö':(h.NX1,h.IX1)}[w]; fon(v,ax,lo,hi,o[0],o[1],1 if t=='F10' else 2)
    trappa_ny(v,'O')
    dorr(v,(4.728,-9.2),(3.972,-9.2),(0,1)); dorr(v,(5.172,-9.2),(5.928,-9.2),(0,1)); dorr(v,(3.75,-9.472),(3.75,-10.228),(-1,0))
    for a,b in ((3.95,4.75),(5.15,5.95)): v.line((a,-9.3),(b,-9.3),w=.13,lay='DORR'); v.line((a,-9.2),(b,-9.2),w=.13,lay='DORR')
    for x in (3.75,3.85): v.line((x,-10.25),(x,-9.45),w=.13,lay='DORR')
    for y in (-10.35,-10.45): v.line((7.2,y),(8.0,y),w=.13,lay='DORR')
    v.rect(6.40,7.24,-10.318,-10.278,w=.25,lay='DORR'); v.line((7.24,-10.298),(8.0,-10.298),w=.13,dash='kort',lay='DORR')
    v.line((h.IX0,h.RY),(8.1,h.RY),w=.13,c=GRA,dash='punkt',lay='BALK')
    for x in (3.75,3.85): v.line((x,-12),(x,-10.45),w=.13,dash='streck',lay='LINJE')
    # built-in and loose fittings
    garderob(v,4.265,4.85,-8.27,-5.87,5,'O'); garderob(v,1.13,2.93,-9.885,-9.30,3,'N'); v.rect(7.70,9.1,-6.74,-5.8,w=.13,dash='kort',c=GRA,lay='INREDNING')
    [dorr(v,(7.65,ya),(7.65,yb),(-1,0),w=.13,c=INR,lay='INREDNING',blad=False) for ya,yb in ((-6.69,-6.26),(-5.83,-6.26))]
    v.line((4.95,-8.01),(8.1,-8.01),w=.13,dash='kort',c=GRA,lay='INREDNING')
    if det:
        sang(v,1.68,3.28,-9.17,-7.14,'S',2); [inr(v,q) for q in ((1.26,1.62,-9.17,-8.81),(3.34,3.70,-9.17,-8.81))]
        sang(v,7.17,8.07,-9.12,-7.13,'S'); inr(v,(5.70,6.98,-6.44,-5.84)); v.circ(6.30,-6.78,.2,.09,INR,lay='INREDNING')
        sang(v,3.94,5.92,-11.94,-11.04,'O'); inr(v,(2.42,3.72,-11.96,-11.36)); v.circ(3.02,-11.05,.2,.09,INR,lay='INREDNING')
        xa,xb=6.06,6.66; [v.line((xa,-7.68+.045*k),(xb,-7.68+.045*k),w=.09,c=INR,lay='INREDNING') for k in (0,)]; inr(v,(xa,xb,-7.99,-7.66)); [v.line((xa,-7.95+.05*k),(xb,-7.95+.05*k),w=.09,c=INR,lay='INREDNING') for k in range(1,6)]
    # shower room
    v.line((6.95,-11.99),(6.95,-11.12),w=.35,c=BLA,lay='INREDNING'); v.line((6.95,-11.12),(6.95,-10.45),w=.13,c=BLA,dash='kort',lay='INREDNING'); v.circ(6.50,-11.65,.115,.13,INR,lay='INREDNING'); brunn(v,6.50,-11.30); inr(v,(8.42,9.08,-12,-11.83)); wc(v,8.72,-12.0,'N'); handfat(v,8.62,-10.45,'S',.84,.44)
    v.line((6.07,-11.98),(6.93,-11.12),w=.09,c=INR,lay='INREDNING'); v.line((6.07,-11.12),(6.93,-11.98),w=.09,c=INR,lay='INREDNING')
# ---------------- existing house
def gamla(v,det=True,ny=True):
    v.geom(h.GA_E,.35 if det else .25,INK,GAF,lay='VAGG_BEF'); v.geom(h.GA_I,.25,INK,GAF,lay='VAGG_BEF')
    for t,_,w,ax,o in h.BEF:
        lo,hi={'S':(0,h.WT),'N':(5.5,5.5-h.WT),'Ö':(8.9,8.9-h.WT)}[w]; fon(v,ax,lo,hi,o[0],o[1])
    dorr(v,(2.88,2.242),(2.88,2.978),(-1,0)); dorr(v,(2.88,5.208),(2.88,4.472),(-1,0))
    for a,b in ((2.22,3.0),(4.45,5.23)): [v.line((x,a),(x,b),w=.13,lay='DORR') for x in (2.88,2.98)]
    # sliding partition
    v.rect(4.9,7.6,.02,.15,w=.13,lay='DORR'); v.rect(4.96,6.25,.035,.075,w=.25,lay='DORR'); v.rect(4.99,6.28,.085,.125,w=.25,lay='DORR'); [v.line((4.9,y),(7.6,y),w=.13,lay='DORR') for y in (0,.17)]
    # inner double door of the old entrance
    dorr(v,(4.13,5.47),(4.53,5.47),(0,1)); dorr(v,(4.93,5.47),(4.53,5.47),(0,1)); [v.line((4.08,y),(4.98,y),w=.13,lay='DORR') for y in (5.33,5.5)]
    # kitchen
    inr(v,(5.38,7.53,4.68,5.33),w=.18); inr(v,(6.575,7.165,4.655,5.22),fill=VIT); inr(v,(5.97,6.57,4.72,5.33)); inr(v,(7.53,8.13,4.70,5.33),(8.13,8.73,4.70,5.33),w=.18); [v.line((a,4.70),(b,5.33),w=.09,c=INR,lay='INREDNING') for a,b in ((7.53,8.13),(8.13,8.73))]
    inr(v,(5.27,7.53,2.25,3.59),w=.18); inr(v,(5.30,7.50,2.56,3.55),dash='kort'); inr(v,(6.0,6.6,2.98,3.47)); [v.circ(x,y,.08,.09,INR,lay='INREDNING') for x in (6.15,6.45) for y in (3.10,3.35)]; stolar(v,((5.7,2.02),(6.4,2.02),(7.1,2.02)),.17)
    inr(v,(8.325,8.73,.335,3.965),w=.18); v.line((8.36,.35),(8.36,3.95),w=.09,c=INR,lay='INREDNING')
    # bath and bedroom
    inr(v,(.17,1.06,3.44,4.30)); v.line((.17,3.44),(1.06,4.30),w=.09,c=INR,lay='INREDNING'); v.line((.17,4.30),(1.06,3.44),w=.09,c=INR,lay='INREDNING'); brunn(v,.62,3.87); wc(v,.95,5.33,'S'); handfat(v,1.62,5.33,'S',.6)
    garderob(v,.20,1.80,2.76,3.32,3,'N')
    if det: sang(v,.32,1.72,.20,2.22,'S',2); [inr(v,(x-.36,x+.36,.48,1.20)) for x in (3.55,4.40)]; v.circ(4.0,1.62,.25,.09,INR,lay='INREDNING')
    # chimney
    v.rect(4.2,4.72,2.95,3.47,w=.13,c=GRA,dash='kort',lay='LINJE')
    # loft stair
    x0,x1=3.022,3.654
    for k in range(0,11): v.line((x0,4.42-.14*k),(x1,4.42-.14*k),w=.13,lay='TRAPPA')
    v.rect(x0,x1,3.02,4.45,w=.25,lay='TRAPPA'); riktpil(v,(3.338,4.36),(3.338,3.12)); v.rect(3.596,3.668,4.45,4.522,w=.25,fill=VIT,lay='TRAPPA'); v.rect(h.H.LX0,h.H.LX1,h.H.LY0,h.H.LY1,w=.13,c=GRA,dash='streck',lay='LINJE')
def forhall(v,det=True):
    v.geom(h.FO_E,.5 if det else .35,INK,NYF,lay='VAGG_NY'); fon(v,'y',h.FX1,h.FX1-.2,h.YDF[0],h.YDF[1])
    a,b=h.YDD; dorr(v,(a+.05,h.FY-.03),(b-.05,h.FY-.03),(0,1)); [v.line((a,y),(b,y),w=.13,lay='DORR') for y in (h.FY,h.FY-.2)]; v.line((a,h.FY-.2),(a,h.FY),w=.18,lay='DORR'); v.line((b,h.FY-.2),(b,h.FY),w=.18,lay='DORR')
    garderob(v,3.10,3.70,5.565,7.435,4,'V'); inr(v,(5.52,5.886,5.60,7.42),w=.18)
    v.line((3.88,h.FY),(3.88,8.63),(5.12,8.63),(5.12,h.FY),w=.18,lay='TRAPPA'); [v.line((3.87,8.63+.27*k),(5.13,8.63+.27*k),w=.18,lay='TRAPPA') for k in (1,2,3)]; [v.line((x,8.63),(x,9.44),w=.18,lay='TRAPPA') for x in (3.87,5.13)]
    for x in (3.945,5.055): v.line((x,h.FY+.03),(x,8.57),w=.35,lay='TRAPPA'); v.rect(x-.045,x+.045,8.525,8.615,w=.18,fill=VIT,lay='TRAPPA')
    riktpil(v,(4.5,9.36),(4.5,8.05))
def loft(v,det=True):
    v.geom(h.GA_L,.35 if det else .25,INK,GAF,lay='VAGG_BEF')
    for x,s in ((0,1),(8.9,-1)): fon(v,'y',x,x+s*h.WT,*h.LUN)
    # sloped ceiling: where the headroom is 1.9 and 1.0 m
    under=lambda y:4.57-abs(y-2.75)*h.T40-h.LH
    for hh in (1.0,1.5): d=(4.57-h.LH-hh)/h.T40; [v.line((.17,y),(8.73,y),w=.13,c=GRA,dash='streck',lay='LINJE') for y in (2.75-d,2.75+d)]
    v.line((.17,2.75),(8.73,2.75),w=.13,c=GRA,dash='punkt',lay='LINJE')
    X0,X1,Y0,Y1=h.H.LX0,h.H.LX1,h.H.LY0,h.H.LY1; v.rect(X0,X1,Y0,Y1,w=.35,lay='TRAPPA'); [v.line((3.022,4.42-.14*k),(3.654,4.42-.14*k),w=.13,lay='TRAPPA') for k in range(1,10)]; riktpil(v,(3.338,2.9),(3.338,4.2),t='NER')
    v.line((X0-.055,Y0-.015),(X0-.055,Y1+.055),(X1+.045,Y1+.055),(X1+.045,Y0-.015),w=.35,lay='TRAPPA')
    for x in (X0-.055,X1+.045): v.rect(x-.035,x+.035,Y0-.05,Y0+.02,w=.18,fill=VIT,lay='TRAPPA')
    n=14; inr(v,(.19,8.71,.86,1.16),w=.18); [v.line((.19+8.52*k/n,.86),(.19+8.52*k/n,1.16),w=.09,c=INR,lay='INREDNING') for k in range(1,n)]
    inr(v,(5.4,6.18,4.02,4.28)) if False else inr(v,(5.4,8.1,4.02,4.28))
    if det: sang(v,.36,2.36,2.15,3.35,'V',2)
    v.rect(4.2,4.72,2.95,3.47,w=.25,c=INK,dash='streck',lay='LINJE')
def vinter(v,det=True):
    for x0,x1 in ((3.63,3.74),(8.66,8.77)): v.rect(x0,x1,-5.5,0,w=.13,c=GRA,lay='LINJE')
    for xg in (3.7,8.7):
        for y in h.VYS: v.rect(xg-h.VB,xg+h.VB,y-h.VB,y+h.VB,w=.35,fill=NYF,lay='VAGG_NY')
        for y0,y1 in ((-.045,0),(-5.5,-5.455)): v.rect(xg-.045,xg+.045,y0,y1,w=.18,fill=VIT,lay='VAGG_NY')
        for i in range(5):
            y1,y0=h.VYS[i]-h.VB,h.VYS[i+1]+h.VB
            if xg<5 and i==2: continue
            for d in (-.012,.012): v.line((xg+d,y0),(xg+d,y1),w=.18,lay='FONSTER')
    for x in h.VSX[1:3]: v.rect(x-h.VB,x+h.VB,h.VYS[0]-h.VB,h.VYS[0]+h.VB,w=.35,fill=NYF,lay='VAGG_NY')
    ya,yb=h.VYS[3]+h.VB,h.VYS[2]-h.VB; m=(ya+yb)/2; dorr(v,(3.665,ya),(3.665,m),(-1,0)); dorr(v,(3.665,yb),(3.665,m),(-1,0)); [v.line((x,ya),(x,yb),w=.13,lay='DORR') for x in (3.655,3.745)]
    if det:
        for x in h.VXS: [v.line((x+d,-5.5),(x+d,0),w=.09,c=GRA,dash='streck',lay='BALK') for d in (-.039,.039)]
        v.line((3.65,-2.75),(8.75,-2.75),w=.13,c=GRA,dash='punkt',lay='BALK')
        inr(v,(7.18,8.10,-3.75,-1.75)); stolar(v,[(x,y) for x in (6.98,8.30) for y in (-3.30,-2.75,-2.20)]); [inr(v,(x-.36,x+.36,-5.12,-4.42)) for x in (4.42,5.45)]; v.circ(4.92,-3.98,.30,.09,INR,lay='INREDNING')
def gard(v):
    v.line((h.NX0-.0,-5.5),(-1.6,-5.5),(-1.6,0),(0,0),w=.13,c=GRA,dash='streck',lay='MARK')
