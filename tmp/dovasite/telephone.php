<?php
// Remplace l'ancien numéro (et le numéro d'exemple des formulaires) par +237 650 671 275. Codes de même longueur : données sérialisées valides.
global $wpdb; $r = [];
$b = '650671275';
foreach (['656877350', '656785434'] as $a) {
    $l = '%' . $a . '%';
    $m = $wpdb->get_results($wpdb->prepare("SELECT m.meta_id, m.post_id, m.meta_key FROM {$wpdb->postmeta} m JOIN {$wpdb->posts} p ON p.ID = m.post_id WHERE p.post_type <> 'revision' AND m.meta_value LIKE %s", $l), ARRAY_A);
    $p = $wpdb->get_col($wpdb->prepare("SELECT ID FROM {$wpdb->posts} WHERE post_type <> 'revision' AND post_content LIKE %s", $l));
    $o = $wpdb->get_col($wpdb->prepare("SELECT option_name FROM {$wpdb->options} WHERE option_value LIKE %s AND option_name NOT LIKE 'dv\\_avant%%' AND option_name NOT LIKE '%%transient%%' AND option_name NOT LIKE '%%novamira%%'", $l));
    $r[$a] = ['meta' => $m, 'posts' => $p, 'options' => $o];
}
add_option('dv_avant_telephone', ['nouveau' => $b, 'lieux' => $r], '', false);
$ids = [];
foreach ($r as $a => $x) { $a = (string) $a;
    foreach ($x['meta'] as $m) { $wpdb->query($wpdb->prepare("UPDATE {$wpdb->postmeta} SET meta_value = REPLACE(meta_value, %s, %s) WHERE meta_id = %d", $a, $b, $m['meta_id'])); $ids[] = $m['post_id']; }
    foreach ($x['posts'] as $id) { $wpdb->query($wpdb->prepare("UPDATE {$wpdb->posts} SET post_content = REPLACE(post_content, %s, %s) WHERE ID = %d", $a, $b, $id)); $ids[] = $id; }
    foreach ($x['options'] as $n) { $wpdb->query($wpdb->prepare("UPDATE {$wpdb->options} SET option_value = REPLACE(option_value, %s, %s) WHERE option_name = %s", $a, $b, $n)); }
}
$ids = array_values(array_unique($ids));
foreach ($ids as $id) { delete_post_meta($id, '_elementor_element_cache'); clean_post_cache($id); }
wp_cache_flush();
if (class_exists('\Elementor\Plugin')) { \Elementor\Plugin::$instance->files_manager->clear_cache(); }
do_action('litespeed_purge_all');
$ok = [];
foreach ($ids as $id) { $m = get_post_meta($id, '_elementor_data', true); $j = is_array($m) ? $m : json_decode((string) $m, true); $s = wp_json_encode($j); $ok[$id] = [is_array($j) && count($j) > 0, substr_count($s, $b), substr_count($s, '656877350') + substr_count($s, '656785434')]; }
return ['pages [lisible, nouveau, ancien]' => $ok, 'lieux' => $r];
