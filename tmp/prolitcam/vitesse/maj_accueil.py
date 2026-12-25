"""Accueil 8524 : photo en WebP (version mobile allégée), vignette du titre plus petite, titres des trois cartes en h2."""
import json,sys
code=r'''$id = 8524; $dm = \Elementor\Plugin::$instance->documents; $doc = $dm->get($id, false);
$old = get_post_meta($id, '_elementor_data', true); $d = json_decode($old, true); $set = (array) get_post_meta($id, '_elementor_page_settings', true);
if (!is_array($d) || empty($set['custom_css'])) { return 'Accueil illisible'; }
$css1 = '.elementor-8524 .pl-card h3.elementor-heading-title{font-size:30px}';
$css2 = '.elementor-8524 .pl-card :is(h2,h3).elementor-heading-title{font-size:30px;line-height:1.2;letter-spacing:-.02em}';
if (substr_count($set['custom_css'], $css1) !== 1) { return 'Style des cartes introuvable, rien modifie'; }
$up = wp_upload_dir(); $img = [];
foreach (['accueil-eleveur-prolitcam' => 'Éleveur avec sa volaille', 'accueil-eleveur-prolitcam-mobile' => 'Éleveur avec sa volaille (téléphone)', 'accueil-oeufs-prolitcam' => 'Œufs frais'] as $n => $t) {
	$rel = '2026/12/' . $n . '.webp'; $f = $up['basedir'] . '/' . $rel; if (!is_file($f)) { return 'Image absente ' . $n; }
	$q = get_posts(['post_type' => 'attachment', 'post_status' => 'any', 'meta_key' => '_wp_attached_file', 'meta_value' => $rel, 'fields' => 'ids', 'numberposts' => 1]);
	if ($q) { $a = $q[0]; } else { $a = wp_insert_attachment(['post_title' => $t, 'post_mime_type' => 'image/webp', 'post_status' => 'inherit'], $f); $s = getimagesize($f); wp_update_attachment_metadata($a, ['width' => $s[0], 'height' => $s[1], 'file' => $rel, 'filesize' => filesize($f), 'sizes' => []]); update_post_meta($a, '_wp_attachment_image_alt', $t); }
	$img[$n] = ['id' => $a, 'url' => $up['baseurl'] . '/' . $rel];
}
$c = ['fond' => 0, 'pill' => 0, 'h2' => 0];
$w = function (&$l) use (&$w, &$c, $img) { foreach ($l as &$e) { $s = &$e['settings'];
	if ($e['id'] === 'df3da4a' && strpos($s['background_image']['url'] ?? '', 'Prolicam-1.png')) { $s['background_image'] = $img['accueil-eleveur-prolitcam']; $s['background_image_mobile'] = $img['accueil-eleveur-prolitcam-mobile']; $c['fond']++; }
	if ($e['id'] === '6d82cb5') { $s['title'] = str_replace('https://prolitcam.com/wp-content/uploads/2022/06/Untitled-design.jpg', $img['accueil-oeufs-prolitcam']['url'], $s['title'], $k); $c['pill'] += $k; }
	if (($e['widgetType'] ?? '') === 'heading' && ($s['header_size'] ?? '') === 'h3' && in_array($s['title'] ?? '', ['Aliments', 'Poussins', 'Matériel'], true)) { $s['header_size'] = 'h2'; $c['h2']++; }
	unset($s); if (!empty($e['elements'])) { $w($e['elements']); } } };
$w($d); if ($c !== ['fond' => 1, 'pill' => 1, 'h2' => 3]) { return ['Accueil different de prevu, rien modifie', $c]; }
update_option('pl_accueil_avant_vitesse', ['data' => $old, 'settings' => $set], false);
$ok = $doc->save(['elements' => $d, 'settings' => array_merge($set, ['custom_css' => str_replace($css1, $css2, $set['custom_css']), 'post_status' => 'publish'])]);
$n = get_post_meta($id, '_elementor_page_settings', true);
return [$ok, $c, $img, get_post_status($id), strpos($n['custom_css'], $css2) !== false, array_keys($set), array_keys($n), get_page_template_slug($id), (int) get_option('page_on_front')];'''
json.dump({'code':code,'novamira_review':{'attention':5,'summary':'Updates the homepage for speed, as the owner asked: lighter hero photo and title thumbnail, and three card headings moved from h3 to h2 with the same look. The previous version is saved for rollback.','request_id':'vit3'}},open(sys.argv[1]+'/vit3.json','w'))
