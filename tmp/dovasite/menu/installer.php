<?php
// Installe le méga menu en mode caché (dv_menu_actif = 0) et corrige les textes signalés. Vérifie tout avant d'écrire.
if (get_option('dv_menu_modele')) { return 'Déjà installé : rien changé.'; }
$mu = WPMU_PLUGIN_DIR . '/dovasite-menu.php'; if (file_exists($mu)) { return 'Fichier déjà présent : rien changé.'; }
$lire = function ($d) { $m = get_post_meta($d, '_elementor_data', true); return is_array($m) ? $m : json_decode((string) $m, true); };
$D = []; $av = []; foreach ([7, 13, 1612, 1845] as $d) { $D[$d] = $lire($d); if (!is_array($D[$d]) || !$D[$d]) { return "Page $d illisible : rien changé."; } $av[$d] = get_post_meta($d, '_elementor_data', true); }
$ok = [];
$chaque = function (&$l, $f) use (&$chaque) { foreach ($l as &$e) { $f($e); if (!empty($e['elements'])) { $chaque($e['elements'], $f); } } };
$chaque($D[1845], function (&$e) use (&$ok) {
    $ids = ['233e62f2' => 'projet-avocat', '15b41d21' => 'projet-restaurant', 'c608bac' => 'projet-immobilier', '4b42a86f' => 'projet-boutique'];
    if (isset($ids[$e['id']])) { $e['settings']['_element_id'] = $ids[$e['id']]; $ok['cartes'] = ($ok['cartes'] ?? 0) + 1; }
    if ($e['id'] === 'bba91ec') { $e['settings']['editor'] = str_replace('Tes prestations complémentaires', 'Nos prestations complémentaires', $e['settings']['editor'], $n); $ok['tes'] = $n; }
    if ($e['id'] === 'c4ab31c') { $e['settings']['button_url'] = ['url' => 'https://dovasite.com/services/', 'is_external' => '', 'nofollow' => '', 'custom_attributes' => '']; $ok['bouton'] = 1; }
});
$chaque($D[7], function (&$e) use (&$ok) { if ($e['id'] === '31aef44') {
    $t = $e['settings']['editor']; $p = strpos($t, '<p>Pour les <strong'); if ($p === false || strpos($t, 'Mets plutôt tes', $p) === false) { return; }
    $e['settings']['editor'] = trim(substr($t, 0, $p)); $ok['barres'] = (int) (strpos($e['settings']['editor'], 'futurs clients') !== false); } });
$chaque($D[13], function (&$e) use (&$ok) { if ($e['id'] === 'e59b149') { foreach ($e['settings']['form_fields'] as &$c) { if ($c['_id'] === '6e2ec5b' && preg_match('/\R\s*Autre\s*$/u', $c['field_options'])) {
    $c['field_options'] = preg_replace('/\R\s*Autre\s*$/u', "\nApplication web\nRéseaux sociaux\nPublicité en ligne\nMarketing par e-mail\nLogo et identité visuelle\nVidéo animée\nAutre", $c['field_options']); $ok['form'] = 1; } } } });
$pos = array_search('2be6d89', array_column($D[1612], 'id'), true); if ($pos !== false) { array_splice($D[1612], $pos, 0, [$in['section']]); $ok['section'] = 1; }
if ($ok != ['cartes' => 4, 'tes' => 1, 'bouton' => 1, 'barres' => 1, 'form' => 1, 'section' => 1]) { return ['rien changé', $ok]; }

$id = wp_insert_post(['post_type' => 'elementor_library', 'post_status' => 'publish', 'post_title' => 'Méga menu Services'], true);
if (is_wp_error($id)) { return ['rien changé', $id->get_error_message()]; }
update_post_meta($id, '_elementor_edit_mode', 'builder'); update_post_meta($id, '_elementor_template_type', 'container'); update_post_meta($id, '_elementor_version', ELEMENTOR_VERSION);
update_post_meta($id, '_elementor_data', wp_slash(wp_json_encode($in['menu']))); wp_set_object_terms($id, 'container', 'elementor_library_type');
add_option('dv_avant_menu', $av, '', false); if (!get_option('dv_avant_menu')) { return 'Copie impossible : pages non changées.'; }
foreach ($D as $d => $j) { update_post_meta($d, '_elementor_data', wp_slash(wp_json_encode($j))); delete_post_meta($d, '_elementor_element_cache'); delete_post_meta($d, '_elementor_css'); }
add_option('dv_menu_actif', 0); add_option('dv_menu_modele', $id); $w = file_put_contents($mu, $in['mu']);
\Elementor\Plugin::$instance->files_manager->clear_cache(); do_action('litespeed_purge_all');
$r = []; foreach ($D as $d => $j) { $r[$d] = $lire($d) == $j; }
return ['modele' => $id, 'module' => $w, 'relu' => $r, 'ok' => $ok, 'actif' => get_option('dv_menu_actif')];
