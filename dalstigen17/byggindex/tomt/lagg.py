import json, numpy as np
from PIL import Image, ImageDraw, ImageFont
L=json.load(open('linjer.json')); K=12.5; O=np.array([10900,10350]); px=lambda p:(np.array(p)*K-O)
# lot corners: situation plan (Lantmäteriet) -> plan map, zoom pixels
A=np.array([[1173.3,112.5],[1395.3,119.9],[1420.2,155.5],[1369.5,509.9],[1266.9,546.6]]); B=np.array([[372,168],[1072,232],[1142,338],[930,1445],[600,1545]],float)
a=A-A.mean(0); b=B-B.mean(0); H=a.T@b; U,S,Vt=np.linalg.svd(H); R=(U@Vt); s=S.sum()/(a**2).sum(); f=lambda p:(np.array(p)-A.mean(0))@R*s+B.mean(0)
print('scale',s,'px per sheet unit; m per px',1/5.6/s,'rot',np.degrees(np.arctan2(R[0,1],R[0,0])),'rest',np.round(np.linalg.norm(f(A)-B,axis=1)/17.7,2),'m')
POL={'gamla':[[1278.8,283.0],[1322.1,307.5],[1337.3,280.7],[1293.9,256.2]],'vinter':[[1281.6,320.0],[1306.0,333.8],[1321.1,307.0],[1296.8,293.2]],'nya':[[1248.8,345.1],[1290.7,368.8],[1309.4,335.7],[1267.5,312.0]],'gard':[[1255.9,305.3],[1281.5,319.8],[1295.1,295.8],[1269.4,281.3]],'P':[[1276.7,139.9],[1362.6,146.1],[1360.5,176.7],[1274.7,170.6]]}
if __name__=='__main__':
    Z=1.6; im=Image.new('RGB',(int(1000*Z),int(1500*Z)),'white'); d=ImageDraw.Draw(im); T=np.array([260,120]); g=lambda p:tuple(((np.array(p)-T)*Z).tolist()); fo=ImageFont.load_default(26)
    for n,q in POL.items(): d.polygon([g(x) for x in f(q)],fill={'gamla':'#e6dfd0','vinter':'#cfe3e6','nya':'#e5c48a','gard':'#eeeeea','P':'#eeeeee'}[n],outline='black')
    d.line([g(x) for x in list(B)+[B[0]]],fill='red',width=4)
    for i,l in enumerate(L):
        if l['w']=='0.24' and len(l['p'])>3:
            q=[px(p) for p in l['p']]; le=sum(np.linalg.norm(q[k+1]-q[k]) for k in range(len(q)-1)); d.line([g(x) for x in q],fill='#205080',width=2)
            if le>150:
                for fr in (.3,.7):
                    m=q[int(len(q)*fr)]; d.text(g(m),str(i),fill='#b00000',font=fo)
        elif l['w']=='0.24': d.line([g(px(p)) for p in l['p']],fill='#a0a0a0',width=1)
    im.save('lagg.png'); print(im.size)
