"""Met en ligne À propos et Contact (anciennes versions copiées en brouillon), et ajoute Boutique au menu et Contact au pied de page."""
import sys,json,subprocess
S=sys.argv[1];P={}
for n,i in (('apropos',815),('contact',816)):P[i]=json.load(open(f'{S}/{n}.json'))
d=json.dumps({'pages':P,'hcss':open('header.css').read()},ensure_ascii=False);assert 'PLJSON' not in d
code="$in = json_decode(<<<'PLJSON'\n"+d+"\nPLJSON, true);\n"+r'''if (!is_array($in)) { return 'JSON illisible'; }
$o = []; $copies = [815 => [8549, 'À propos (ancienne version)', '2026-09-26 13:42:46'], 816 => [8550, 'Contact (ancienne version)', '2026-10-15 09:20:44']]; $dm = \Elementor\Plugin::$instance->documents;
foreach ($copies as $id => $c) { if (get_post_field('post_modified', $id) !== $c[2] || get_post_status($c[0]) !== 'draft') { return 'Page ' . $id . ' modifiee entre-temps, rien modifie'; } }
foreach ($copies as $id => $c) {
$old = get_post_meta($id, '_elementor_data', true); if (!is_string($old) || strlen($old) < 100) { return 'Ancien contenu illisible pour ' . $id; }
wp_update_post(['ID' => $c[0], 'post_title' => $c[1], 'post_content' => wp_slash(get_post_field('post_content', $id)), 'post_status' => 'draft']);
update_post_meta($c[0], '_elementor_data', wp_slash($old)); $ps = get_post_meta($id, '_elementor_page_settings', true); if ($ps) { update_post_meta($c[0], '_elementor_page_settings', $ps); } else { delete_post_meta($c[0], '_elementor_page_settings'); }
if (get_post_meta($c[0], '_elementor_data', true) !== $old) { return 'Copie incomplete pour ' . $id . ', page publique intacte'; }
update_post_meta($id, '_elementor_edit_mode', 'builder'); $doc = $dm->get($id, false); $new = $in['pages'][$id];
$o[$id] = [$doc->save(['elements' => $new['elements'], 'settings' => ['template' => 'elementor_canvas', 'custom_css' => $new['settings']['custom_css'], 'post_status' => 'publish']]), get_post_status($id), strlen($old)]; }
$h = $dm->get(8539, false); $e = $h->get_elements_data(); $w = &$e[0]['elements'][0]['elements'][0]['elements'][1]; if (($w['widgetType'] ?? '') !== 'icon-list') { $o['menu'] = 'menu introuvable'; } else { $l = $w['settings']['icon_list']; if (!in_array('Boutique', wp_list_pluck($l, 'text'), true)) { $n = $l[1]; $n['_id'] = 'b0ut1qe'; $n['text'] = 'Boutique'; $n['link']['url'] = 'https://prolitcam.com/shop-grocery-store-v1/'; array_splice($l, 2, 0, [$n]); $w['settings']['icon_list'] = $l; } unset($w); $o['menu'] = [$h->save(['elements' => $e, 'settings' => array_merge($h->get_settings(), ['custom_css' => $in['hcss'], 'post_status' => 'publish'])]), wp_list_pluck($l, 'text')]; }
$f = $dm->get(8540, false); $j = wp_json_encode($f->get_elements_data()); $a = wp_json_encode('<li><a href="https://prolitcam.com/blog/">Blog</a></li>'); $a = substr($a, 1, -1); $b = substr(wp_json_encode('<li><a href="https://prolitcam.com/contact/">Contact</a></li>'), 1, -1);
if (strpos($j, $b) === false && substr_count($j, $a) === 1) { $o['pied'] = $f->save(['elements' => json_decode(str_replace($a, $a . $b, $j), true), 'settings' => array_merge($f->get_settings(), ['post_status' => 'publish'])]); } else { $o['pied'] = 'inchange'; }
return $o;'''
json.dump({'code':code,'novamira_review':{'attention':6,'summary':'Replaces the Contact and About pages, keeping draft copies of the old ones, and adds Shop to the menu and Contact to the footer, as the site owner asked.','request_id':'pages2'}},open(S+'/mj.json','w'))
r=subprocess.run(['novamira','--site','prolitcam.com','--yes','run','novamira/execute-php','--input','@'+S+'/mj.json','--json'],capture_output=True,text=True);x=json.loads(r.stdout).get('data') or r.stdout;c=x.get('novamira_confirmation') if isinstance(x,dict) else None
print((c['code'],c.get('request_id')) if c else json.dumps({k:x.get(k) for k in('return_value','errors','error_message')},ensure_ascii=False)[:1500])
