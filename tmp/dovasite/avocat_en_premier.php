<?php
// Accueil : « Cabinet d'avocat » en premier sur toute la largeur, Prolitcam en deuxième avec la taille normale.
$m = get_post_meta(1845, '_elementor_data', true); $j = is_array($m) ? $m : json_decode((string) $m, true); $n = 0; $err = '';
$f = function (&$l) use (&$f, &$n, &$err) { foreach ($l as &$e) {
    if ($e['id'] === '61c572c5') {
        $c = &$e['elements'];
        if (($c[0]['id'] ?? '') !== 'd0a5e101' || ($c[1]['id'] ?? '') !== '233e62f2') { $err = 'Ordre des cartes différent : rien changé.'; return; }
        $p = $c[0]; $a = $c[1];
        $a['settings']['custom_css'] = $p['settings']['custom_css']; unset($p['settings']['custom_css']);
        foreach (['height', 'height_tablet', 'height_mobile'] as $k) {
            $x = $p['elements'][0]['settings'][$k] ?? null; $y = $a['elements'][0]['settings'][$k] ?? null;
            if ($y === null) { unset($p['elements'][0]['settings'][$k]); } else { $p['elements'][0]['settings'][$k] = $y; }
            if ($x !== null) { $a['elements'][0]['settings'][$k] = $x; }
        }
        $c[0] = $a; $c[1] = $p; $n++; return;
    }
    if (!empty($e['elements'])) { $f($e['elements']); }
} };
$f($j); if ($err || $n !== 1) { return $err ?: 'Grille absente : rien changé.'; }
update_option('dv_avant_avocat', $m, false);
update_post_meta(1845, '_elementor_data', wp_slash(wp_json_encode($j)));
delete_post_meta(1845, '_elementor_element_cache'); delete_post_meta(1845, '_elementor_css');
if (class_exists('\Elementor\Plugin')) { \Elementor\Plugin::$instance->files_manager->clear_cache(); }
do_action('litespeed_purge_all');
return ['relu' => json_decode(get_post_meta(1845, '_elementor_data', true), true) == $j, 'image' => wp_get_attachment_metadata(2286)['width'] ?? null];
