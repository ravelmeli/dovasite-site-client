"""Prépare un appel Novamira execute-php. N'envoie rien.
Usage : python3 preparer_php.py code.php appel.json --resume "What it changes and why" --attention 5 --id maj1 [--donnees donnees.json]
Le PHP (sans balise <?php) lit les données dans $in et renvoie son résultat avec return."""
import argparse, json
p = argparse.ArgumentParser()
p.add_argument('code'); p.add_argument('sortie')
p.add_argument('--resume', required=True); p.add_argument('--attention', type=int, required=True, choices=range(11))
p.add_argument('--id', required=True); p.add_argument('--donnees')
a = p.parse_args()
code = open(a.code, encoding='utf-8').read().strip()
if code.startswith('<?php'): code = code[5:].lstrip()
if a.donnees:
    d = json.dumps(json.load(open(a.donnees, encoding='utf-8')), ensure_ascii=False)
    assert 'PLJSON' not in d, 'Le mot PLJSON est réservé'
    code = "$in = json_decode(<<<'PLJSON'\n" + d + "\nPLJSON, true);\nif (!is_array($in)) { return 'JSON illisible'; }\n" + code
json.dump({'code': code, 'novamira_review': {'attention': a.attention, 'summary': a.resume, 'request_id': a.id}}, open(a.sortie, 'w', encoding='utf-8'), ensure_ascii=False)
print(a.sortie, len(code), 'caractères')
