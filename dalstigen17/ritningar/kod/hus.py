# Facts used on several sheets. Coordinates and openings come straight from the 3D model (v2/house.py).
import sys, os, math; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','v2'))
import geo; H=geo.Hu
from shapely.geometry import box as B, Polygon
from shapely.ops import unary_union as U
NX0,NX1,NYA,NYB=H.NX0,H.NX1,H.NYA,H.NYB; IX0,IX1,IYA,IYB=H.IX0,H.IX1,H.IYA,H.IYB; FL2,LH,HW,RY=H.FL2,H.LH,H.HW,H.RY; WT=H.WT; FX0,FX1,FY=H.FX0,H.FX1,H.FY; T32,T40,T35,T15=H.T32,H.T40,H.T35,H.T15; ru=H.ru
VX0,VX1,VY0,VY1=3.63,8.77,-5.5,0.0     # winter garden, outside of the granite kerb
YDF=H.FWIN[0]; YDD=(4.0,5.0)
# windows: tag, place, wall, axis, (a,b,z0,z1), remark
FON=[('F01','Vardagsrum','S','x',H.OPS[0]),('F02','Vardagsrum','V','y',H.OPW[0]),('F02','Vardagsrum','V','y',H.OPW[1]),('F03','Trapphus','Ö','y',H.OPE[2]),('F04','Tvätt','Ö','y',H.OPE[0]),('F05','Tvätt','S','x',H.OPS[1]),
     ('F06','Sovrum 3','V','y',H.OPW[2]),('F06','Sovrum 1','V','y',H.OPW[3]),('F07','Sovrum 2','N','x',H.OPN[2]),('F08','Sovrum 1','N','x',H.OPN[1]),('F09','Sovrum 3','S','x',H.OPS[2]),('F10','Duschrum','Ö','y',H.OPE[1]),
     ('F11','Förhall','Ö','y',YDF)]
BEF=[('BF1','Sovrum','S','x',H.OLD_S[0]),('BF2','Bad','N','x',H.OLD_N[0]),('BF3','Kök','N','x',H.OLD_N[2]),('BF4','Kök','Ö','y',H.OLD_E[0]),('BF5','Kök','Ö','y',H.OLD_E[1])]
# roof windows: tag, room, (x0,x1), (y0,y1) in plan, width and length along the slope, lower edge in the ceiling
TAKF=[('TF1',r,(x-H.TFB/2,x+H.TFB/2),(H.TFY-H.TFL/2*math.cos(math.radians(32)),H.TFY+H.TFL/2*math.cos(math.radians(32))),H.TFB,H.TFL) for r,x in zip(('Sovrum 1','Sovrum 2'),H.TFX)]
OLD_BF3=(6.69,7.46)     # today's kitchen window
NOCK=(.165,.495)        # glulam ridge beam, bottom 150 under the ceiling
# rooms: number, name, net polygon
def P(*q): return U([B(a,c,b,d) for a,b,c,d in q])
RUM={'01':('Förhall',P((3.10,5.90,5.52,7.50))),'02':('Kök och allrum',P((2.98,8.73,.17,5.33))),'03':('Sovrum',P((.17,2.88,.17,3.34))),'04':('Bad och dusch',P((.17,2.88,3.44,5.33))),'05':('Vinterträdgård',P((3.745,8.655,-5.45,-.05))),
     '06':('Hall och trappa',P((5.95,9.1,-9.65,-5.8))),'07':('Vardagsrum',P((1.1,5.95,-12,-5.8))),'08':('Tvätt och wc',P((6.05,9.1,-12,-9.75))),
     '11':('Passage',P((3.85,9.1,-10.35,-9.3))),'12':('Sovrum 1',P((1.1,4.85,-9.2,-5.8))),'13':('Sovrum 2',P((4.95,8.1,-9.2,-6.8),(4.95,7.65,-6.8,-5.8))),'14':('Sovrum 3',P((1.1,3.75,-12,-9.3),(3.75,5.95,-12,-10.45))),'15':('Duschrum',P((6.05,9.1,-12,-10.45))),
     '21':('Loft',P((.17,8.73,.30,5.20)))}
def area(n): return RUM[n][1].area
def vagg(ytter,inner,ops): return ytter.difference(inner).difference(U(ops)) if ops else ytter.difference(inner)
def op(axis,c0,c1,o): return B(o[0],c0-.01,o[1],c1+.01) if axis=='x' else B(c0-.01,o[0],c1+.01,o[1])
N_=B(NX0,NYA,NX1,NYB); NI=B(IX0,IYA,IX1,IYB)
ENTRE_OPS=[op('x',IYB,NYB,H.OPN[0]),op('x',NYA,IYA,H.OPS[0]),op('x',NYA,IYA,H.OPS[1]),op('y',NX0,IX0,H.OPW[0]),op('y',NX0,IX0,H.OPW[1]),op('y',IX1,NX1,H.OPE[0]),op('y',IX1,NX1,H.OPE[2])]
OVER_OPS=[op('x',IYB,NYB,H.OPN[1]),op('x',IYB,NYB,H.OPN[2]),op('x',NYA,IYA,H.OPS[2]),op('y',NX0,IX0,H.OPW[2]),op('y',NX0,IX0,H.OPW[3]),op('y',IX1,NX1,H.OPE[1]),op('y',IX1,NX1,H.OPE[2])]
NY_E=vagg(N_,NI,ENTRE_OPS); NY_O=vagg(N_,NI,OVER_OPS)
IV_E=U([B(5.95,-9.75,9.1,-9.65),B(5.95,-12,6.05,-9.75)]).difference(B(7.1,-9.8,8.0,-9.6))
IV_O=U([B(1.1,-9.3,8.2,-9.2),B(4.85,-9.3,4.95,-5.8),B(3.75,-10.45,3.85,-9.3),B(3.75,-10.45,9.1,-10.35),B(5.95,-12,6.05,-10.45),B(8.1,-9.3,8.2,-6.7),B(7.65,-6.8,8.2,-6.7),B(7.65,-6.7,7.70,-5.8)]).difference(U([B(3.95,-9.31,4.75,-9.19),B(5.15,-9.31,5.95,-9.19),B(3.74,-10.25,3.86,-9.45),B(7.2,-10.46,8.0,-10.34)]))
G_=B(0,0,8.9,5.5); GI=B(WT,WT,8.9-WT,5.5-WT)
GA_E=vagg(G_,GI,[op('x',0,WT,H.OLD_S[0]),op('x',0,WT,H.OLD_S[1])]+[op('x',5.5-WT,5.5,o) for o in H.OLD_N]+[op('y',8.9-WT,8.9,o) for o in H.OLD_E])
GA_I=U([B(2.88,.17,2.98,5.33),B(.17,3.34,2.88,3.44)]).difference(U([B(2.87,2.22,2.99,3.0),B(2.87,4.45,2.99,5.23)]))
LUN=(2.33,3.17)
GA_L=vagg(G_,GI,[op('y',0,WT,LUN),op('y',8.9-WT,8.9,LUN)])
FO_E=vagg(B(FX0,5.5,FX1,FY),B(FX0+.2,5.5,FX1-.2,FY-.2),[op('x',FY-.2,FY,YDD),op('y',FX1-.2,FX1,YDF)])
VYS=list(H.VST); VXS=[3.7+k for k in range(6)]; VSX=list(H.VSX); VB=.045      # winter garden: posts in the gables, roof beams, own posts along the old house, half post width
SPX=(4.8,7.7)           # posts beside the opening SP1
TRP=[(9.17,9.335,y-.045,y+.045) for y in (-9.6,-7.38,-6.6)]; NST=[(.865,1.03,-8.9575,-8.8425),(9.17,9.335,-8.9825,-8.8175)]   # glulam posts from slab to roof in the stair wall, posts under the ridge beam
BYA=dict(nya=N_.area,vinter=(VX1-VX0)*5.5,forhall=(FX1-FX0)*(FY-5.5),gamla=G_.area)
