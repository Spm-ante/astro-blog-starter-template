# floor joists, beams, snow on the glass roof, heat
import math
E=11e9; kE=1.0
def balk(b,h,L,cc,m_kvm,EIx=None):
    EI=EIx or E*b*h**3/12; m=m_kvm*cc; f1=math.pi/(2*L**2)*math.sqrt(EI/m)
    # EN 1995-1-1 7.3.3 with load spread by 22 mm chipboard + gypsum: factor k_dist ~ .3-.5 for cc 400
    EIb=3.5e9*.022**3/12+ .3e9*0; kd=max(.30,min(1,.38-.08*math.log(14*EIb/(cc**4)))) if EIb>0 else 1
    w=1000*L**3/(48*EI)*kd*1.0; q=(2.0*.3+m_kvm*9.81/1000)*1000*cc; qk=2000*cc; u=5*(qk)*L**4/(384*EI)*1000; Mm=(1.35*.89*m_kvm*9.81/1000+1.5*2.0)*1000*cc*L**2/8; sig=Mm/(b*h**2/6)/1e6 if not EIx else 0
    return f'L {L} m  f1 {f1:.1f} Hz  svikt {w*1000:.1f} mm/kN  nedböjning av nyttig last {u:.1f} mm (L/{L*1000/u:.0f})  spänning {sig:.1f} MPa'
print('45x220 cc400 4,85',balk(.045,.220,4.85,.4,65)); print('45x220 cc300',balk(.045,.220,4.85,.3,65)); print('45x245 cc400',balk(.045,.245,4.85,.4,65)); print('lättbalk H300 (EI 1.1e6) cc400',balk(.047,.3,4.85,.4,65,EIx=1.10e6)); print('45x220 3,05',balk(.045,.22,3.05,.4,65)); print('45x220 3,6',balk(.045,.22,3.6,.4,65))
def glulam(b,h,L,qk,qd,E=13e9):
    I=b*h**3/12; M=qd*L*L/8; return f'{b*1000:.0f}x{h*1000:.0f} L {L}: spänning {M/(b*h*h/6)/1e6*1e3/1e3:.1f} MPa, nedböjning {5*qk*L**4/(384*E*I)*1000:.0f} mm (L/{L/(5*qk*L**4/(384*E*I)):.0f})'
S=2.0; mu=.8*(60-32)/30; g=1.1  # snow zone 2.0, roof 32 deg, tile roof with insulation kN/m2 on slope
br=3.4; gk=g/math.cos(math.radians(32))*br*1e3; sk=mu*S*br*1e3; print('nockbalk last egen %.1f snö %.1f kN/m'%(gk/1e3,sk/1e3))
for L,b,h in ((8.0,.115,.360),(8.0,.14,.495),(4.0,.115,.270),(3.75,.115,.270),(3.05,.115,.225)): print('  nock',glulam(b,h,L,gk+sk,1.35*.89*gk+1.5*sk))
q1=(.65+2.0)*3.95*1e3; print('bärlina hall/vardagsrum över öppning 3,75 m:'); 
for b,h in ((.115,.27),(.115,.315),(.115,.36)): print('  ',glulam(b,h,3.75,q1,(1.2*.65+1.5*2.0)*3.95*1e3))
# snow on lower glass roof next to a taller building, EN 1991-1-3 5.3.6
def snofall(h,b1,b2,taklut,brtak,gap=0):
    ls=min(max(2*h,5),15); mw=min((b1+b2)/(2*h),2*h/S); mw=min(max(mw,.8),4); ms=(.5*.8*brtak*2/ls) if taklut>15 else 0; ms=ms if gap<1.0 else 0; mu=mw+ms
    f=lambda x:max(.8,mu-(mu-.8)*x/ls); return f'h {h} drift {mw:.2f} ras {ms:.2f} topp µ {mu:.2f} = {mu*S:.1f} kN/m2, vid glasets kant ({gap} m) {f(gap)*S:.1f}, medel över {b2} m {sum(f(gap+b2*i/50) for i in range(51))/51*S:.1f}; vanligt tak {.8*S:.1f}'
print('A',snofall(5.05-2.42,6.8,5.5,32,3.4)); print('D',snofall(5.05-.54-2.42,6.8,4.4,32,3.4,2.0))
# heat: winter garden kept at 20 degrees
Gt=113e3   # degree hours 20 C indoor, about 113 000 for Stockholm (annual mean 6.5-7)
tak=28.9; vagg=56.3-28.9; UA=tak*1.0+vagg*.8+28.3*.12+ .06*24; UAv=UA+ .3*28.3*2.7*1.2*.28
print('vinterträdgård UA',round(UA,1),'med luft',round(UAv,1),'W/K; per år',round(UAv*Gt/1e6*1000),'kWh; vid -15:',round(UAv*35),'W')
nya=2*30.8*5.2+0; vaggA=149; U=.15; UN=vaggA*.15+20*1.0+85*.11+58.5*.12+ .08*60; print('nya huset UA',round(UN,1)); Aom=149+20+85+58.5+tak+vagg+28.3; print('Um nya huset',round(UN/(149+20+85+58.5),2),'med vinterträdgård',round((UN+UA)/Aom,2),' glas/golv',round((20+tak+vagg)/(49.6*2+26.5),2))
for g,t in ((.35,'solskyddsglas'),(.5,'vanligt')): print('solvärme en klar dag',t,round(28.9*650*g*.75+10*350*g),'W')
