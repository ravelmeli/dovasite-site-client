"""Met la boutique (458), les catégories (464) et les fiches produits (475) au nouveau style.
Le style va dans le CSS du kit (7) ; l'ancien contenu est renvoyé en réponse pour sauvegarde.
Retour arrière : retirer du kit le bloc « Boutique, catégories et fiches produits »."""
import json,sys
css=open('boutique.css').read()
T={'You may be interested in...':'Vous aimerez aussi','In Stock':'En stock','Out of Stock':'En rupture de stock','On Backorder':'Sur commande','customer reviews':'avis','customer review':'avis','No Posts Found!':'Aucun produit trouvé.','Add to Cart':'Ajouter au panier','Select Options':'Choisir les options','View Products':'Voir les produits'}
d=json.dumps({'css':css,'t':T},ensure_ascii=False);assert 'PLJSON' not in d
code="$in = json_decode(<<<'PLJSON'\n"+d+"\nPLJSON, true);\n"+r'''if (!is_array($in)) { return 'JSON illisible'; }
$dm = \Elementor\Plugin::$instance->documents; $wm = \Elementor\Plugin::$instance->widgets_manager; $o = []; $old = [];
foreach ([458, 464, 475] as $i) { $old[$i] = $dm->get($i, false)->get_elements_data(); if (!$old[$i]) { return 'Modele ' . $i . ' illisible, rien modifie'; } }
$n = 0; $tr = function ($v) use (&$tr, $in, &$n) { if (is_array($v)) { return array_map($tr, $v); } if (is_string($v) && isset($in['t'][trim($v)])) { $n++; return $in['t'][trim($v)]; } return $v; };
$walk = function ($els) use (&$walk, $tr, $wm, $in, &$n) { foreach ($els as $k => $e) { if ($e['elType'] === 'widget') { $s = $tr((array) $e['settings']); $t = $wm->get_widget_types($e['widgetType']); if ($t && $e['widgetType'] !== 'wpr-woo-grid') { foreach ($t->get_controls() as $c => $x) { $df = $x['default'] ?? null; if (!isset($s[$c]) && is_string($df) && isset($in['t'][trim($df)])) { $s[$c] = $in['t'][trim($df)]; $n++; } } } if ($e['widgetType'] === 'wpr-woo-grid' && isset($s['query_posts_per_page'])) { $s['query_posts_per_page'] = 12; } $els[$k]['settings'] = $s; } if (!empty($e['elements'])) { $els[$k]['elements'] = $walk($e['elements']); } } return $els; };
foreach ($old as $i => $e) { $n = 0; $e = $walk($e);
if ($i === 458 && strpos(wp_json_encode($e), 'pl-bt') === false) { $w = [['id' => 'b1a7c01', 'elType' => 'widget', 'widgetType' => 'heading', 'settings' => ['title' => 'La boutique', 'header_size' => 'h1', '_css_classes' => 'pl-bt'], 'elements' => []], ['id' => 'b1a7c02', 'elType' => 'widget', 'widgetType' => 'text-editor', 'settings' => ['editor' => '<p>Matières premières, matériel d’élevage et autres produits pour votre ferme. Commandez directement sur WhatsApp.</p>', '_css_classes' => 'pl-bs'], 'elements' => []]]; $e[0]['elements'][0]['elements'] = array_merge($w, $e[0]['elements'][0]['elements']); }
$doc = $dm->get($i, false); $o[$i] = [$doc->save(['elements' => $e, 'settings' => array_merge($doc->get_settings(), ['post_status' => 'publish'])]), $n, get_post_status($i)]; }
$k = get_post_meta(7, '_elementor_page_settings', true); $c = $k['custom_css'] ?? ''; $m = '/* Boutique, catégories et fiches produits */'; $p = strpos($c, $m); if ($p !== false) { $c = rtrim(substr($c, 0, $p)); }
$k['custom_css'] = $c . "\n" . $in['css']; update_post_meta(7, '_elementor_page_settings', wp_slash($k)); \Elementor\Plugin::$instance->files_manager->clear_cache();
$o['kit'] = [strlen($c), strlen($k['custom_css']), get_post_meta(7, '_elementor_page_settings', true)['custom_css'] === $k['custom_css']]; $o['ancien'] = $old; return $o;'''
json.dump({'code':code,'novamira_review':{'attention':5,'summary':'Restyles the shop, category and product pages in the new design and translates their last English labels, as the site owner asked.','request_id':'bout1'}},open(sys.argv[1]+'/mb.json','w'))
