<?php
// dovasite.com en français : langue du site, menu, dates, textes Elementor. Anciennes valeurs dans dv_avant_francais.
if (get_option('dv_avant_francais')) { return 'Déjà fait : rien changé.'; }
$norm = fn($s) => trim(preg_replace('/\s+/u', ' ', html_entity_decode(strip_tags($s), ENT_QUOTES, 'UTF-8')));
$n = []; $avant = ['WPLANG' => get_option('WPLANG'), 'date_format' => get_option('date_format'), 'time_format' => get_option('time_format'), 'meta' => []]; $new = [];
$f = function (&$v, $k = '') use (&$f, &$n, $in, $norm) {
    if (is_array($v)) { foreach ($v as $kk => &$x) { $f($x, is_string($kk) ? $kk : $k); } return; }
    if (!is_string($v) || $v === '' || preg_match('/(_id|_type|url|_css|animation|font_family|size|widgetType|elType)$/', $k)) { return; }
    $t = $in['t'][$norm($v)] ?? null; if ($t === null) { return; }
    $v = strpos(ltrim($v), '<p') === 0 ? "<p>$t</p>" : (preg_match('/^\s/', $v) ? ' ' : '') . $t; $n[$t] = ($n[$t] ?? 0) + 1;
};
foreach ($in['docs'] as $d) {
    $m = get_post_meta($d, '_elementor_data', true); $j = is_array($m) ? $m : json_decode((string) $m, true);
    if (!is_array($j) || !$j) { return "Page $d illisible : rien changé."; }
    $x = $j; $f($x); if ($x != $j) { $new[$d] = $x; $avant['meta'][$d] = $m; }
}
// Menu : « Home » et étiquette « New »
$menu = [];
$item = get_post(1846); $avant['menu_1846'] = $item ? $item->post_title : null; $avant['titre_1845'] = get_post(1845)->post_title;
foreach (get_post_meta(1616) as $k => $vals) { $v = maybe_unserialize($vals[0]); $c = 0;
    if (is_array($v)) { array_walk_recursive($v, function (&$s) use (&$c) { if ($s === 'New') { $s = 'Nouveau'; $c++; } }); } elseif ($v === 'New') { $v = 'Nouveau'; $c++; }
    if ($c) { $menu[$k] = $v; $avant['menu_1616'][$k] = maybe_unserialize($vals[0]); } }
add_option('dv_avant_francais', $avant, '', false);
if (!get_option('dv_avant_francais')) { return 'Copie des anciennes valeurs impossible : rien changé.'; }
foreach ($new as $d => $x) { update_post_meta($d, '_elementor_data', wp_slash(wp_json_encode($x))); delete_post_meta($d, '_elementor_element_cache'); delete_post_meta($d, '_elementor_css'); }
foreach ($menu as $k => $v) { update_post_meta(1616, $k, wp_slash($v)); }
global $wpdb;
$wpdb->update($wpdb->posts, ['post_title' => 'Accueil'], ['ID' => 1845]); clean_post_cache(1845);
if ($item && $item->post_type === 'nav_menu_item') { $wpdb->update($wpdb->posts, ['post_title' => 'Accueil'], ['ID' => 1846]); clean_post_cache(1846); }
$cat = get_term((int) get_option('default_category'), 'category'); if ($cat && !is_wp_error($cat) && $cat->name === 'Uncategorized') { wp_update_term($cat->term_id, 'category', ['name' => 'Non classé']); }
// Langue
require_once ABSPATH . 'wp-admin/includes/admin.php'; require_once ABSPATH . 'wp-admin/includes/translation-install.php'; require_once ABSPATH . 'wp-admin/includes/class-wp-upgrader.php';
$l = wp_download_language_pack('fr_FR'); $packs = null;
if ($l) {
    update_option('WPLANG', 'fr_FR'); update_option('date_format', 'j F Y'); update_option('time_format', 'H:i');
    delete_site_transient('update_plugins'); wp_update_plugins();
    $u = array_values(array_filter(wp_get_translation_updates(), fn($t) => $t->language === 'fr_FR'));
    if ($u) { $up = new Language_Pack_Upgrader(new Automatic_Upgrader_Skin()); $res = $up->bulk_upgrade($u); $packs = array_combine(array_map(fn($t) => $t->slug, $u), array_map(fn($r) => (bool) $r && !is_wp_error($r), array_pad((array) $res, count($u), false))); }
}
if (!is_dir(WPMU_PLUGIN_DIR)) { wp_mkdir_p(WPMU_PLUGIN_DIR); }
$mu = WPMU_PLUGIN_DIR . '/dovasite-francais.php'; $w = file_exists($mu) ? 'existe déjà' : file_put_contents($mu, $in['mu']);
if (class_exists('\Elementor\Plugin')) { \Elementor\Plugin::$instance->files_manager->clear_cache(); }
do_action('litespeed_purge_all');
return ['textes' => $n, 'pages' => array_keys($new), 'menu' => $menu, 'langue' => $l, 'packs' => $packs, 'mu' => $w, 'titres' => [get_post(1845)->post_title, $item ? $item->post_title : null]];
