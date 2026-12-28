import json, subprocess, time, numpy as np
from sweref import to
Y=np.arange(-19,12.01,1.); X=np.arange(-5,19.01,1.); Z=np.zeros((len(Y),len(X)))
for j,y in enumerate(Y):
    for s in (0,7,14):
        xs=X[s:s+11]; c=to(xs[[0,-1]]+np.array([-.02,.02]),np.full(2,y)).round(3).tolist(); body=json.dumps(dict(measureFeatures=dict(type='FeatureCollection',features=[dict(type='Feature',geometry=dict(type='LineString',coordinates=c),properties=dict(measurement=dict(measuredlength=10)))]))).encode()
        t=subprocess.run(['curl','-sS','-m','30','-X','POST','-H','Content-Type: application/json','--data-binary','@-','https://minkarta.lantmateriet.se/api/hojdprofil/hojdprofil/v1'],input=body,capture_output=True).stdout
        k=np.array(json.loads(t)['geometry']['coordinates']); d=np.hypot(*(k[:,:2]-np.array(c[0])).T); Z[j,s:s+11]=np.interp(xs-xs[0],d,k[:,2]); time.sleep(.25)
    if j==0: print(len(k),d.round(2))
np.savez('hojdtat.npz',X=X,Y=Y,Z=Z); print(Z.min(),Z.max())
