"""Assemble un fichier d'essai autonome (police intégrée). Usage : python3 assembler.py sortie.html"""
import base64, os, re, subprocess, sys
ici = os.path.dirname(os.path.abspath(__file__))
r = lambda f: open(os.path.join(ici, f), encoding='utf-8').read()
UA = 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0.0.0 Safari/537.36'
get = lambda u: subprocess.run(['curl', '-sf', '-A', UA, u], capture_output=True, check=True).stdout
f = get('https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@62..125,400..800&display=swap').decode()
f = ''.join(re.findall(r'/\* latin \*/\s*(@font-face\s*{.*?})', f, re.S))
assert f.count('@font-face') == 1, f[:300]
for u in set(re.findall(r'https://[^)]+', f)):
    f = f.replace(u, 'data:font/woff2;base64,' + base64.b64encode(get(u)).decode())
o = ('<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex">'
     '<title>GSV Business Solutions : aperçu de l\'accueil</title><style>' + f + r('page.css') + '</style></head><body>' + r('page.html') + '<script>' + r('page.js') + '</script></body></html>')
open(sys.argv[1], 'w', encoding='utf-8').write(o)
print(len(o) // 1024, 'Ko')
