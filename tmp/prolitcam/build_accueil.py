"""Assemble la maquette : python3 build_accueil.py <dossier_images> <sortie.html> [gabarit]"""
import sys,io,base64,re,glob,os
from PIL import Image
src,out=sys.argv[1:3]; tpl=sys.argv[3] if len(sys.argv)>3 else 'accueil.template.html'; t=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),tpl),encoding='utf-8').read()
W={'a1':1672,'a0':1100,'qw':760,'logo':400,'mat':800,'sq':768,'ferme':800,'lapin':1000,'eleveur':900,'cveto':760,'csac':420,'cabreuvoir':471}
def uri(k):
    im=Image.open(glob.glob(f'{src}/{k}.*')[0]).convert('RGBA' if k=='eleveur' or k in ('csac','cpoule','cabreuvoir','cveto') else 'RGB')
    if k=='logo': im=im.crop((10,90,1080,880))
    im.thumbnail((W.get(k,600),4000)); b=io.BytesIO(); im.save(b,'WEBP',quality=80)
    return 'data:image/webp;base64,'+base64.b64encode(b.getvalue()).decode()
c={k:uri(k) for k in set(re.findall('@@(\\w+)@@',t))}
open(out,'w',encoding='utf-8').write(re.sub('@@(\\w+)@@',lambda m:c[m[1]],t)); print(os.path.getsize(out)//1024,'KB')
