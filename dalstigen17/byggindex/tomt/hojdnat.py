# ground heights (Lantmäteriet's elevation model, RH 2000) in a 1 m grid on the house axes, one profile per row
import json, subprocess, time, numpy as np
from sweref import to
X=np.arange(-9,19.01,1.); Y=np.arange(-24,17.01,1.); Z=[]
for y in Y:
    c=to(X,np.full(len(X),y)).round(3).tolist(); body=json.dumps(dict(measureFeatures=dict(type='FeatureCollection',features=[dict(type='Feature',geometry=dict(type='LineString',coordinates=c),properties=dict(measurement=dict(measuredlength=28)))]))).encode()
    t=subprocess.run(['curl','-sS','-m','30','-X','POST','-H','Content-Type: application/json','--data-binary','@-','https://minkarta.lantmateriet.se/api/hojdprofil/hojdprofil/v1'],input=body,capture_output=True).stdout; r=json.loads(t)
    k=np.array(r['geometry']['coordinates']); d=np.hypot(*(k[:,:2]-np.array(c[0])).T); Z.append(np.interp(X-X[0],d,k[:,2])); time.sleep(.4)
    if y==Y[0]: print(len(k),'points in a row',d[:4].round(2))
Z=np.array(Z); np.savez('hojdnat.npz',X=X,Y=Y,Z=Z); print(Z.shape,Z.min(),Z.max())
