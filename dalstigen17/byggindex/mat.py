import sys,math,json; sys.path.insert(0,'.')
import house as O
ar=lambda L: sum((b-a)*(d-c) for a,b,c,d in L); T=math.tan(math.radians(32)); c32=math.cos(math.radians(32)); c35=math.cos(math.radians(35)); c40=math.cos(math.radians(40))
per=2*(8.6+6.8); gv=6.8*3.4*T   # two gables together
op=sum(ar(x) for x in (O.OPN,O.OPS,O.OPW,O.OPE)); print('NYA HUSET')
print('BYA',8.6*6.8,'invändigt per plan',8*6.2,'omkrets',per)
print('yttervägg brutto (sockel-takfot 5.05 + gavlar)',round(per*5.05+gv,1),'öppningar',round(op,1),'netto',round(per*5.05+gv-op,1))
for n,L in dict(N=O.OPN,S=O.OPS,W=O.OPW,E=O.OPE).items(): print(n,[(round(b-a,2),round(d-c,2)) for a,b,c,d in L])
print('takyta fall',round(2*9.4*(3.4+.45)/c32,1),'takfot',2*9.4,'vindskivor',round(4*(3.4+.45)/c32,1),'hängrännor',18.8)
print('invändig ytterväggsyta',round(2*(8+6.2)*(2.5+2.3)+6.2*3.1*T,1))
g=[('tvätt/hall 3.15',3.15*2.5),('vard/hall',(6.2)*2.5)]
pr=lambda y0,y1,zt=None: sum((min(O.ru(y0+(y1-y0)*(k+.5)/50),zt or 99)-O.FL2) for k in range(50))*(y1-y0)/50
inn=[('sov/barn yn (1.1-4.95)',3.85*(O.ru(-9.25)-O.FL2)),('pass 4.95-8.2',3.25*2.32),('barn1/barn2 4.85',pr(-9.2,-5.8)),('sov/pass 3.8',pr(-10.45,-9.3)),('sov/pass 3.9-5.95',2.05*(O.ru(-10.4)-O.FL2)),('dusch/pass 5.95-9.1',3.15*2.4),('dusch/sov 5.85',pr(-12,-10.45)),('barn2/trapp 8.1',pr(-9.2,-6.8)),('barn2/skåp 7.66-8.2',.5*(O.ru(-6.75)-O.FL2))]
print('innerväggar nere',round(sum(v for _,v in g),1),'uppe',round(sum(v for _,v in inn),1),[(n,round(v,1)) for n,v in inn])
print('snedtak uppe',round((8*6.2)/c32,1),'golv uppe',round(8*6.2-(.5*.9+.9*3.4),1)); print()
print('VINTERTRÄDGÅRD BYA',5.5*5.15,'glastak yta',round(5.08*5.46/math.cos(math.radians(15)),1),'gavel öst m',5.5,'väst',5.5)
print('FÖRHALL BYA',3.2*2.2,'inv',2.82*2.02,'yttervägg',round((2*2.2+3.2)*2.56+3.2*1.6*O.T35,1),'takyta',round(2*(1.84)*(2.2+1.4)/c35,1))
print('GAMLA BYA',8.9*5.5,'inv',8.56*5.16)
print('rader dörrar/fönster gamla',O.OLD_S,O.OLD_N,O.OLD_E)
