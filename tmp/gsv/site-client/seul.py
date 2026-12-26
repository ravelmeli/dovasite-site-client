"""Regroupe dist/ en un seul fichier HTML."""
import base64, glob, os, re, sys
d, sortie = sys.argv[1], sys.argv[2]
h = open(d + '/index.html', encoding='utf-8').read()
js = open(glob.glob(d + '/assets/*.js')[0], encoding='utf-8').read(); css = open(glob.glob(d + '/assets/*.css')[0], encoding='utf-8').read()
for f in glob.glob(d + '/assets/*.webp'):
    js = js.replace('/assets/' + os.path.basename(f), 'data:image/webp;base64,' + base64.b64encode(open(f, 'rb').read()).decode())
h = re.sub(r'<script type="module"[^>]*></script>', '', h); h = re.sub(r'<link rel="stylesheet" crossorigin[^>]*>', '', h)
h = h.replace('</head>', '<meta name="robots" content="noindex"><style>' + css + '</style></head>').replace('</body>', '<script type="module">' + js.replace('</script', '<\\/script') + '</script></body>')
open(sortie, 'w', encoding='utf-8').write(h); print(len(h) // 1024, 'Ko')
