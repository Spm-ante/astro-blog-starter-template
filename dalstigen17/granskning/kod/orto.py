import sys; sys.path[:0]=['.','../tomt','../ritning']
import io,contextlib,numpy as np
from lage import *
import os
o=os.getcwd(); os.chdir('../tomt')
with contextlib.redirect_stdout(io.StringIO()): from sweref import to
os.chdir(o)
from PIL import Image,ImageDraw,ImageFont
I=Image.open('hamtat/orto-Ortofoto_0.16.png').convert('RGB').resize((1800,1800),Image.LANCZOS); d=ImageDraw.Draw(I); e,n=688419.657,6593433.681; h=45
def px(x,y): q=np.array(to(list(x),list(y))); return [((a-e+h)/(2*h)*1800,(n+h-b)/(2*h)*1800) for a,b in q]
def poly(p,c,w): q=px([a for a,_ in p],[b for _,b in p]); d.line(q+[q[0]],fill=c,width=w)
R=lambda x0,y0,x1,y1:[(x0,y0),(x1,y0),(x1,y1),(x0,y1)]
if __name__=='__main__':
    Image.open('hamtat/orto-Ortofoto_0.16.png').convert('RGB').resize((1800,1800),Image.LANCZOS).crop((300,200,1500,1700)).save('orto0.png')
    poly([tuple(p) for p in T.GRANS],'red',4); poly(R(0,0,8.9,5.5),'white',4); poly(R(.8,-12.3,9.4,-5.5),'orange',4); poly(R(-1.8,-10.4,5,-1.8),'cyan',4); poly(R(-10.6,1.5,-2,8.3),'yellow',4); poly(R(10.4,-3,16.2,7),'magenta',4)
    I.crop((300,200,1500,1700)).save('orto1.png')
    J=Image.new('RGB',(2400,1500)); J.paste(Image.open('orto0.png'),(0,0)); J.paste(Image.open('orto1.png'),(1200,0)); J.save('orto2.jpg',quality=88)
