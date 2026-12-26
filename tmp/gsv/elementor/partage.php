// Image de partage (og:image) de la page d'accueil, dans Rank Math. Anciennes valeurs dans gsv_avant_partage.
$id = 16; $im = get_option('gsv_images'); $aid = is_array($im) ? (int) ($im['partage'] ?? 0) : 0;
if (!$aid || !get_post($aid)) {
  $b = base64_decode($in['image'], true); if (!$b || md5($b) !== $in['md5']) return ['refus' => 'image abîmée'];
  $u = wp_upload_bits('gsv-partage.jpg', null, $b); if ($u['error']) return $u;
  require_once ABSPATH . 'wp-admin/includes/image.php';
  $aid = wp_insert_attachment(['post_mime_type' => 'image/jpeg', 'post_title' => 'Image de partage GSV', 'post_status' => 'inherit'], $u['file'], 0, true); if (is_wp_error($aid)) return $aid->get_error_message();
  wp_update_attachment_metadata($aid, wp_generate_attachment_metadata($aid, $u['file'])); update_post_meta($aid, '_wp_attachment_image_alt', 'GSV Business Solutions : vos colis des USA au Cameroun');
  $im = is_array($im) ? $im : []; $im['partage'] = $aid; update_option('gsv_images', $im, false);
}
if (!get_option('gsv_avant_partage')) update_option('gsv_avant_partage', ['image' => get_post_meta($id, 'rank_math_facebook_image', true), 'id' => get_post_meta($id, 'rank_math_facebook_image_id', true)], false);
update_post_meta($id, 'rank_math_facebook_image', wp_get_attachment_url($aid)); update_post_meta($id, 'rank_math_facebook_image_id', $aid);
clean_post_cache($id); do_action('litespeed_purge_all');
return ['id' => $aid, 'url' => wp_get_attachment_url($aid), 'fichier' => md5_file(get_attached_file($aid)) === $in['md5']];
