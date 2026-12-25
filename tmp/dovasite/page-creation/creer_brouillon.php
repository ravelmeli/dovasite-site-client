<?php
// Crée la page « Création de site internet au Cameroun » en brouillon, avec l'image du téléphone. Ne touche à aucune autre page.
$slug = 'creation-de-site-internet-cameroun'; global $wpdb;
if (get_option('dv_page_creation') || $wpdb->get_var($wpdb->prepare("SELECT ID FROM $wpdb->posts WHERE post_name=%s", $slug))) { return 'Page déjà présente : rien changé.'; }
$img = base64_decode($in['tel'], true); if (!$img || substr($img, 8, 4) !== 'WEBP') { return 'Image illisible : rien changé.'; }
require_once ABSPATH . 'wp-admin/includes/image.php';
$f = wp_upload_bits('prolitcam-site-sur-telephone.webp', null, $img); if (!empty($f['error'])) { return ['rien changé', $f['error']]; }
$a = wp_insert_attachment(['post_mime_type' => 'image/webp', 'post_title' => 'Site de Prolitcam sur téléphone', 'post_status' => 'inherit'], $f['file']);
if (!$a || is_wp_error($a)) { return 'Image non ajoutée, page non créée.'; }
wp_update_attachment_metadata($a, wp_generate_attachment_metadata($a, $f['file'])); update_post_meta($a, '_wp_attachment_image_alt', 'Site de Prolitcam sur téléphone');
$n = 0; $pose = function (&$l) use (&$pose, &$n, $a, $f) { foreach ($l as &$e) { if (($e['settings']['image']['id'] ?? '') === 'TEL') { $e['settings']['image']['id'] = $a; $e['settings']['image']['url'] = $f['url']; $n++; } if (!empty($e['elements'])) { $pose($e['elements']); } } };
$pose($in['page']); if ($n !== 1) { return ['page non créée', $n, $a]; }
$id = wp_insert_post(['post_type' => 'page', 'post_status' => 'draft', 'post_title' => 'Création de site internet au Cameroun', 'post_name' => $slug, 'comment_status' => 'closed'], true);
if (is_wp_error($id)) { return ['page non créée', $id->get_error_message()]; }
foreach (['_elementor_edit_mode' => 'builder', '_elementor_template_type' => 'wp-page', '_elementor_version' => ELEMENTOR_VERSION, '_wp_page_template' => 'elementor_header_footer',
 'rank_math_title' => 'Création de site internet au Cameroun, dès 59 000 FCFA | Dovasite', 'rank_math_description' => 'Dovasite crée votre site vitrine, votre blog ou votre boutique en ligne au Cameroun. Offres dès 59 000 FCFA, site dès 7 jours, devis sans engagement.', 'rank_math_focus_keyword' => 'création de site internet au Cameroun'] as $k => $v) { update_post_meta($id, $k, $v); }
update_post_meta($id, '_elementor_page_settings', wp_slash(['hide_title' => 'yes', 'custom_css' => $in['css']]));
update_post_meta($id, '_elementor_data', wp_slash(wp_json_encode($in['page']))); add_option('dv_page_creation', $id, '', false);
$l = json_decode(get_post_meta($id, '_elementor_data', true), true);
return ['page' => $id, 'image' => $a, 'etat' => get_post_status($id), 'relu' => $l == $in['page'], 'css' => (get_post_meta($id, '_elementor_page_settings', true)['custom_css'] ?? '') === $in['css']];
