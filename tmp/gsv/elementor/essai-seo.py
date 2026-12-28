import re,json,subprocess,html
from concurrent.futures import ThreadPoolExecutor
U=['','envoyer-colis-cameroun-etats-unis/','envoi-colis-cameroun-usa/','contact/','a-propos/','faq/','adresse-usa-colis-cameroun/','tarifs/','achats-assistes-usa/','fret-aerien-usa-cameroun/','regroupement-colis-usa/','blog/','acheter-sur-amazon-depuis-le-cameroun/','prix-envoi-colis-usa-cameroun/','envoyer-telephone-ordinateur-cameroun/','category/import-export/','politique-de-confidentialite/']
def g(u): return subprocess.run(['curl','-sL','-w','\n%{http_code}','-A','Mozilla/5.0 Chrome/140.0','https://gsvbs.com/'+u],capture_output=True,text=True).stdout
with ThreadPoolExecutor(4) as ex: H=list(ex.map(g,U))
for u,h in zip(U,H):
    t=html.unescape(re.search('<title>(.*?)</title>',h)[1]);D=re.findall('<meta name="description" content="([^"]*)',h);X=[json.loads(x) for x in re.findall(r'<script[^>]*ld\+json[^>]*>(.*?)</script>',h,re.S)]
    G=[n for x in X for n in x.get('@graph',[x])]
    print(h[-3:],'/'+u,len(t),t,'|',[len(html.unescape(d)) for d in D],[n['@type'] for n in G],re.findall('<meta name="robots" content="([^,"]*)',h))
    for n in G:
        if u=='' and 'Organization' in str(n['@type']) or n['@type']=='Service' or u=='contact/' and 'Contact' in str(n['@type']) or 'BlogPosting'==n['@type'] and 'amazon' in u: print('   ',json.dumps(n,ensure_ascii=False)[:1500])
for f in ['llms.txt','robots.txt','sitemap_index.xml','author/admin/','page-introuvable-test/','local-sitemap.xml']:
    h=g(f);print('==',f,h[-3:],len(h),re.findall('<title>(.*?)</title>',h)[:1],re.findall('<loc>([^<]*)',h)); 
    if f=='llms.txt': print(h)
