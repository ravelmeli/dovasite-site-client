import sys,re,base64,subprocess,html
from concurrent.futures import ThreadPoolExecutor
from urllib.parse import urljoin
E='/home/user/dovasite-site-client/tmp/gsv/elementor/'
UA='Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0 Safari/537.36'
def get(u): return subprocess.run(['curl','-sfL','--compressed','-m','25','-A',UA,u],capture_output=True).stdout
def data(u,t): return 'data:'+t+';base64,'+base64.b64encode(get(u)).decode()
h=open('p'+sys.argv[1]+'.html').read()
F=[re.search(r'https://fonts.googleapis[^\'"]+',m)[0] for m in re.findall(r'<link[^>]*fonts.googleapis[^>]*>',open('live.html').read()) if 'Roboto' not in m]
if 'Jakarta+Sans' not in h: h=h.replace('</head>',''.join(f"<link rel='stylesheet' href='{u}'>" for u in F)+'</head>')
L=[m for m in re.finditer(r'<link[^>]*rel=.stylesheet[^>]*>',h)]; U=[html.unescape(re.search(r'href=[\'"]([^\'"]+)',m[0])[1]) for m in L]
with ThreadPoolExecutor(8) as ex: C=list(ex.map(lambda u:get(u).decode() ,[u for u in U]))
css=''
for u,c in zip(U,C):
    if 'Roboto' in u: continue
    if 'googleapis' in u:
        c=''.join(b for n,b in re.findall(r'/\* ([\w-]+) \*/\s*(@font-face\s*\{[^}]*\})',c) if n in('latin','latin-ext') and 'normal' in b)
    print(len(c),u[:95]); assert c or 'Roboto' in u,u
    css+='\n'+re.sub(r'url\((["\']?)(?!data:|#)([^)"\']+)\1\)',lambda m:'url('+urljoin(u,m[2])+')',c)
fonts=sorted(set(re.findall(r'url\((https://fonts.gstatic[^)]+)\)',css)))
with ThreadPoolExecutor(8) as ex: D=dict(zip(fonts,ex.map(lambda u:data(u,'font/woff2'),fonts)))
for u,d in D.items(): css=css.replace(u,d)
print('polices',len(fonts))
for m in reversed(L): h=h[:m.start()]+h[m.end():]
ld=''
page=re.search(r'<style id="css-page">(.*?)</style>',h,re.S)
h=re.sub(r'<script\b.*?</script>','',h,flags=re.S); h=re.sub(r'<link[^>]*>','',h)
h=re.sub(r'\ssrcset="[^"]*"|\ssizes="[^"]*"|\sloading="lazy"','',h)
for u in set(re.findall(r'<img[^>]*\ssrc="([^"]+)"',h)): h=h.replace(u,data(u,'image/webp' if u.endswith('webp') else 'image/jpeg' if u.endswith('jpg') else 'image/png'))
h=h.replace(' e-parent"',' e-parent e-lazyloaded"')
stop="document.addEventListener('submit',function(e){e.preventDefault();e.stopImmediatePropagation();var b=e.target.querySelector('button[type=submit],button');if(b){var t=b.innerHTML;b.textContent='Aperçu : envoi désactivé';setTimeout(function(){b.innerHTML=t},2200)}},true);"
h=h.replace('</head>',lambda m:'<style>'+css+'</style></head>') if False else h.replace('</head>','<style>'+css+'</style></head>')
h=h.replace('</body>','<script>'+stop+open(E+'page.js').read()+open(E+'animer.js').read()+open(E+'faq.js').read()+open(E+'etiquette.js').read()+open(E+'date.js').read()+open(E+'achat.js').read()+open(E+'export.js').read()+'</script></body>')
open('GSV-page-'+sys.argv[2]+'.html','w').write(h); print(len(h)//1024,'Ko','reste externe:',set(re.findall(r'(?:src|url\()["=]*(https?://[^"\')]+)',h)))
