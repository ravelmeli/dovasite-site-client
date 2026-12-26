for i in ${1:-26 27 28 29}; do (novamira --site gsvbs.com --yes run novamira/execute-php --input @r$i.json --json --max-output 3000000 2>/dev/null > r$i.out; python3 - $i <<'Y'
import json,base64,gzip,sys,re
i=sys.argv[1];d=json.load(open(f'r{i}.out'));v=d.get('data',d).get('return_value')
if not isinstance(v,str): print(i,str(d)[:500]);sys.exit()
h=gzip.decompress(base64.b64decode(v)).decode()
F=[re.search(r'https://fonts.googleapis[^\'"]+',m)[0] for m in re.findall(r'<link[^>]*fonts.googleapis[^>]*>',open('live.html').read()) if 'Roboto' not in m]
if 'Jakarta+Sans' not in h: h=h.replace('</head>',''.join(f"<link rel='stylesheet' href='{u}'>" for u in F)+'</head>')
open(f'p{i}.html','w').write(h);print(i,'ok',len(h)//1024)
Y
) & done; wait
