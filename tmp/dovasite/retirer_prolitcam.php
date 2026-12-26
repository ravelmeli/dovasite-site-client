<?php
// Retire Prolitcam de l'accueil (1845), du méga menu (2682) et de la page Création de site (2684). Copie d'abord. Rien d'autre ne change.
if (get_option('dv_avant_retrait_prolitcam')) { return 'Déjà fait : rien changé.'; }
$lire = function ($d) { $m = get_post_meta($d, '_elementor_data', true); return is_array($m) ? $m : json_decode((string) $m, true); };
$A = $lire(1845); $M = $lire(2682); $C = $lire(2684); if (!is_array($A) || !is_array($M) || !is_array($C)) { return 'Données illisibles : rien changé.'; }
$av = ['accueil' => $A, 'menu' => $M, 'creation' => $C, 'texte' => get_post(2684)->post_content]; $n = ['carte' => 0, 'avocat' => 0, 'image' => 0, 'lien' => 0, 'textes' => 0];
$va = function (&$l, $f) use (&$va) { foreach ($l as &$e) { $f($e); if (!empty($e['elements'])) { $va($e['elements'], $f); } } };
$va($A, function (&$e) use (&$n) {
    if ($e['id'] === '61c572c5') { $k = count($e['elements']); $e['elements'] = array_values(array_filter($e['elements'], function ($x) { return $x['id'] !== 'd0a5e101'; })); $n['carte'] += $k - count($e['elements']); }
    if ($e['id'] === '233e62f2') { $e['settings']['custom_css'] = ''; $h = &$e['elements'][0]['settings']; $h['height']['size'] = 370; $h['height_mobile']['size'] = 158; unset($h['height_tablet']); $n['avocat']++; } });
$va($M, function (&$e) use (&$n) {
    if (!empty($e['elements'])) { $k = count($e['elements']); $e['elements'] = array_values(array_filter($e['elements'], function ($x) { return !(($x['widgetType'] ?? '') === 'image' && strpos($x['settings']['link']['url'] ?? '', 'prolitcam.com') !== false); })); $n['image'] += $k - count($e['elements']); }
    if (($e['widgetType'] ?? '') === 'icon-list') { $k = count($e['settings']['icon_list']); $e['settings']['icon_list'] = array_values(array_filter($e['settings']['icon_list'], function ($x) { return strpos($x['link']['url'] ?? '', 'prolitcam.com') === false; })); $n['lien'] += $k - count($e['settings']['icon_list']); } });
$h = $C[0]['elements'][0]['settings']['html'] ?? ''; foreach ($in['r'] as [$a, $b]) { if (substr_count($h, $a) === 1) { $h = str_replace($a, $b, $h); $n['textes']++; } } $C[0]['elements'][0]['settings']['html'] = $h;
if ($n !== ['carte' => 1, 'avocat' => 1, 'image' => 1, 'lien' => 1, 'textes' => 3] || stripos(wp_json_encode([$A, $M, $C]), 'prolitcam') !== false) { return ['rien changé', $n]; }
add_option('dv_avant_retrait_prolitcam', $av, '', false); if (!get_option('dv_avant_retrait_prolitcam')) { return 'Copie impossible : rien changé.'; }
foreach ([1845 => $A, 2682 => $M, 2684 => $C] as $d => $j) { update_post_meta($d, '_elementor_data', wp_slash(wp_json_encode($j))); delete_post_meta($d, '_elementor_element_cache'); delete_post_meta($d, '_elementor_css'); }
global $wpdb; $wpdb->update($wpdb->posts, ['post_content' => str_replace($in['r'][2][0], $in['r'][2][1], $av['texte'])], ['ID' => 2684]); clean_post_cache(2684);
\Elementor\Plugin::$instance->files_manager->clear_cache(); do_action('litespeed_purge_all');
return ['fait' => $n, 'relu' => [$lire(1845) == $A, $lire(2682) == $M, $lire(2684) == $C]];
