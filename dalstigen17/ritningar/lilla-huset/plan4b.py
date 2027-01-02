# proposal 4: short distances. Stair from today's ladder position, fridge/freezer beside the sink
import re
exec(open('plan.py').read().split('IDAG=lambda')[0])
RED='#a0442a'
def bubble(p,x,y,t,w):
    p.o.append(f'<rect x="{p.X(x)-w/2:.0f}" y="{p.Y(y)-17:.0f}" width="{w}" height="34" rx="17" fill="#fff" stroke="{RED}" stroke-width="2"/>'); p.T(p.X(x),p.Y(y)+7,t,20,700,'middle',RED)
p=P(9.25,-.65,'Förslag 4 med lofttrappa','En fast, brant trappa på stegens plats. Resten av golvet blir fritt.')
isl=.3; house(p,bed=(2.22,3.0),isl=isl); bighall(p); R=p.R
R(5.38,8.73,4.70,5.33,PA); R(5.4,7.53,4.72,5.33,FX,GR); R(6.58,7.16,4.82,5.26,'#fff',GR)          # worktop with the sink under the window
tall(p,7.53,8.13,4.72,5.33,KY,'Kyl'); tall(p,8.13,8.73,4.72,5.33,KY,'Frys'); skank(p,.35,3.95)
p.door(2.88,2.22,0,1,.78,1); p.door(2.98,5.23,0,-1,.78,-1)
for x in (3.2,4.08): R(x,x+.7,.32,1.02,'#fff',GR,1.5,'rx="10"')
[R(2.98,3.63,3.02+.14*k,3.16+.14*k,ST,INK,1.4) for k in range(10)]; p.arrow([(3.3,4.3),(3.3,3.15)]); p.L(3.75,3.75,'Lofttrappa','0,65 × 1,4 m',z=21,a='start')
p.o.append(f'<circle cx="{p.X(4.0):.1f}" cy="{p.Y(1.5):.1f}" r="{.26*S:.1f}" fill="#fff" stroke="{GR}"/>')
# distances
D='stroke-dasharray="4 7" stroke-linecap="round"'
p.Ln([(4.53,5.28),(4.53,4.75),(3.55,4.55)],RED,4,D); bubble(p,4.42,4.42,'1,3 m',84)
p.Ln([(6.87,4.52),(7.83,4.52)],RED,4,D); bubble(p,7.35,4.28,'1,0 m',84)
R(.19,1.79,2.76,3.32,FO,INK,2); p.L(.99,3.04,'garderob',z=20,w=400); p.L(1.4,1.7,'Sovrum','8,6 m²',z=25,w=700); p.L(1.7,4.3,'Bad',z=25,w=700); p.L(5.9,4.05,'Kök',z=25,w=700); p.save('6.html')
