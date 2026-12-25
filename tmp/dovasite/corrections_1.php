<?php
// dovasite.com, corrections 1. Vérifie tout avant d'écrire ; garde les anciennes versions dans l'option dv_avant_corrections_1.
if (get_option('dv_avant_corrections_1')) { return 'Déjà fait : rien changé.'; }
$lire = function ($id) { $m = get_post_meta($id, '_elementor_data', true); return is_array($m) ? $m : json_decode((string) $m, true); };
$trouve = function &(&$l, $id) use (&$trouve) {
    $rien = null;
    foreach ($l as &$e) {
        if (($e['id'] ?? '') === $id) { return $e; }
        if (!empty($e['elements'])) { $r = &$trouve($e['elements'], $id); if ($r !== null) { return $r; } unset($r); }
    }
    return $rien;
};
$docs = []; $avant = []; $err = [];
foreach ($in['ops'] as $o) {
    list($d, $id, $path, $old, $new) = $o;
    if (!isset($docs[$d])) {
        $docs[$d] = $lire($d);
        if (!is_array($docs[$d]) || !$docs[$d]) { return "Page $d illisible : rien changé."; }
        $avant['meta'][$d] = get_post_meta($d, '_elementor_data', true);
    }
    unset($e, $r); $e = &$trouve($docs[$d], $id);
    if ($e === null) { $err[] = "$d/$id absent"; continue; }
    if (!isset($e['settings']) || !is_array($e['settings'])) { $e['settings'] = []; }
    $r = &$e['settings']; $n = count($path);
    foreach ($path as $i => $k) {
        if ($i < $n - 1) { if (!isset($r[$k]) || !is_array($r[$k])) { $err[] = "$d/$id/" . implode('.', $path); continue 2; } $r = &$r[$k]; }
    }
    $k = end($path);
    if (($r[$k] ?? null) != $old) { $err[] = "$d/$id/" . implode('.', $path) . ' a changé'; continue; }
    $r[$k] = $new;
}
unset($e, $r);
$g = &$trouve($docs[1845], '61c572c5');
if ($g === null || ($g['elements'][0]['id'] ?? '') !== '233e62f2') { $err[] = 'grille des projets différente'; }
$p371 = get_post(371); $p367 = get_post(367);
if (substr_count($p371->post_content, '59 900 FCFA') !== 1 || substr_count($p371->post_content, '119 900 FCFA') !== 1) { $err[] = 'texte 371'; }
if ($p367->post_title !== 'Le blog pourra ensuite soutenir tes prestations SEO.') { $err[] = 'titre 367'; }
if ($err) { return ['rien changé', $err]; }

// Image de Prolitcam dans la médiathèque
require_once ABSPATH . 'wp-admin/includes/image.php';
$u = wp_upload_bits('projet-prolitcam-elevage-bafoussam.webp', null, base64_decode($in['img']));
if (!empty($u['error'])) { return ['rien changé', $u['error']]; }
$img = wp_insert_attachment(['post_mime_type' => 'image/webp', 'post_title' => 'Site de Prolitcam SARL', 'post_status' => 'inherit'], $u['file']);
wp_update_attachment_metadata($img, wp_generate_attachment_metadata($img, $u['file']));
$c = $in['carte'];
update_post_meta($img, '_wp_attachment_image_alt', $c['elements'][0]['settings']['image']['alt']);
$c['elements'][0]['settings']['image']['url'] = wp_get_attachment_url($img);
$c['elements'][0]['settings']['image']['id'] = $img;
array_unshift($g['elements'], $c); unset($g);

// Anciennes versions d'abord, écriture ensuite
$avant['posts'] = [371 => ['c' => $p371->post_content], 367 => ['t' => $p367->post_title, 'n' => $p367->post_name]];
$avant['image'] = $img;
add_option('dv_avant_corrections_1', $avant, '', false);
if (!get_option('dv_avant_corrections_1')) { return 'Copie des anciennes versions impossible : pages non changées.'; }
foreach ($docs as $d => $data) {
    update_post_meta($d, '_elementor_data', wp_slash(wp_json_encode($data)));
    delete_post_meta($d, '_elementor_element_cache');
    delete_post_meta($d, '_elementor_css');
}
global $wpdb;
$wpdb->update($wpdb->posts, ['post_content' => str_replace(['>59 900 FCFA', '>119 900 FCFA'], ['>119 000 FCFA', '>349 000 FCFA'], $p371->post_content)], ['ID' => 371]);
clean_post_cache(371);
wp_update_post(['ID' => 367, 'post_title' => 'Comment un blog peut améliorer le référencement de votre entreprise', 'post_name' => 'blog-ameliorer-referencement-entreprise']);
if (class_exists('\Elementor\Plugin')) { \Elementor\Plugin::$instance->files_manager->clear_cache(); }
do_action('litespeed_purge_all');

// Relecture
$ok = [];
foreach ($docs as $d => $data) { $ok[$d] = ($lire($d) == $data); }
return ['relu' => $ok, 'image' => [$img, wp_get_attachment_url($img)], '371' => preg_match_all('/(119 000|349 000) FCFA/u', get_post(371)->post_content), '367' => [get_post(367)->post_title, get_permalink(367), get_post_meta(367, '_wp_old_slug')]];
