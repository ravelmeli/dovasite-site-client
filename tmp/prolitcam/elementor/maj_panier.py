"""Met en ligne la page Panier (996) ; l'ancienne version est copiée dans le brouillon 8596."""
import sys,json
S=sys.argv[1];d=json.dumps(json.load(open(S+'/panier.json')),ensure_ascii=False);assert 'PLJSON' not in d
code="$in = json_decode(<<<'PLJSON'\n"+d+"\nPLJSON, true);\n"+r'''if (!is_array($in)) { return 'JSON illisible'; } $dm = \Elementor\Plugin::$instance->documents;
if (get_post_field('post_modified', 996) !== '2026-08-23 09:10:02' || get_post_status(8596) !== 'draft') { return 'Page modifiee entre-temps, rien modifie'; }
$old = get_post_meta(996, '_elementor_data', true); if (!$old) { return 'Ancien contenu illisible'; }
wp_update_post(['ID' => 8596, 'post_title' => 'Panier (ancienne version)', 'post_content' => wp_slash(get_post_field('post_content', 996)), 'post_status' => 'draft']); update_post_meta(8596, '_elementor_data', wp_slash($old)); delete_post_meta(8596, '_elementor_page_settings');
if (get_post_meta(8596, '_elementor_data', true) !== $old) { return 'Copie incomplete, page publique intacte'; }
$doc = $dm->get(996, false); $ok = $doc->save(['elements' => $in['elements'], 'settings' => ['template' => 'elementor_canvas', 'custom_css' => $in['settings']['custom_css'], 'post_status' => 'publish']]);
return [$ok, get_post_status(996), get_permalink(996), wc_get_page_id('cart'), strpos(get_post_field('post_content', 996), 'demosites') === false];'''
json.dump({'code':code,'novamira_review':{'attention':5,'summary':'Replaces the cart page with a French version in the new design, as the site owner asked; the old page is kept as a draft.','request_id':'cart5'}},open(S+'/mjp.json','w'))
