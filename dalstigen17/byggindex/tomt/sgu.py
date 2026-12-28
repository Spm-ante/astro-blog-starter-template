import subprocess, re, numpy as np, time, sys
from sweref import to
def q(m,l,x,y,half=50,fmt='text/plain',n=5):
    e,nn=to([x],[y])[0]; u=f'https://minkarta.lantmateriet.se/map/{m}?SERVICE=WMS&VERSION=1.1.1&REQUEST=GetFeatureInfo&LAYERS={l}&QUERY_LAYERS={l}&STYLES=&SRS=EPSG:3006&BBOX={e-half},{nn-half},{e+half},{nn+half}&WIDTH=101&HEIGHT=101&FORMAT=image/png&X=50&Y=50&INFO_FORMAT={fmt}&FEATURE_COUNT={n}'
    return subprocess.run(['curl','-sS','-m','30',u],capture_output=True,text=True).stdout
if __name__=='__main__':
    print('jorddjup till berg (m), 10 m rutor; rader = y')
    for y in (30,20,10,3,-3,-9,-15,-25,-35):
        r=[]
        for x in (-15,-5,5,15,25): t=q('sgu-misc','SE.GOV.SGU.MISC.JORDDJUPSMODELL.RASTER_INTERVALL',x,y); m=re.search(r'= ([\d.]+)',t); r.append(m.group(1) if m else '?'); time.sleep(.2)
        print(y,r)
    for m,l in (('sgu-jord','JORD_25K_Grundlager'),('sgu-jord','SE.GOV.SGU.JORD.GRUNDLAGER.25K'),('sgu-jord','SE.GOV.SGU.JORD.YTLAGER_JY1.25K'),('sgu-misc','SE.GOV.SGU.MISC.JORDDJUPSMODELL.JORDARTSKARTOR'),('sgu-misc','SE.GOV.SGU.MISC.JORDDJUPSMODELL.JORDDJUPSUPPGIFT'),('sgu-misc','SE.GOV.SGU.MISC.JORDDJUPSMODELL.SPRICKZONER')):
        print('==',l,re.sub(r'\s+',' ',q(m,l,5,-9))[:500])
