<?php
// Remplace le lien WhatsApp expiré par le nouveau. Codes de même longueur : les données sérialisées restent valides.
global $wpdb;
$a = 'I2XFJ4VYTUBCJ1'; $b = 'GH64JFKIIMWHK1';
if (strlen($a) !== strlen($b)) { return 'Longueurs différentes : rien changé.'; }
$l = '%' . $a . '%';
$meta = $wpdb->get_results($wpdb->prepare("SELECT m.meta_id, m.post_id, m.meta_key FROM {$wpdb->postmeta} m JOIN {$wpdb->posts} p ON p.ID = m.post_id WHERE p.post_type <> 'revision' AND m.meta_value LIKE %s", $l), ARRAY_A);
$posts = $wpdb->get_col($wpdb->prepare("SELECT ID FROM {$wpdb->posts} WHERE post_type <> 'revision' AND post_content LIKE %s", $l));
$opts = $wpdb->get_col($wpdb->prepare("SELECT option_name FROM {$wpdb->options} WHERE option_value LIKE %s AND option_name NOT LIKE 'dv\\_avant%%' AND option_name NOT LIKE '%%transient%%' AND option_name NOT LIKE '%%novamira%%'", $l));
add_option('dv_avant_lien_whatsapp', ['ancien' => $a, 'nouveau' => $b, 'meta' => $meta, 'posts' => $posts, 'options' => $opts], '', false);
foreach ($meta as $m) { $wpdb->query($wpdb->prepare("UPDATE {$wpdb->postmeta} SET meta_value = REPLACE(meta_value, %s, %s) WHERE meta_id = %d", $a, $b, $m['meta_id'])); }
foreach ($posts as $id) { $wpdb->query($wpdb->prepare("UPDATE {$wpdb->posts} SET post_content = REPLACE(post_content, %s, %s) WHERE ID = %d", $a, $b, $id)); }
foreach ($opts as $n) { $wpdb->query($wpdb->prepare("UPDATE {$wpdb->options} SET option_value = REPLACE(option_value, %s, %s) WHERE option_name = %s", $a, $b, $n)); }
$ids = array_unique(array_merge(array_column($meta, 'post_id'), $posts));
foreach ($ids as $id) { delete_post_meta($id, '_elementor_element_cache'); clean_post_cache($id); }
wp_cache_flush();
if (class_exists('\Elementor\Plugin')) { \Elementor\Plugin::$instance->files_manager->clear_cache(); }
do_action('litespeed_purge_all');
$ok = [];
foreach ($ids as $id) {
    $m = get_post_meta($id, '_elementor_data', true); $j = is_array($m) ? $m : json_decode((string) $m, true); $s = wp_json_encode($j);
    $ok[$id] = [is_array($j) && count($j) > 0, substr_count($s, $a), substr_count($s, $b)];
}
return ['pages [lisible, ancien, nouveau]' => $ok, 'contenus' => $posts, 'reglages' => $opts];
