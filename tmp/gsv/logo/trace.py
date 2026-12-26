import numpy as np, json, potrace
from PIL import Image
from scipy import ndimage as nd
K=4
im=Image.open('src.png'); W,H=im.size
a=np.array(im.resize((W*K,H*K),Image.LANCZOS)).astype(int)
yy,xx=np.mgrid[0:H*K,0:W*K]; x=xx/K; y=yy/K
ok=((x-455)**2+(y-458)**2)<446**2
r,g,b=a[...,0],a[...,1],a[...,2]
blue=ok&(b>g+8)&(b>r+12)&(r<128); green=ok&(g>r+10)&(g>b+10)&(b<140); jaune=ok&(r>b+40)&(r>=g)&(b<128)
def tr(m,t=6,o=.35):
    p=potrace.Bitmap(~m).trace(turdsize=t,alphamax=1.0,opttolerance=o); s=[]
    f=lambda q:f'{q.x/K:.2f} {q.y/K:.2f}'
    for c in p:
        s.append('M'+f(c.start_point))
        for q in c.segments: s.append(f'L{f(q.c)}L{f(q.end_point)}' if q.is_corner else f'C{f(q.c1)} {f(q.c2)} {f(q.end_point)}')
        s.append('Z')
    return ''.join(s)
def big(m,n=1):
    l,k=nd.label(m,np.ones((3,3))); s=np.bincount(l.ravel()); s[0]=0; return np.isin(l,np.argsort(s)[::-1][:n])
P={}
# anneau : ce qui touche la couronne extérieure
def ring(m):
    l,k=nd.label(m); s=np.bincount(l.ravel()); out=np.zeros_like(m)
    d=np.hypot(x-455,y-458)
    for i in range(1,k+1):
        if s[i]>3000:
            q=l==i
            if d[q].max()>395: out|=q
    return out
rb,rg,rj=ring(blue),ring(green),ring(jaune)
P['anneau_bleu'],P['anneau_vert'],P['anneau_jaune']=tr(rb),tr(rg),tr(rj)
haut=blue&~rb&(y<424); avion=big(haut); points=haut&~avion
plein=nd.binary_fill_holes(nd.binary_closing(avion,iterations=6))
dans=nd.binary_erosion(plein,iterations=2); avion|=points&dans; points&=~dans
P['avion']=tr(avion,4,.2); P['avion_fond']=tr(plein); P['avion_clair']=tr(nd.binary_opening(avion&(b>128)&(b<215)&(r<60),iterations=3),60)
P['globe']=tr(points,10)
l=(y>424)&(y<620); P['G']=tr(blue&~rb&l); P['S']=tr(green&~rg&l); P['V']=tr(jaune&~rj&l)
P['texte']=tr(blue&~rb&(y>625)&(y<685),6,.2); P['slogan']=tr(blue&~rb&(y>715)&(y<760),6,.2)
P['trait']=tr(green&~rg&(y>685)&(y<710)); P['etoiles']=tr(green&~rg&(y>712)&(y<765))
json.dump(P,open('traces.json','w')); print({k:len(v) for k,v in P.items()})
for n,m in dict(G=blue&~rb&l,S=green&~rg&l,V=jaune&~rj&l,avion=avion,globe=points,texte=blue&~rb&(y>625)&(y<685),slogan=blue&~rb&(y>715)&(y<760)).items():
    q=np.argwhere(m)/K; print(n,q.min(0)[::-1],q.max(0)[::-1])
