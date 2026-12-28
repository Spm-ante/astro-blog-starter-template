# all sheets -> one PDF, one DXF (1 unit = 1 mm, every view in true size)
import sys,re,unicodedata; from rit import *; import ark_text,ark_ovr,ark_plan,ark_fasad,sekt,ark_det
def alla():
    L=[ark_text.a_om(),*[f() for f in ark_ovr.ALLA[:2]],*[f() for f in ark_plan.ALLA],sekt.a_vinter(),ark_ovr.a_riv(),*[f() for f in ark_fasad.ALLA],sekt.a_aa(),sekt.a_bc(),ark_ovr.a_gt(),ark_det.a_del(),ark_det.a_tr(),ark_det.a_fd(),ark_det.a_det(),ark_det.a_kok(),ark_det.a_vat(),ark_text.a_rum()]
    return sorted(L,key=lambda a:a.nr)
ascii_=lambda t:unicodedata.normalize('NFKD',t).encode('ascii','ignore').decode()
FARG_L=dict(VAGG_NY=7,VAGG_BEF=8,MATT=5,TEXT=7,RIVS=1,MARK_NY=3,MARK_BEF=30,VVS=5,TRAPPA=6,INREDNING=9,DORR=4,FONSTER=4,GRUND=8,LINJE=7,ISOL=40,GRANS=1)
def dxf(L,fil):
    import ezdxf; from ezdxf.enums import TextEntityAlignment as TA
    d=ezdxf.new('R2010',setup=True); d.header['$INSUNITS']=4; d.header['$MEASUREMENT']=1; m=d.modelspace(); d.styles.get('Standard').dxf.font='arial.ttf'; Y=0; n=0; ut=[]
    def lag(x):
        q='A-'+re.sub('[^A-Z0-9]+','-',ascii_(x).upper()).strip('-')
        if q not in d.layers: d.layers.add(q,color=FARG_L.get(x,7))
        return q
    for a in L:
        X=0; hog=0
        for v in a.vyer:
            P=[q for s in v.dx for q in (s[1] if s[0]=='p' else [(s[1]-s[3],s[2]-s[3]),(s[1]+s[3],s[2]+s[3])] if s[0]=='c' else [(s[1],s[2])])]
            if not P: continue
            x0,x1,y0,y1=min(q[0] for q in P),max(q[0] for q in P),min(q[1] for q in P),max(q[1] for q in P); dx,dy=X-x0*1000,Y-y1*1000; T=lambda q:(q[0]*1000+dx,q[1]*1000+dy)
            for s in v.dx:
                if s[0]=='p':
                    att={'layer':lag(s[3])}
                    if s[4]: att['linetype']='DASHDOT' if 'punkt' in s[4] or 'grans' in s[4] else 'DASHED'; att['ltscale']=v.sk/4
                    for k,R in enumerate([s[1]]+list(s[5])):
                        if len(R)<2: continue
                        if len(R)==2: m.add_line(T(R[0]),T(R[1]),dxfattribs=att)
                        else: m.add_lwpolyline([T(q) for q in R],close=bool(s[2]) or k>0,dxfattribs=att)
                        n+=1
                elif s[0]=='c': m.add_circle(T((s[1],s[2])),s[3]*1000,dxfattribs={'layer':lag(s[4])}); n+=1
                else:
                    t=m.add_text(s[3],height=s[4]*1000,rotation=s[6],dxfattribs={'layer':lag(s[7])}); t.set_placement(T((s[1],s[2])),align=dict(l=TA.LEFT,c=TA.CENTER,r=TA.RIGHT)[s[5]]); n+=1
            m.add_text(f'{a.nr}  {v.namn}',height=250,dxfattribs={'layer':lag('RUBRIK')}).set_placement((X,Y+500)); ut.append((a.nr,v.namn,X,Y,x0,y1)); X+=(x1-x0)*1000+3000; hog=max(hog,(y1-y0)*1000)
        if a.vyer: Y-=hog+4000
    d.set_modelspace_vport(height=60000,center=(20000,-20000)); d.saveas(fil); return n,ut
if __name__=='__main__':
    import subprocess; L=alla(); spara(L,'ut/Ritningar_Dalstigen_17.pdf'); print(len(L),'blad',[a.nr for a in L]==[f'A-{i:02d}' for i in range(len(L))]); print('dxf',dxf(L,'ut/Ritningar_Dalstigen_17.dxf')[0]); [print(k) for a in L for k in krockar(a)]
    subprocess.run('rm -f ut/a-*.png; for i in 1 6 11 16; do pdftoppm -r 130 -png -f $i -l $((i+4)) ut/Ritningar_Dalstigen_17.pdf ut/a & done; wait; ls -la ut/Ritningar*',shell=True)
