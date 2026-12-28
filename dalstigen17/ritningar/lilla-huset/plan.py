# three proposals for the small house: entrance hall, loft stair, fridge/freezer. Plans to scale, north up.
import math
S=104; INK='#22302a'; GR='#8d968f'; PA='#f6f4ee'; HALL='#f0dcae'; ST='#e6b9a3'; KY='#a9cfe0'; FO='#c5d3b8'; FX='#e9e7df'
class P:
    def __init__(s,ytop,ybot,title,sub,extra=0,W=1120):
        s.o=[]; s.W=W; s.ox=92; s.oy=150; s.yt=ytop; s.H=s.oy+(ytop-ybot)*S+30+extra
        s.T(56,62,title,34,700,'start'); s.T(56,100,sub,23,400,'start','#55605a')
    def X(s,x): return s.ox+(x+.0)*S
    def Y(s,y): return s.oy+(s.yt-y)*S
    def T(s,x,y,t,z=21,w=400,a='middle',f=INK): s.o.append(f'<text x="{x:.0f}" y="{y:.0f}" font-size="{z}" font-weight="{w}" text-anchor="{a}" fill="{f}">{t}</text>')
    def L(s,x,y,*r,z=21,w=600,a='middle',f=INK):   # label in plan coordinates, further lines lighter
        for k,t in enumerate(r): s.T(s.X(x),s.Y(y)+k*(z+4)+z*.35,t,z if k==0 else z-2,w if k==0 else 400,a,f)
    def R(s,x0,x1,y0,y1,f='none',st='none',sw=1.5,d=''): s.o.append(f'<rect x="{s.X(x0):.1f}" y="{s.Y(y1):.1f}" width="{(x1-x0)*S:.1f}" height="{(y1-y0)*S:.1f}" fill="{f}" stroke="{st}" stroke-width="{sw}" {d}/>')
    def Ln(s,p,st=INK,sw=1.5,d=''): s.o.append('<polyline points="'+' '.join(f'{s.X(x):.1f},{s.Y(y):.1f}' for x,y in p)+f'" fill="none" stroke="{st}" stroke-width="{sw}" {d}/>')
    def door(s,hx,hy,ax,ay,w,sw=1):   # hinge, closed direction (ax,ay) and swing side +1/-1
        bx,by=(-ay*sw,ax*sw); s.Ln([(hx,hy),(hx+bx*w,hy+by*w)],INK,2.5)
        a0=math.atan2(ay,ax); s.Ln([(hx+w*math.cos(a0+sw*t*math.pi/24),hy+w*math.sin(a0+sw*t*math.pi/24)) for t in range(13)],GR,1.2)
    def arrow(s,p,c=INK):
        s.Ln(p,c,2.5); (x0,y0),(x1,y1)=p[-2:]; a=math.atan2(y1-y0,x1-x0)
        s.Ln([(x1-.13*math.cos(a-.5),y1-.13*math.sin(a-.5)),(x1,y1),(x1-.13*math.cos(a+.5),y1-.13*math.sin(a+.5))],c,2.5)
    def save(s,n): open(n,'w').write(f'<body style="margin:0"><svg xmlns="http://www.w3.org/2000/svg" width="{s.W}" height="{s.H:.0f}" style="background:#fff;font-family:Inter,Helvetica,Arial,sans-serif;display:block">'+''.join(s.o)+'</svg>'); print(n,s.W,round(s.H))
def house(p,bed=(2.22,3.0),bath=(4.45,5.23),isl=0.0,seat=True):
    R=p.R; R(0,8.9,0,5.5,INK); R(.17,2.88,.17,3.34,PA); R(.17,2.88,3.44,5.33,PA); R(2.98,8.73,.17,5.33,PA)
    for a in ((1.26,2.14,0,.17),(2.04,2.76,5.33,5.5),(6.69,7.46,5.33,5.5),(8.73,8.9,1.61,2.61),(8.73,8.9,2.72,3.78)): R(*a,'#dcecf1',INK,1)
    R(4.9,7.6,0,.17,'#fff'); p.Ln([(4.9,.06),(6.28,.06)],INK,3); p.Ln([(4.95,.12),(6.33,.12)],INK,3); R(4.08,4.98,5.33,5.5,'#fff')
    for a,b in (bed,bath): R(2.88,2.98,a,b,'#fff')
    # winter garden hint
    R(3.7,8.7,-.62,0,'#eef5f2',GR,1); p.L(6.2,-.33,'Vinterträdgård',z=20,w=400,f='#55605a')
    # bath
    R(.17,1.05,3.44,4.30,'#fff',GR); p.Ln([(.17,3.44),(1.05,4.30)],GR,1); R(.76,1.14,4.75,5.31,'#fff',GR); R(1.45,2.05,4.93,5.31,'#fff',GR)
    # kitchen
    R(5.4,8.73,4.72,5.33,FX,GR); R(6.86,7.44,4.82,5.26,'#fff',GR); R(5.57-isl,7.83-isl,2.25,3.59,FX,GR); R(6.3-isl,6.9-isl,2.98,3.47,'#fff',GR)
    for x in (6.0,6.7,7.4): p.o.append(f'<circle cx="{p.X(x-isl):.1f}" cy="{p.Y(2.05):.1f}" r="{.17*S:.1f}" fill="#fff" stroke="{GR}"/>')
    p.L(7.35-isl,2.92,'Köksö',z=20,w=400)
def sofa(p):
    for x in (3.2,4.08): p.R(x,x+.7,.45,1.15,'#fff',GR,1.5,'rx="10"')
    p.o.append(f'<circle cx="{p.X(4.0):.1f}" cy="{p.Y(1.62):.1f}" r="{.26*S:.1f}" fill="#fff" stroke="{GR}"/>')
def skank(p,y0,y1): p.R(8.36,8.73,y0,y1,FX,GR)
def tall(p,x0,x1,y0,y1,c,*t,z=20): p.R(x0,x1,y0,y1,c,INK,2); p.L((x0+x1)/2,(y0+y1)/2+(.09*(len(t)-1)),*t,z=z)
def porch(p):   # existing porch
    p.R(3.09,5.91,5.5,6.83,'#fff',INK,1.5); [p.Ln([(3.09,5.5+.19*k),(5.91,5.5+.19*k)],'#dcdad2',1) for k in range(1,7)]
    for x in (3.16,5.84): p.R(x-.06,x+.06,6.68,6.8,INK)
    steps(p,6.83,3.98,5.18)
def steps(p,y,x0,x1,n=4,g=.24):
    for k in range(n): p.R(x0,x1,y+g*k,y+g*(k+1),'#fff',GR,1.2)
def bighall(p):
    p.R(2.9,6.1,5.5,7.7,INK); p.R(3.1,5.9,5.5,7.5,HALL); p.R(4.05,4.95,7.5,7.7,'#fff'); p.R(4.08,4.98,5.33,5.5,'#fff')
    p.R(5.9,6.1,5.95,7.05,'#dcecf1',INK,1); p.R(2.9,3.1,6.9,7.3,'#dcecf1',INK,1) if False else None
    p.R(3.1,3.7,5.55,7.45,FO,INK,2)
    p.R(5.48,5.86,5.62,7.38,'#fff',GR); p.door(4.05,7.7,1,0,.9,1); p.door(4.08,5.42,1,0,.45,1); p.door(4.98,5.42,-1,0,.45,-1)
    p.R(3.9,5.1,7.7,8.65,'none',GR,1.2); steps(p,8.65,3.9,5.1,2)
    p.L(4.6,6.75,'Förhall','5,6 m²',z=25,w=700); p.o.append(f'<g transform="rotate(-90 {p.X(3.4):.0f} {p.Y(6.5):.0f})">'); p.L(3.4,6.5,'garderober',z=20,w=400); p.o.append('</g>'); p.o.append(f'<g transform="rotate(-90 {p.X(5.67):.0f} {p.Y(6.5):.0f})">'); p.L(5.67,6.5,'sittbänk',z=20,w=400); p.o.append('</g>')
def stairL(p,x0,m=1):   # quarter-turn stair climbing north; m=1: first step from the east, m=-1: from the west
    f=lambda x: x0+(x if m>0 else .82-x)
    def RR(a,b,y0,y1,c,**k): u,v=sorted((f(a),f(b))); p.R(u,v,y0,y1,c,INK,1.6)
    RR(.82,1.07,.17,.97,ST); RR(0,.82,.17,.97,ST)
    c=(f(.82),.97); 
    for a in (30,60): t=math.radians(a); 
    p.Ln([c,(f(.82-.8*math.tan(math.radians(30))),.17)],INK,1.6); p.Ln([c,(f(0),.97-.82*math.tan(math.radians(30)))],INK,1.6)
    for k in range(7): RR(0,.82,.97+.25*k,1.22+.25*k,ST)
    p.arrow([(f(.98),.52),(f(.5),.52),(f(.41),.62),(f(.41),2.55)])
IDAG=lambda:None
# --- today
p=P(8.0,-.65,'Som det är ritat nu','Öppen förstukvist, stege till loftet, en kombinerad kyl/frys'); house(p); porch(p); sofa(p); skank(p,.35,2.40); tall(p,8.13,8.73,4.03,4.70,KY,'Kyl/','frys')
p.R(2.98,3.62,3.42,4.36,'none',INK,1.5,'stroke-dasharray="7 5"'); [p.Ln([(3.05,3.47+.12*k),(3.4,3.47+.12*k)],INK,1.4) for k in range(8)]; p.L(3.72,3.9,'Stege till loftet',z=20,a='start'); p.R(3.06,3.92,5.0,5.3,'#fff',GR); p.L(4.5,6.2,'Förstukvist',z=22)
p.door(2.98,3.0,0,-1,.78,-1); p.door(2.98,5.23,0,-1,.78,-1)
p.L(1.5,1.6,'Sovrum',z=25,w=700); p.L(1.7,4.3,'Bad',z=25,w=700); p.L(6.2,4.2,'Kök',z=25,w=700); p.save('0.html')
# --- 1
p=P(9.25,-.65,'Förslag 1: trappa i köket, kyl och frys i hörnet','Rymlig förhall 3,2 × 2,2 m. Byggnadsarea ca 142 av 160 m².'); house(p,bed=(2.62,3.31),isl=.35); bighall(p); stairL(p,2.98)
tall(p,8.13,8.73,.19,.81,KY,'Frys'); tall(p,8.13,8.73,.81,1.43,KY,'Kyl'); skank(p,1.45,4.01); tall(p,8.13,8.73,4.03,4.70,FO,'Skaf-','feri'); p.door(2.88,3.31,0,-1,.69,-1); p.door(2.98,5.23,0,-1,.78,-1)
p.L(4.12,1.45,'Trappa till loftet',z=21,a='start'); p.L(4.12,1.21,'förvaring under',z=19,w=400,a='start')
p.L(1.35,1.4,'Sovrum','8,6 m²',z=25,w=700); p.L(1.7,4.3,'Bad',z=25,w=700); p.L(5.9,4.2,'Kök',z=25,w=700); p.save('1.html')
# --- 2
p=P(8.0,-.65,'Förslag 2: minsta ingreppet','Dagens förstukvist får väggar. Byggnadsarean blir i stort sett oförändrad.'); house(p,isl=.35); sofa(p); skank(p,.35,2.40)
p.R(3.0,6.0,5.5,6.85,INK); p.R(3.15,5.85,5.5,6.7,HALL); p.R(4.05,4.95,6.7,6.85,'#fff'); p.R(5.85,6.0,5.75,6.45,'#dcecf1',INK,1); p.R(3.0,3.15,5.75,6.45,'#dcecf1',INK,1); p.R(4.08,4.98,5.33,5.5,'#fff')
p.R(3.17,3.55,5.6,6.6,'#fff',GR); p.R(5.45,5.83,5.6,6.6,'#fff',GR); p.door(4.05,6.85,1,0,.9,1); steps(p,6.85,3.95,5.05,4); p.L(4.5,6.2,'Förhall','3,2 m²',z=24,w=700)
[p.R(2.98,3.63,3.02+.14*k,3.16+.14*k,ST,INK,1.4) for k in range(10)]; p.arrow([(3.3,4.3),(3.3,3.15)]); p.L(3.75,3.95,'Brant','sambatrappa',z=21,a='start')
tall(p,5.2,5.8,4.72,5.33,KY,'Kyl'); tall(p,5.8,6.4,4.72,5.33,KY,'Frys'); tall(p,8.13,8.73,4.03,4.70,FO,'Skaf-','feri'); p.door(2.88,3.0,0,-1,.78,-1) if False else p.door(2.88,2.22,0,1,.78,1); p.door(2.88,4.45,0,1,.78,1)
p.L(1.2,1.6,'Sovrum',z=25,w=700); p.L(1.25,4.5,'Bad',z=25,w=700) if False else p.L(1.45,3.9,'Bad',z=25,w=700,a='start'); p.L(6.2,4.2,'Kök',z=25,w=700); p.save('2.html')
# --- 3
p=P(9.25,-.65,'Förslag 3: trappa i sovrummet, hel skåpvägg i köket','Samma förhall som i förslag 1. Loftet hör ihop med sovrummet.'); house(p,bed=(2.62,3.31),isl=.35); bighall(p); stairL(p,2.06,-1)
tall(p,3.0,3.6,.19,.79,KY,'Kyl'); tall(p,3.6,4.2,.19,.79,KY,'Frys'); tall(p,4.2,4.8,.19,.79,FO,'Skaf-','feri'); skank(p,.35,3.4); tall(p,8.13,8.73,4.03,4.70,FO,'Ugn','m.m.'); p.door(2.88,3.31,0,-1,.69,-1); p.door(2.98,5.23,0,-1,.78,-1)
p.L(1.05,2.0,'Sovrum','och loft','ca 6,5 m² golv',z=24,w=700); p.L(1.7,4.3,'Bad',z=25,w=700); p.L(5.9,4.2,'Kök',z=25,w=700); p.save('3.html')
# --- section through stair of proposal 1
p=P(5.35,-.75,'Trappan följer taket','Sektion genom trappan i förslag 1, sedd från köket mot sovrummet'); p.ox=92+.0*S; T=math.tan(math.radians(40)); p.ox=150
X,Y=p.X,p.Y
def poly(pts,f,st='none',sw=1.5): p.o.append('<polygon points="'+' '.join(f'{X(a):.1f},{Y(b):.1f}' for a,b in pts)+f'" fill="{f}" stroke="{st}" stroke-width="{sw}"/>')
roof=lambda y:4.857-abs(y-2.75)*T; und=lambda y:roof(y)-.326
poly([(.17,0),(5.33,0),(5.33,und(5.33)),(2.75,und(2.75)),(.17,und(.17))],PA); poly([(-.5,-.42),(8.4,-.42),(8.4,-.75),(-.5,-.75)],'#e9ece2')
poly([(5.5,0),(7.5,0),(7.5,2.64),(5.5,2.64)],HALL)
poly([(-.6,roof(-.6)),(2.75,4.857),(5.5,roof(5.5)),(5.5,und(5.5)),(5.33,und(5.33)),(2.75,und(2.75)),(.17,und(.17)),(-.6,roof(-.6)-.2)],INK)
p.R(0,.17,-.25,2.3,INK); p.R(5.33,5.5,2.05,2.5,INK); p.R(0,7.7,-.25,0,INK); p.R(7.5,7.7,2.1,2.7,INK); p.R(7.5,7.7,0,2.1,'#c9b27a',INK,1); p.R(5.33,5.5,0,2.05,'#fff',GR,1); poly([(5.2,2.62),(8.1,2.62),(8.1,2.76),(5.2,2.76)],INK)
for yy in (.2,2.75,5.2,7.4): p.R(yy-.15,yy+.15,-.75,-.25,'#cfcdc6')
p.R(2.72,5.33,2.30,2.42,INK)
r=2.42/12; pts=[(.17,0)]+[(.17,2*r)]
prof=[(.17,r*3),(.62,r*3),(.62,r*4),(.97,r*4)]; 
for k in range(5,12): prof+=[(.97+.25*(k-5),r*k),(1.22+.25*(k-5),r*k)]
prof+=[(2.72,2.42)]; low=[(2.72,2.12),(1.06,.80),(.97,.72),(.97,0),(.17,0)]; poly(prof+low,ST,INK,2)
p.R(.97,2.05,0,.06,FO); poly([(1.0,.0),(2.62,.0),(2.62,1.98),(1.0,.70)],FO,INK,1.5); [p.Ln([(x,0),(x,.70+(x-1.0)*.79)],INK,1.2) for x in (2.12,)]
def man(x,z,h=1.75):
    p.o.append(f'<circle cx="{X(x):.1f}" cy="{Y(z+h-.12):.1f}" r="{.115*S:.1f}" fill="{INK}" opacity=".55"/>'); p.o.append(f'<rect x="{X(x-.15):.1f}" y="{Y(z+h-.27):.1f}" width="{.30*S:.1f}" height="{(h-.27)*S:.1f}" rx="14" fill="{INK}" opacity=".55"/>')
man(1.58,7*r); man(3.05,2.42); man(6.6,0)
p.Ln([(2.8,2.42),(2.8,und(2.8))],'#a0442a',2.5); 
p.o.append(f'<line x1="{X(.2):.0f}" y1="{Y(und(.2)-.0):.0f}" x2="{X(2.6):.0f}" y2="{Y(und(2.6)):.0f}" stroke="#a0442a" stroke-width="3" stroke-dasharray="9 6"/>')
p.L(-.35,4.35,'ca 2 m fri höjd','hela vägen upp',z=23,a='start',f='#a0442a'); p.L(1.56,.4,'förvaring',z=21); p.L(4.1,1.2,'Kök',z=25,w=700); p.L(6.5,2.25,'Förhall',z=23,w=700) ; p.L(4.0,2.75,'Loft',z=23,w=700)
p.Ln([(4.0,0),(4.0,2.3)],GR,1.2) if False else None
p.save('4.html')
