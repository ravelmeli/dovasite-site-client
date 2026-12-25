"""Enregistre la page dans le brouillon : python3 push.py <page.json> <id>. Refuse toute page qui n'est pas un brouillon."""
import sys,json,subprocess,tempfile
d=open(sys.argv[1]).read();pid=int(sys.argv[2]);assert 'PLJSON' not in d
code="$d = json_decode(<<<'PLJSON'\n"+d+"\nPLJSON, true);\nif (!is_array($d)) { return 'JSON illisible'; }\n$id = %d;\nif (get_post_status($id) !== 'draft') { return 'Pas un brouillon, rien modifie'; }\n$doc = \\Elementor\\Plugin::$instance->documents->get($id, false);\nif (!$doc) { return 'Document introuvable'; }\n$ok = $doc->save(['elements' => $d['elements'], 'settings' => array_merge($doc->get_settings(), $d['settings'], ['post_status' => 'draft'])]);\nreturn ['ok' => $ok, 'statut' => get_post_status($id), 'modele' => get_post_meta($id, '_wp_page_template', true), 'taille' => strlen((string) get_post_meta($id, '_elementor_data', true)), 'accueil' => get_option('page_on_front')];"%pid
f=tempfile.NamedTemporaryFile('w',suffix='.json',delete=False);json.dump({'code':code,'novamira_review':{'attention':3,'summary':f'Saves the approved design into draft page {pid} only; it refuses to run if that page is not a draft.','request_id':'home2'}},f);f.close()
r=subprocess.run(['novamira','--site','prolitcam.com','--yes','run','novamira/execute-php','--input','@'+f.name,'--json'],capture_output=True,text=True)
try:x=json.loads(r.stdout).get('data');print(json.dumps(x.get('return_value') or x,ensure_ascii=False)[:1500],(x.get('errors') or '')and json.dumps(x['errors'])[:800])
except Exception:print(r.stdout[:800],r.stderr[:500])
