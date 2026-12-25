<?php
// Remplace le contenu de la page « Création de site » (2684) par la version interactive. Garde l'ancienne. Ne touche à aucune autre page.
$id = (int) get_option('dv_page_creation');
if ($id !== 2684 || get_post_status($id) !== 'publish' || get_post($id)->post_name !== 'creation-de-site-internet-cameroun' || get_option('dv_avant_page_v3')) { return ['rien changé', $id, get_post_status($id)]; }
if (count($in['page'] ?? []) !== 1 || count($in['img'] ?? []) !== 9) { return 'Données incomplètes : rien changé.'; }
$bin = []; foreach ($in['img'] as $n => $b) { $x = base64_decode($b, true); if (!preg_match('/^dv-[a-z-]+\.webp$/', $n) || !$x || substr($x, 8, 4) !== 'WEBP') { return ['Image illisible : rien changé.', $n]; } $bin[$n] = $x; }
add_option('dv_avant_page_v3', ['data' => get_post_meta($id, '_elementor_data', true), 'reglages' => get_post_meta($id, '_elementor_page_settings', true), 'modele' => get_post_meta($id, '_wp_page_template', true), 'texte' => get_post($id)->post_content], '', false);
if (!get_option('dv_avant_page_v3')) { return 'Copie impossible : rien changé.'; }
require_once ABSPATH . 'wp-admin/includes/image.php'; $base = wp_get_upload_dir()['baseurl'] . '/'; $liens = []; $ids = [];
foreach ($bin as $n => $x) { $f = wp_upload_bits($n, null, $x); if (!empty($f['error'])) { delete_option('dv_avant_page_v3'); return ['page inchangée', $n, $f['error']]; }
    $a = wp_insert_attachment(['post_mime_type' => 'image/webp', 'post_title' => 'Exemple de site ' . substr($n, 3, -5), 'post_status' => 'inherit'], $f['file']);
    if ($a && !is_wp_error($a)) { wp_update_attachment_metadata($a, wp_generate_attachment_metadata($a, $f['file'])); $ids[] = $a; } $liens['%IMG%/' . $n] = str_replace($base, '', $f['url']); }
$j = $in['page']; $h = strtr($j[0]['elements'][0]['settings']['html'], $liens); if (strpos($h, '%IMG%') !== false) { delete_option('dv_avant_page_v3'); return ['page inchangée', $liens]; }
$j[0]['elements'][0]['settings']['html'] = $h; $s = get_post_meta($id, '_elementor_page_settings', true); $s = is_array($s) ? $s : []; $s['custom_css'] = '';
update_post_meta($id, '_elementor_page_settings', wp_slash($s)); update_post_meta($id, '_wp_page_template', 'elementor_canvas');
update_post_meta($id, '_elementor_data', wp_slash(wp_json_encode($j)));
global $wpdb; $wpdb->update($wpdb->posts, ['post_content' => $in['txt'], 'post_modified' => current_time('mysql'), 'post_modified_gmt' => current_time('mysql', 1)], ['ID' => $id]); clean_post_cache($id);
delete_post_meta($id, '_elementor_element_cache'); delete_post_meta($id, '_elementor_css'); \Elementor\Plugin::$instance->files_manager->clear_cache(); do_action('litespeed_purge_all');
$l = get_post_meta($id, '_elementor_data', true); $l = is_array($l) ? $l : json_decode($l, true);
return ['etat' => get_post_status($id), 'relu' => $l == $j, 'images' => $ids, 'liens' => array_values($liens), 'modele' => get_post_meta($id, '_wp_page_template', true)];
