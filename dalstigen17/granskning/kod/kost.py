# cost difference of each direction against today's budget, tkr (low, likely, high)
import json
s=open('../index/sida/data.js').read(); d,_=json.JSONDecoder().raw_decode(s[s.index('{'):]); P={p['id']:[p[k]/1000 for k in('lo','li','hi')] for p in d['poster']}
tot=[sum(P[i][k] for i in P) for k in range(3)]
def m(i,f=1): return [-v*f for v in P[i]]
glas=[('Glasrummet mellan husen (D1–D6) utgår',[-sum(P[f'D{n}'][k] for n in range(1,7)) for k in range(3)]),('Den uppvärmda plattan under det (B6) utgår',m('B6'))]
ut=('Färdigt uterum, 16 m², på söderfasaden: byggsats 190, montering 50, enkel platta 57, klinker 26, anslutning 15, el 10',[250,348,480])
A={
'A+':[('Glastak, glasväggar, anslutning och solskydd (D1, D4, D6) utgår',[-sum(P[i][k] for i in('D1','D4','D6')) for k in range(3)]),('Tegeltak, 29 m² à 3,1',[62,90,130]),('Två glasade pardörrar och fyra fönster, monterade',[85,123,170]),('Isolerade väggar, 13 m² à 3,7',[36,49,71]),('Innertak, målning, anslutning mot husen',[50,75,115])],
'B':glas+[('Stödmuren (B4) utgår',m('B4')),('Mindre jord- och bergschakt',[-18,-59,-150]),ut,('Isolerad länk 1,8 m med öppning och justerat kök',[135,205,300]),('Två träd fälls',[8,16,30]),('Brandskydd mot grannens hus och ny plan',[40,80,140])],
'D':glas+[('Stödmuren (B4) utgår',m('B4')),('Mindre jord- och bergschakt (17 mot 44 m³)',[-18,-70,-160]),ut,('Isolerad länk 1,5 m med tre steg, öppning och justerat kök',[135,205,300]),('Fyra träd fälls',[16,32,60]),('Högre grundmur och fyllning i nordost',[40,71,120])],
}
print('i dag',[round(t) for t in tot])
ut_={}
for n,r in A.items():
    l=round(sum(v[1] for _,v in r)); # spread: rows vary independently, root of squares of half ranges
    sp=round(sum(((v[2]-v[0])/2)**2 for t,v in r)**.5); print(n,l,'±',sp,'ny summa',round(tot[1]+l)); [print('    ',t,round(v[1])) for t,v in r]; ut_[n]=dict(diff=l,sp=sp,tot=round(tot[1]+l),rader=[[t,round(v[1])] for t,v in r])
print('förhall',round(sum(P[i][1] for i in P if i[0]=='E')))
json.dump(ut_,open('kost.json','w'),ensure_ascii=False)
