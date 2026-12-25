<?php
// Rangées de la grille des projets à la hauteur de leur contenu ; redirection de l'ancienne adresse de l'article 367.
$m = get_post_meta(1845, '_elementor_data', true); $j = is_array($m) ? $m : json_decode($m, true); $av = null; $n = 0;
$f = function (&$l) use (&$f, &$av, &$n) { foreach ($l as &$e) { if ($e['id'] === '61c572c5') { $av = array_filter($e['settings'], fn($k) => strpos($k, 'grid_rows') === 0, ARRAY_FILTER_USE_KEY); $e['settings']['grid_rows_grid'] = ['unit' => 'custom', 'size' => 'auto', 'sizes' => []]; $n++; } if (!empty($e['elements'])) { $f($e['elements']); } } };
$f($j); if ($n !== 1) { return 'Grille absente : rien changé.'; }
add_option('dv_avant_retouches_1', ['grid_rows' => $av], '', false);
update_post_meta(1845, '_elementor_data', wp_slash(wp_json_encode($j)));
delete_post_meta(1845, '_elementor_element_cache'); delete_post_meta(1845, '_elementor_css');
$r = 'module Rank Math absent';
if (class_exists('\RankMath\Redirections\DB')) {
    $r = \RankMath\Redirections\DB::add(['sources' => [['pattern' => 'le-blog-pourra-ensuite-soutenir-tes-prestations-seo', 'comparison' => 'exact', 'ignore' => '']], 'url_to' => get_permalink(367), 'header_code' => 301, 'status' => 'active']);
}
if (class_exists('\Elementor\Plugin')) { \Elementor\Plugin::$instance->files_manager->clear_cache(); }
do_action('litespeed_purge_all');
// Lecture seule : réglage des formulaires et de la redirection générale
$g = get_option('rank-math-options-general'); $code = [];
foreach (['wpr-addons-pro', 'royal-elementor-addons'] as $p) {
    $it = new RecursiveIteratorIterator(new RecursiveDirectoryIterator(WP_PLUGIN_DIR . '/' . $p, FilesystemIterator::SKIP_DOTS));
    foreach ($it as $x) { if ($x->getExtension() !== 'php') { continue; } foreach (file($x) as $i => $t) { if (preg_match('/email_to|wp_mail\(/', $t)) { $code[] = basename($x) . ':' . ($i + 1) . ' ' . substr(trim($t), 0, 190); } } }
}
global $wpdb;
return ['grille_avant' => $av, 'redirection' => $r, 'modules' => get_option('rank_math_modules'), 'fallback' => [$g['redirections_fallback'] ?? null, $g['redirections_custom_url'] ?? null], 'code' => array_slice($code, 0, 25), 'wpr' => $wpdb->get_results("SELECT option_name, LEFT(option_value,120) v FROM {$wpdb->options} WHERE option_name LIKE 'wpr\\_email%'"), 'admin' => preg_replace('/^(.).*@/', '$1***@', get_option('admin_email')), 'envois' => wp_count_posts('wpr_submissions')];
