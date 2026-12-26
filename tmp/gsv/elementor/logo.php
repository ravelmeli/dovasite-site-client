// Pose le logo 3 (en-tête et pied de page) et le favicon B. Ne touche que les blocs gv-logo. Ancienne version gardée dans gsv_avant_logo.
require_once ABSPATH . 'wp-admin/includes/image.php'; require_once ABSPATH . 'wp-admin/includes/class-wp-site-icon.php';
$id = 16; $brut = get_post_meta($id, '_elementor_data', true); $d = json_decode($brut, true); if (!$d) return ['erreur' => 'json'];
$n = 0; $compte = function ($e) use (&$compte, &$n) { foreach ($e as $x) { if (preg_match('/(^| )gv-logo( |$)/', $x['settings']['css_classes'] ?? '')) $n++; $compte($x['elements'] ?? []); } }; $compte($d);
if ($n !== 2) return ['refus' => 'logos trouvés : ' . $n];
$reg = get_post_meta($id, '_elementor_page_settings', true);
if (!get_option('gsv_avant_logo')) update_option('gsv_avant_logo', ['data' => $brut, 'reglages' => $reg, 'site_icon' => get_option('site_icon')], false);
$im = get_option('gsv_images', []); $uid = get_users(['role' => 'administrator', 'number' => 1, 'fields' => 'ID'])[0];
foreach ($in['images'] as $nom => $x) {
  if (!empty($im[$nom]) && get_post($im[$nom])) continue;
  $u = wp_upload_bits($x[0], null, base64_decode($x[2])); if (!empty($u['error'])) return ['erreur' => $u['error']];
  $a = wp_insert_attachment(['post_title' => $x[1], 'post_mime_type' => $u['type'], 'post_status' => 'inherit', 'post_author' => $uid], $u['file']);
  $si = new WP_Site_Icon(); if ($nom === 'favicon') { add_filter('intermediate_image_sizes_advanced', [$si, 'additional_sizes']); update_post_meta($a, '_wp_attachment_context', 'site-icon'); }
  wp_update_attachment_metadata($a, wp_generate_attachment_metadata($a, $u['file'])); update_post_meta($a, '_wp_attachment_image_alt', $x[1]);
  if ($nom === 'favicon') remove_filter('intermediate_image_sizes_advanced', [$si, 'additional_sizes']);
  $im[$nom] = $a;
}
update_option('gsv_images', $im, false);
$fait = []; $pose = function (&$e) use (&$pose, &$fait, $im) { foreach ($e as &$x) {
  $c = $x['settings']['css_classes'] ?? '';
  if (preg_match('/(^| )gv-logo( |$)/', $c)) {
    $q = strpos($c, 'gv-lb') !== false ? 'logo3_bleu' : 'logo3'; $reste = [];
    foreach ($x['elements'] as $w) {
      if (($w['widgetType'] ?? '') === 'image') { $w['settings']['image'] = ['id' => $im[$q], 'url' => wp_get_attachment_url($im[$q]), 'alt' => 'GSV Business Solutions', 'source' => 'library', 'size' => '']; $w['settings']['image_size'] = 'full'; $fait[] = $q; }
      if (($w['widgetType'] ?? '') === 'heading' && strpos($w['settings']['title'] ?? '', 'GSV') === 0) continue; // le nom est déjà dans le logo
      $reste[] = $w;
    } $x['elements'] = $reste;
  } elseif (!empty($x['elements'])) $pose($x['elements']);
} }; $pose($d); if (count($fait) !== 2) return ['refus' => $fait];
$css = preg_replace('/\.gv(?![\w-])/', '.elementor-' . $id, $in['css']); if (strpos($reg['custom_css'], $css) === false) $reg['custom_css'] .= "\n" . $css;
update_post_meta($id, '_elementor_data', wp_slash(wp_json_encode($d))); update_post_meta($id, '_elementor_page_settings', wp_slash($reg)); update_option('site_icon', $im['favicon']);
delete_post_meta($id, '_elementor_element_cache'); delete_post_meta($id, '_elementor_css'); \Elementor\Core\Files\CSS\Post::create($id)->update(); clean_post_cache($id); do_action('litespeed_purge_all');
return ['poses' => $fait, 'images' => $im, 'relu' => json_decode(get_post_meta($id, '_elementor_data', true), true) === $d, 'favicon' => get_site_icon_url(32), 'statut' => get_post_status($id)];
