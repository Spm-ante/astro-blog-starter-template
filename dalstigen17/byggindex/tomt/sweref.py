# plot corners: situation plan (sheet units, 5.6 per metre) <-> SWEREF 99 TM, and the house model's axes in SWEREF
import numpy as np
A=np.array([[1173.3,112.5],[1395.3,119.9],[1420.2,155.5],[1369.5,509.9],[1266.9,546.6]]); G=np.array([[688396.658,6593466.43],[688435.915,6593464.996],[688440.482,6593458.718],[688431.316,6593396.006],[688413.36,6593389.349]])
a=(A-A.mean(0))*[1,-1]; g=G-G.mean(0); U,s,Vt=np.linalg.svd(a.T@g); R=U@Vt; k=s.sum()/(a**2).sum(); f=lambda p:((np.array(p,float)-A.mean(0))*[1,-1])@R*k+G.mean(0)
q=f([[1278.8,283.0],[1322.1,307.5],[1337.3,280.7],[1293.9,256.2]]); n=f([[1248.8,345.1],[1290.7,368.8],[1309.4,335.7],[1267.5,312.0]])
ex=(q[1]-q[0])+(q[2]-q[3]); ex/=np.linalg.norm(ex); ey=np.array([-ex[1],ex[0]]); c=q.mean(0); to=lambda x,y:c+(np.asarray(x,float)[...,None]-4.45)*ex+(np.asarray(y,float)[...,None]-2.75)*ey; back=lambda p:((p-c)@ex+4.45,(p-c)@ey+2.75)
if __name__=='__main__':
    print('m per unit',k,1/5.6,'rest m',np.linalg.norm(f(A)-G,axis=1).round(2),'det',np.linalg.det(R),'ey azimuth',np.degrees(np.arctan2(ey[0],ey[1]))); print('old',np.round(np.stack(back(q),1),2).tolist(),'new',np.round(np.stack(back(n),1),2).tolist()); print('old SWEREF',q.round(1).tolist())
