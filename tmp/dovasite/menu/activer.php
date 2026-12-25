<?php
// Corrige le défilement des liens, le texte du délai et la carte Domaine, puis rend le méga menu visible à tous.
$mu = WPMU_PLUGIN_DIR . '/dovasite-menu.php';
if ((int) get_option('dv_menu_modele') !== 2682 || get_option('dv_menu_actif') || get_option('dv_avant_activation')) { return 'Déjà fait ou état inattendu : rien changé.'; }
$lire = function ($d) { $m = get_post_meta($d, '_elementor_data', true); return is_array($m) ? $m : json_decode((string) $m, true); };
$S = $lire(1612); $F = $lire(390); $code = file_get_contents($mu); if (!is_array($S) || !is_array($F)) { return 'Données illisibles : rien changé.'; }
$av = ['services' => $S, 'pied' => $F, 'module' => $code]; $ok = ['module' => $code === $in['ancien_mu'], 'delai' => 0, 'domaine' => 0];
$chaque = function (&$l, $f) use (&$chaque) { foreach ($l as &$e) { $f($e); if (!empty($e['elements'])) { $chaque($e['elements'], $f); } } };
$chaque($F, function (&$e) use (&$ok) { if ($e['id'] === '9d5f3c1') { array_walk_recursive($e['settings'], function (&$v) use (&$ok) { if ($v === 'Prêt au lancement en 7 jours') { $v = 'Votre site dès 7 jours'; $ok['delai']++; } }); } });
$chaque($S, function (&$e) use (&$ok) { if (($e['settings']['_element_id'] ?? '') === 'hebergement') { foreach ($e['elements'] as &$w) { if (($w['settings']['title'] ?? '') === 'Sur devis') { $w['settings']['title'] = "Inclus la première année dès l'offre Vitrine"; $ok['domaine']++; } } } });
if ($ok != ['module' => true, 'delai' => 1, 'domaine' => 1]) { return ['rien changé', $ok]; }
add_option('dv_avant_activation', $av, '', false); if (!get_option('dv_avant_activation')) { return 'Copie impossible : rien changé.'; }
foreach ([1612 => $S, 390 => $F] as $d => $j) { update_post_meta($d, '_elementor_data', wp_slash(wp_json_encode($j))); delete_post_meta($d, '_elementor_element_cache'); delete_post_meta($d, '_elementor_css'); }
$w = file_put_contents($mu, $in['mu']); if ($w !== strlen($in['mu'])) { file_put_contents($mu, $code); return ['module non écrit, menu non activé', $w]; }
update_option('dv_menu_actif', 1);
\Elementor\Plugin::$instance->files_manager->clear_cache(); do_action('litespeed_purge_all');
return ['relu' => [$lire(1612) == $S, $lire(390) == $F], 'actif' => get_option('dv_menu_actif')];
