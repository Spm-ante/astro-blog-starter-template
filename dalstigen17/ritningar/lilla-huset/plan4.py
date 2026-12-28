# proposal 4: short distances. Stair from today's ladder position, fridge/freezer beside the sink
import re
exec(open('plan.py').read().split('IDAG=lambda')[0])
RED='#a0442a'
def bubble(p,x,y,t,w):
    p.o.append(f'<rect x="{p.X(x)-w/2:.0f}" y="{p.Y(y)-17:.0f}" width="{w}" height="34" rx="17" fill="#fff" stroke="{RED}" stroke-width="2"/>'); p.T(p.X(x),p.Y(y)+7,t,20,700,'middle',RED)
p=P(9.25,-.65,'Förslag 4: korta avstånd','Trappan börjar där stegen står i dag. Kyl och frys står bredvid diskhon.')
isl=.2; house(p,bed=(1.25,2.03),isl=isl); bighall(p); R=p.R
R(5.38,8.73,4.70,5.33,PA); R(5.4,7.53,4.72,5.33,FX,GR); R(6.58,7.16,4.82,5.26,'#fff',GR)          # worktop with the sink under the window
tall(p,7.53,8.13,4.72,5.33,KY,'Kyl'); tall(p,8.13,8.73,4.72,5.33,KY,'Frys'); skank(p,.35,3.95)
p.door(2.88,1.25,0,1,.78,1); p.door(2.98,5.23,0,-1,.78,-1)
for x in (3.2,4.08): R(x,x+.7,.32,1.02,'#fff',GR,1.5,'rx="10"')
# stair: 6 straight treads south, 3 winders, 2 treads east
for k in range(6): R(2.98,3.80,4.15-.25*k,4.40-.25*k,ST,INK,1.6)
R(2.98,3.80,2.08,2.90,ST,INK,1.6); t=math.tan(math.radians(30)); p.Ln([(3.80,2.90),(2.98,2.90-.82*t)],INK,1.6); p.Ln([(3.80,2.90),(3.80-.82*t,2.08)],INK,1.6)
for k in range(2): R(3.80+.25*k,4.05+.25*k,2.08,2.90,ST,INK,1.6)
p.arrow([(3.39,4.32),(3.39,2.6),(3.5,2.49),(4.24,2.49)])
p.L(3.05,1.86,'Trappa till loftet',z=21,a='start'); p.L(3.05,1.62,'skafferi under',z=19,w=400,a='start')
# distances
D='stroke-dasharray="4 7" stroke-linecap="round"'
p.Ln([(4.53,5.28),(4.53,4.75),(3.55,4.55)],RED,4,D); bubble(p,4.42,4.42,'1,3 m',84)
p.Ln([(6.87,4.52),(7.83,4.52)],RED,4,D); bubble(p,7.35,4.28,'1,0 m',84)
R(.19,2.86,2.76,3.32,FO,INK,2); p.L(1.52,3.04,'garderob',z=20,w=400); p.L(1.4,2.35,'Sovrum','8,6 m²',z=25,w=700); p.L(1.7,4.3,'Bad',z=25,w=700); p.L(5.9,4.05,'Kök',z=25,w=700); p.save('5.html')
