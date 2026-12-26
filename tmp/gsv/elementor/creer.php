// Crée ou met à jour la page brouillon GSV. $in : data, css, images (nom => [fichier, alt, base64]) la première fois.
require_once ABSPATH . 'wp-admin/includes/image.php';
$uid = get_users(['role' => 'administrator', 'number' => 1, 'fields' => 'ID'])[0];
$id = (int) get_option('gsv_page_brouillon'); $neuf = false;
if ($id && (!get_post($id) || get_post_status($id) !== 'draft')) return ['refus' => 'la page ' . $id . ' n’est plus un brouillon'];
$im = get_option('gsv_images', []);
foreach ((array) ($in['images'] ?? []) as $nom => $x) {
  if (!empty($im[$nom]) && get_post($im[$nom])) continue;
  $u = wp_upload_bits($x[0], null, base64_decode($x[2])); if (!empty($u['error'])) return ['erreur' => $u['error']];
  $a = wp_insert_attachment(['post_title' => $x[1], 'post_mime_type' => $u['type'], 'post_status' => 'inherit', 'post_author' => $uid], $u['file']);
  wp_update_attachment_metadata($a, wp_generate_attachment_metadata($a, $u['file'])); update_post_meta($a, '_wp_attachment_image_alt', $x[1]); $im[$nom] = $a;
}
update_option('gsv_images', $im, false);
if (!$id) { $id = wp_insert_post(['post_type' => 'page', 'post_status' => 'draft', 'post_title' => 'Accueil', 'post_name' => 'accueil', 'post_author' => $uid], true); if (is_wp_error($id)) return $id->get_error_message(); update_option('gsv_page_brouillon', $id, false); $neuf = true; }
$j = wp_json_encode($in['data'], JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES);
foreach ($im as $nom => $a) { $j = str_replace(['"IMGID:' . $nom . '"', '"IMG:' . $nom . '"'], [(string) $a, wp_json_encode(wp_get_attachment_url($a), JSON_UNESCAPED_SLASHES)], $j); }
if (strpos($j, '"IMG') !== false) return ['erreur' => 'image manquante'];
$d = json_decode($j, true); if (!$d) return ['erreur' => 'json'];
update_post_meta($id, '_elementor_data', wp_slash(wp_json_encode($d)));
update_post_meta($id, '_elementor_edit_mode', 'builder'); update_post_meta($id, '_elementor_template_type', 'wp-page'); update_post_meta($id, '_elementor_version', ELEMENTOR_VERSION); update_post_meta($id, '_wp_page_template', 'elementor_canvas');
update_post_meta($id, '_elementor_page_settings', wp_slash(['hide_title' => 'yes', 'custom_css' => preg_replace('/\.gv(?![\w-])/', '.elementor-' . $id, $in['css'])]));
delete_post_meta($id, '_elementor_element_cache'); delete_post_meta($id, '_elementor_css');
$f = \Elementor\Core\Files\CSS\Post::create($id); $f->update();
$r = json_decode(get_post_meta($id, '_elementor_data', true), true);
return ['id' => $id, 'nouvelle' => $neuf, 'statut' => get_post_status($id), 'images' => $im, 'relu' => $r === $d, 'css_ko' => round(strlen(@file_get_contents($f->get_path())) / 1024)];
