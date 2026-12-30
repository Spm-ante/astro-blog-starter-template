import rakna as r, math
rows=['Takbjälkar','Nockbalk','Stolpe i östra','Golvbjälke, spann 4.95','Bärlina i 06','Balk över F01','Glastakets balkar','Glastakets nockbalk','Under glastakets nock: gavelns','Under glastakets nock: ny balk över dörren','Balk över SP1, glastaket på väggen','Balk över SP1, glastaket på egna','Egen balk','Balk över köksfönstret','Förhallens']
for S,vb,t in ((1.5,24,'II'),(2.0,24,'II'),(2.5,24,'II'),(2.0,24,'III'),(2.0,26,'II')):
    L,R,I=r.allt(S,vb,t); print(f'--- S {S} vb {vb} terräng {t}  qp {L["qp"]:.2f}  topp glas {R["topp"]:.1f}  vind gavel {R["vind_gavel_d"]:.1f} mot {R["kap_vast"]:.1f}/{R["kap_ost"]:.1f} kN  tak {R["tak_skjuv"]:.2f} kN/m')
    for n in rows:
        m=[i for i in I if i['namn'].startswith(n)]; print('  ',n,[(i['dim'],i['u'],i.get('w')) for i in m])
# independent check of the ridge beam and the glass ridge with a finite difference solution
import numpy as np
def fd(L,EI,q,n=400):
    dx=L/n; x=np.linspace(0,L,n+1); f=np.array([q(v) for v in x]); A=np.zeros((n-1,n-1)); np.fill_diagonal(A,-2); A+=np.diag(np.ones(n-2),1)+np.diag(np.ones(n-2),-1); M=np.linalg.solve(A,-f[1:-1]*dx*dx); w=np.linalg.solve(A,-M/EI*dx*dx); return M.max(),w.max()*1000
L,R,I=r.allt(); nb=R['nock']; print('nock',fd(8.15,13e6*.165*.495**3/12,lambda x:nb['qk']),nb['w'],fd(8.15,1,lambda x:nb['qd'])[0],nb['M'])
# snow guard force per metre, uplift of roof
print('snörasskydd kN/m',.8*2.0*(3.4+.45)*math.sin(math.radians(32)),'lyft tak: vind sug',L['qp']*1.0,'egentyngd',R['gt']*.9); 
# old rafter foot snow; råspont shear
print('råspont ca',.55*.06/(.6*.095),'kN/m; band kraft',R['tak_skjuv']*3.6/math.cos(math.radians(45)))
# overturning of the gable, one wall 6.8 m: wind at two levels against dead load
F1,F2=R['Ftak']/2,R['Fgolv']/2; Mst=.91*1.5*(F1*5.3+F2*2.7); G=(R['grund']['gavel']['g']-3.8)*6.8; print('gavel stjälpning',round(Mst),'kNm, egentyngd ger',round(.9*G*3.4+.9*14*3.4),'kNm')
