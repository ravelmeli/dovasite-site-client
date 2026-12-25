import json
code=r'''$p = wc_get_product(252); $d = str_replace('Mortalité Réduite :', 'Soutien à la Santé :', $p->get_description(), $n); if ($n === 1) { $p->set_description($d); $p->save(); } return [$n, strpos(wc_get_product(252)->get_description(), 'Mortalité Réduite') === false];'''
json.dump({'code':code,'novamira_review':{'attention':3,'summary':'Softens the matching subtitle on the Bio Earn product sheet.','request_id':'ad2'}},open('ad2.json','w'))
