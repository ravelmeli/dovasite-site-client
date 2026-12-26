"""Prépare les données de mettre_en_ligne.php et la nouvelle version locale du fichier du menu. Usage : python3 preparer.py essai.json reel.json"""
import hashlib, json, os, sys
ici = os.path.dirname(os.path.abspath(__file__))
f = ici + '/../menu/dovasite-menu.php'
s = open(f, encoding='utf-8').read()
css = open(ici + '/ajout.css', encoding='utf-8').read()
fin = '.dvm-mb div b{flex:none;color:#CEF043;font-weight:500;font-size:12px;white-space:nowrap}\n'
r = [[fin, fin + css],
     ['q.textContent=c.textContent.trim()', "q.innerHTML='<span>'+c.querySelector('.elementor-icon-list-text').innerHTML+'</span>'"],
     ["'.dvm-col:first-child a'", "'.dvm-col:first-child a,.dvm-aud a'"]]
n = s
for a, b in r:
    assert n.count(a) == 1, a
    n = n.replace(a, b)
md = lambda t: hashlib.md5(t.encode()).hexdigest()
d = {'c': json.load(open(ici + '/contenu.json', encoding='utf-8')), 'r': r, 'avant': md(s), 'apres': md(n)}
json.dump({**d, 'essai': 1}, open(sys.argv[1], 'w'), ensure_ascii=False)
json.dump(d, open(sys.argv[2], 'w'), ensure_ascii=False)
open(ici + '/dovasite-menu.nouveau.php', 'w', encoding='utf-8').write(n)
print(d['avant'], d['apres'])
