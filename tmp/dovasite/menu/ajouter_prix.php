<?php
// Met à jour le méga menu (toujours caché) et la section Services avec les prix validés. S'arrête si quelque chose a changé depuis l'installation.
$id = (int) get_option('dv_menu_modele'); $mu = WPMU_PLUGIN_DIR . '/dovasite-menu.php';
if ($id !== 2682 || get_option('dv_menu_actif')) { return ['rien changé', $id, get_option('dv_menu_actif')]; }
if (get_option('dv_avant_menu_prix')) { return 'Déjà fait : rien changé.'; }
$lire = function ($d) { $m = get_post_meta($d, '_elementor_data', true); return is_array($m) ? $m : json_decode((string) $m, true); };
$menu = $lire($id); $page = $lire(1612); $code = file_get_contents($mu);
if (!is_array($menu) || !is_array($page)) { return 'Données illisibles : rien changé.'; }
$pos = array_search($in['ancien']['section']['id'], array_column($page, 'id'), true);
$ok = ['menu' => $menu == $in['ancien']['menu'], 'section' => $pos !== false && $page[$pos] == $in['ancien']['section'], 'module' => $code === $in['ancien']['mu']];
if ($ok != ['menu' => true, 'section' => true, 'module' => true]) { return ['rien changé', $ok]; }
add_option('dv_avant_menu_prix', ['menu' => $menu, 'page' => $page, 'module' => $code], '', false);
if (!get_option('dv_avant_menu_prix')) { return 'Copie impossible : rien changé.'; }
$page[$pos] = $in['section'];
foreach ([$id => $in['menu'], 1612 => $page] as $d => $j) { update_post_meta($d, '_elementor_data', wp_slash(wp_json_encode($j))); delete_post_meta($d, '_elementor_element_cache'); delete_post_meta($d, '_elementor_css'); }
$w = file_put_contents($mu, $in['mu']);
\Elementor\Plugin::$instance->files_manager->clear_cache(); do_action('litespeed_purge_all');
return ['relu' => [$lire($id) == $in['menu'], $lire(1612) == $page], 'module' => $w === strlen($in['mu']), 'actif' => get_option('dv_menu_actif')];
