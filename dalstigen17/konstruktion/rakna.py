# Preliminary structural review of the whole build. Rules: BFS 2024:6 (safety class 2, load combination 1/2), Eurocode 5 for timber,
# EN 1991-1-3/-1-4 shape factors. Units kN, m unless noted. NOT a replacement for the engineer's own calculation.
import math, json, sys
import numpy as np
GD=.91                                  # safety class 2, allowed for a one-family house (2 kap. 6 §)
MAT=dict(C24=dict(fm=24,fv=4.0,fc0=21,fc90=2.5,E=11e6,E05=7.4e6,gm=1.3),GL=dict(fm=30,fv=3.5,fc0=24.5,fc90=2.5,E=13e6,E05=10.8e6,gm=1.25))
tan=lambda a:math.tan(math.radians(a)); cos=lambda a:math.cos(math.radians(a))
def ulsd(g,qs):
    """g permanent, qs=[(value, psi0)] variable. Worst of combination 1 (each load leading in turn) and 2."""
    k=[GD*(1.2*g+1.5*sum(q*(1 if j==i else p) for j,(q,p) in enumerate(qs))) for i in range(len(qs))]
    return max(k+[GD*1.35*g])
def bojtv(mat,b,h,M,V,kmod=.8,mb=1):
    m=MAT[mat]; H=h*1000; kh=min((600/H)**.1,1.1) if mat=='GL' else (min((150/H)**.2,1.3) if H<150 else 1.0); W=b*h*h/6; kcr=min(1,3/m['fv'])
    s=M/W/1e3; f=m['fm']*kmod/m['gm']*kh*mb; t=1.5*V/(b*h*kcr)/1e3; fv=m['fv']*kmod/m['gm']
    return s,f,s/f,t,fv,t/fv
def balk(namn,mat,b,h,L,g,qs,snoandel=1,krav=300,kmod=.8,mb=1,cc=None,extra=0):
    """Simply supported, uniform loads per metre. extra = additional design moment."""
    qd=ulsd(g,qs); M=qd*L*L/8+extra; V=qd*L/2; s,f,u,t,fv,uv=bojtv(mat,b,h,M,V,kmod,mb); I=b*h**3/12; E=MAT[mat]['E']; qk=g+sum(q for q,_ in qs)*snoandel; w=5*qk*L**4/(384*E*I)
    return dict(namn=namn,dim=f'{b*1000:.0f} × {h*1000:.0f}',L=L,qk=round(qk,2),qd=round(qd,2),M=round(M,1),V=round(V,1),s=round(s,1),f=round(f,1),u=round(u,2),uv=round(uv,2),w=round(w*1000,1),wL=round(L/w),krav=krav,uw=round(krav/(L/w),2),Rk=round(qk*L/2,1),Rd=round(V,1))
def pelare(namn,mat,b,h,Lz,Ly,Nd,Md=0,kmod=.8):
    """b = width (weak axis, free length Lz), h = depth (strong axis, free length Ly, bending Md). EN 1995-1-1 6.3.2 and 6.2.4"""
    m=MAT[mat]; bc=.1 if mat=='GL' else .2; A=b*h; f=m['fc0']*kmod/m['gm']; kcs=[]
    for d,L in ((h,Ly),(b,Lz)):
        if L<=0: kcs.append(1.0); continue
        lr=L/(d/math.sqrt(12))/math.pi*math.sqrt(m['fc0']*1e3/m['E05']); k=.5*(1+bc*(lr-.3)+lr*lr); kcs.append(min(1,1/(k+math.sqrt(max(k*k-lr*lr,1e-9)))))
    sc=Nd/A/1e3; W=b*h*h/6; kh=min((600/(h*1000))**.1,1.1) if mat=='GL' else (min((150/(h*1000))**.2,1.3) if h<.15 else 1); sm=Md/W/1e3/(m['fm']*kmod/m['gm']*kh)
    return dict(namn=namn,dim=f'{b*1000:.0f} × {h*1000:.0f}',N=round(Nd,1),M=round(Md,1),kcy=round(kcs[0],2),kcz=round(kcs[1],2),u=round(max(sc/(kcs[0]*f)+sm,sc/(kcs[1]*f)+.7*sm),2))
def snitt_last(f,a,b,n=400):
    x=np.linspace(a,b,n); y=np.array([f(v) for v in x]); T=getattr(np,'trapezoid',None) or np.trapz; return float(T(y,x)), float(T(y*(x-a),x)/(b-a)), float(T(y*(b-x),x)/(b-a))   # total, reaction at b, reaction at a
# ---------------------------------------------------------------- loads
def laster(S=2.0,vb=24,terr='II'):
    z0,zm={'II':(.05,2),'III':(.3,5)}[terr]; z=max(7.45,zm); kr=.19*(z0/.05)**.07; q=(1+6/math.log(z/z0))*(kr*math.log(z/z0))**2*.625*vb*vb/1000
    return dict(S=S,qp=q,psi=.7 if S>=2 else .6)
def allt(S=2.0,vb=24,terr='II'):
    L=laster(S,vb,terr); qp,ps=L['qp'],L['psi']; R={}; I=[]; A=I.append
    # --- new house, roof 32 degrees
    gt=.45+.06+.12+.08+.08+.10+.13; gh=gt/cos(32); mu=.8; sn=mu*S; R['gt'],R['gh'],R['sn']=gt,gh,sn     # snow guards -> 0.8
    l,a=3.17,.60
    x=balk('Takbjälkar','C24',.045,.220,l/cos(32),gt*.6*cos(32),[(sn*.6*cos(32)**2,ps)],mb=1.1); A(x)
    B=3.2; nb=balk('Nockbalk','GL',.165,.495,8.15,gh*B+.35,[(sn*B,ps)]); A(nb); R['nock']=nb
    # eave reaction of the new roof (vertical, per metre wall)
    e=(l+a)**2/(2*l); eg,es=gh*e,sn*e; R['takfot']=(eg,es)
    # posts under the ridge beam: west braced by the floor, east stands free beside the stair, wind on 1.2 m
    qw=qp*1.1; R['qw']=qw
    A(pelare('Stolpe i västra gaveln','GL',.115,.165,0,3.9,nb['Rd'],GD*1.5*.3*qw*1.2*3.9**2/8,.9)); 
    for b in (.115,.165): A(pelare('Stolpe i östra gaveln, fri 6,4 m','GL',b,.165,0,6.4,nb['Rd']*.8,GD*1.5*qw*1.2*6.4**2/8,.9))
    w=lambda E,I_,q,Lh:5*q*Lh**4/(384*E*I_)
    A(dict(namn='  utböjning av vind, 165 × 165, 1,2 m bredd',w=round(1000*w(13e6,.165**4/12,qw*1.2,6.4),1),wL=round(6.4/w(13e6,.165**4/12,qw*1.2,6.4))))
    # stair wall, studs from slab to roof
    for mat,b,h,t in (('C24',.045,.170,.6),('C24',.045,.195,.6),('GL',.090,.165,1.0),('GL',.115,.165,1.0)):
        q=qw*t; M=GD*1.5*q*5.9**2/8; s,f,u,*_=bojtv(mat,b,h,M,0,.9); wv=w(MAT[mat]['E'],b*h**3/12,q,5.9); A(dict(namn=f'Trapphusvägg, regel fri 5,9 m, {t} m bredd',dim=f'{b*1000:.0f} × {h*1000:.0f}',u=round(u,2),w=round(wv*1000,1),wL=round(5.9/wv)))
    # --- floor
    gb=.75; gm=.30; qn=2.0
    for Lb in (4.95,3.05): A(balk(f'Golvbjälke, spann {Lb}','C24',.045,.245,Lb,(gb+gm)*.4,[(qn*.4,.7)],mb=1.1))
    EI=11e9*.045*.245**3/12; f1=math.pi/(2*4.95**2)*math.sqrt(EI/(gb*1000/9.81*.4)); R['f1']=f1
    kd=max(.30,min(1,.38-.08*math.log(14*(3.5e9*.022**3/12)/(.4**4)))); R['svikt']=1000*4.95**3/(48*EI)*kd*1000
    A(balk('Bärlina i 06, 115 × 315','GL',.115,.315,3.95,3.6*(gb+gm)+.4,[(3.6*qn,.7)],krav=400)); R['barlina']=I[-1]
    A(balk('Avväxling vid trapphålet, 2 st','C24',.09,.245,2.7,1.1*(gb+gm)+.8,[(1.1*qn,.7)]))
    A(balk('Balk över F01, 2 st','C24',.09,.220,2.1,eg+1.4,[(es,ps)],extra=1.0))
    A(balk('Balk över F02 i västra gaveln, 2 st','C24',.09,.195,1.3,2.45*(gb+gm)+2.2,[(2.45*qn,.7)]))
    # wind on the long side, N-S. Carried by the gables; two levels
    hs=5.15; ht=2.4; Ftak=qp*(1.1*8.6*(5.0-2.9)/2+.6*8.6*ht); Fgolv=qp*1.1*8.6*((5.0-2.9)/2+(2.9+.3)/2); R['Ftak'],R['Fgolv']=Ftak,Fgolv
    H=GD*1.5*(Ftak+Fgolv)/2; h0=2.5; c=lambda b:b*min(1,b/(h0/2)); west=c(1.1)+c(2.2)+c(1.1); ost=c(1.05)+c(2.15)+0*c(2.0)
    R['vind_gavel_d']=H; R['kap_vast'],R['kap_ost']=4.8*west,4.8*(ost+c(2.0)); R['tak_skjuv']=GD*1.5*Ftak/2/2/3.6
    H2=GD*1.5*qp*1.1*6.8*((5.6-2.9)/2+.4+(2.9+.3)/2)/2; R['vind_lang_d']=H2
    # --- glass roof 15 degrees between the houses
    hh=5.05-2.42; b1,b2=6.8,5.5; ls=min(15,max(5,2*hh)); mw=max(.8,min((b1+b2)/(2*hh),2*hh/S,4)); topp,bas=mw*S,.8*S; mv=.8+.8*(40+15)/2/30
    R.update(hh=hh,ls=ls,mw=mw,topp=topp,bas=bas,mv=mv)
    drift=lambda d:max(bas,topp-(topp-bas)*d/ls); dal=lambda d:max(bas,mv*S-(mv*S-bas)*(5.5-d)/2.75) if d>2.75 else bas    # d = distance from the new house
    sg=lambda d:max(drift(d),dal(d)); gg=.60/cos(15); T1,Rn1,Rw1=snitt_last(sg,0,2.75); T2,Rl2,Rn2=snitt_last(sg,2.75,5.5); R['glas']=dict(soder_medel=T1/2.75,norr_medel=T2/2.75,vid_vagg=sg(0),vid_nock=sg(2.75),vid_lilla=sg(5.5))
    A(balk('Glastakets balkar, cc 1 000','GL',.078,.180,2.72,.60*1.0,[(T1/2.75,ps)],krav=250)); R['vaggS']=(gg*2.75/2+.05,Rw1); R['vaggN']=(gg*2.75/2+.05,Rl2)
    gn=gg*2.75+.2; x=balk('Glastakets nockbalk','GL',.115,.360,5.0,gn,[(Rn1+Rn2,ps)],krav=300); A(x); P=x['Rd']; Pk=x['Rk']; R['gn']=x
    for b,h,t in ((.050,.200,'gavelns takbalk som den är ritad'),(.090,.225,'ny balk över dörren'),(.115,.225,'ny balk över dörren')):
        M=P*1.08/4; s,f,u,_,_,uv=bojtv('GL',b,h,M,P/2); A(dict(namn='Under glastakets nock: '+t,dim=f'{b*1000:.0f} × {h*1000:.0f}',M=round(M,1),s=round(s,1),f=round(f,1),u=round(u,2),uv=round(uv,2)))
    for b,h in ((.066,.090),(.090,.090),(.115,.115)): A(pelare('Glasgavelns mittstolpar','GL',b,h,2.1,2.6,P/2+1.5,GD*1.5*.3*qp*1.1*1.08*2.7**2/8,.9)); A(pelare('   samma, vind som huvudlast','GL',b,h,2.1,2.6,(P/2)*.75+1.5,GD*1.5*qp*1.1*1.08*2.7**2/8,.9))
    # --- old house, south wall
    go=.90/cos(40); mu40=.8*(60-40)/30; sdal=(mv*S+mu40*S)/2*2.75; glo,qlo=.4,2.0; bl=5.16/2; R['gamla']=dict(tak_g=go*2.75,tak_s_nu=mu40*S*(2.75+.55),tak_s_dal=sdal,loft_g=glo*bl,loft_q=qlo*bl,glas=R['vaggN'],mu40=mu40)
    gS=go*2.75+glo*bl+.2; som=dict(ritat=(gS+R['vaggN'][0],sdal+R['vaggN'][1]),eget=(gS,sdal))
    for nm,(g,s_) in som.items():
        for mt,b,h in (('GL',.115,.225),('GL',.165,.225)): A(balk(f'Balk över SP1, glastaket {"på väggen" if nm=="ritat" else "på egna stolpar"}',mt,b,h,2.8,g,[(s_,ps),(qlo*bl,.7)],krav=500))
        for n_,Iy,W in (('HEA 140',1033e-8,155e-6),('HEA 160',1673e-8,220e-6)):
            qd=ulsd(g,[(s_,ps),(qlo*bl,.7)]); qk=g+s_+qlo*bl; wv=5*qk*2.8**4/(384*210e6*Iy); A(dict(namn=f'  stål, {nm}',dim=n_,L=2.8,M=round(qd*2.8**2/8,1),u=round(qd*2.8**2/8/W/1e3/355,2),w=round(wv*1000,1),wL=round(2.8/wv),Rd=round(qd*1.4,1)))
    R['vagg_nu']=gS-.0+mu40*S*3.3; R['vagg_ritat']=sum(som['ritat']); R['vagg_eget']=sum(som['eget'])
    A(balk('Egen balk för glastaket mot lilla huset','GL',.115,.180,3.0,R['vaggN'][0]+.1,[(R['vaggN'][1],ps)],krav=300)); R['egen']=I[-1]
    A(balk('Balk över köksfönstret BF3, 2 st','C24',.09,.195,1.3,go*3.0+glo*bl+.3,[(mu40*S*3.3,ps),(qlo*bl,.7)]))
    for h in (.145,.170,.220):
        for q in (1.0,2.0): x=balk(f'Loftbjälke 45 × {h*1000:.0f} cc 600, spann 5,2 m, nyttig last {q}','C24',.045,h,5.16,glo*.6,[(q*.6,.7)],mb=1.1); A(x); x=balk(f'  samma med bärlina i mitten','C24',.045,h,2.58,glo*.6,[(q*.6,.7)],mb=1.1); A(x)
    A(balk('Ny bärlina under loftet, 5,75 m','GL',.115,.315,5.75,2.58*1.25*glo+.15,[(2.58*1.25*2.0,.7)])); A(balk('Ny bärlina under loftet, två spann om 2,9 m','GL',.090,.225,2.9,2.58*1.25*glo+.1,[(2.58*1.25*2.0,.7)]))
    # --- entrance hall roof
    A(balk('Förhallens takbjälkar','C24',.045,.170,1.75/cos(35),.9*.6*cos(35),[(1.0*S*.6*cos(35)**2,ps)],mb=1.1))
    # --- foundation, characteristic loads per metre
    vg=.60; kant=.4*.3*24+.1*.4*24; W_=dict(norr=(eg+vg*5.0+R['vaggS'][0]+kant,es+R['vaggS'][1]),soder=(eg+vg*5.0+kant,es),gavel=(2.45*(gb+gm)+vg*5.8+kant,2.45*qn)); R['grund']={k:dict(g=round(a_,1),q=round(q_,1),tryck=round((a_+q_)/.4)) for k,(a_,q_) in W_.items()}
    kjord=30e3*.4; EIb=11e6*.4*.3**3/12; lam=(kjord/(4*EIb))**.25; R['punkt']=dict(P=nb['Rk'],tryck=round(nb['Rk']*lam/2/.4),M=round(nb['Rd']/(4*lam),1),summa=round(nb['Rk']*lam/2/.4+sum(W_['gavel'])/.4))
    # retaining wall, L-shaped element, height H, soil 18 kN/m3, slope behind 1:3
    def mur(H,Bf):
        ph=math.radians(35); phd=math.atan(math.tan(ph)/1.3); be=math.atan(1/3); cb,cp=math.cos(be),math.cos(phd); Ka=cb*(cb-math.sqrt(max(0,cb*cb-cp*cp)))/(cb+math.sqrt(max(0,cb*cb-cp*cp))); Pa=.5*18*H*H*Ka+3*H*Ka*1.3; Mst=(18*H*(Bf-.15)*(Bf+.15)/2+24*.15*H*.075+24*.15*Bf*Bf/2); Mk=Pa*H/3; V=18*H*(Bf-.15)+24*.15*(H+Bf); return dict(H=H,B=Bf,Ka=round(Ka,2),Pa=round(Pa,1),valt=round(Mst/Mk,2),glid=round(V*math.tan(phd)/Pa,2))
    R['mur']=[mur(1.0,.7),mur(1.5,1.0),mur(1.9,1.3),mur(2.2,1.5)]
    # glass pane, 1.0 m between beams, 8 mm toughened over 2 x 4 mm toughened laminated (half the load each)
    qg=GD*1.5*topp; R['glasskiva']=dict(q=round(qg,1),s8=round(qg*.5*1e3*1.0**2/8/(1000*8**2/6)*1e3,0),w=round(5*topp*.5*1.0**4/(384*70e6*(.008**3/12))*1000,1))
    return L,R,I
if __name__=='__main__':
    L,R,I=allt(); print({k:round(v,3) for k,v in L.items()})
    for i in I: print({k:v for k,v in i.items() if k!='krav'})
    for k,v in R.items(): print(k,v if not isinstance(v,float) else round(v,2))
