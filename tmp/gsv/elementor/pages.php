// Crée ou met à jour en BROUILLON les pages reçues, avec en-tête, pied, fenêtre et outils de l'accueil. Refuse toute page déjà publiée ou modifiée à la main.
$a = json_decode(get_post_meta(16, '_elementor_data', true), true); $b = []; foreach ($a as $x) $b[strtok($x['settings']['css_classes'] ?? '', ' ')] = $x;
foreach (['gv-haut', 'gv-barre', 'gv-pied', 'gv-modal', 'gv-outils'] as $k) if (empty($b[$k])) return ['refus' => $k];
$cherche = function ($e, $c) use (&$cherche) { foreach ($e as $x) { if (preg_match('/(^| )' . $c . '( |$)/', $x['settings']['css_classes'] ?? '')) return $x; if ($r = $cherche($x['elements'] ?? [], $c)) return $r; } return null; };
$fiche = $cherche($a, 'gv-fiche'); if (!$fiche) return ['refus' => 'fiche'];
$css16 = get_post_meta(16, '_elementor_page_settings', true)['custom_css']; $im = get_option('gsv_images'); $ids = get_option('gsv_pages', []); $uid = get_users(['role' => 'administrator', 'number' => 1, 'fields' => 'ID'])[0]; $out = [];
foreach ($in['pages'] as $no => $pg) {
  $n = 0x6000000 + $no * 0x100000; $id = (int) ($ids[$pg['slug']]['id'] ?? 0); $q = $id ? get_post($id) : null;
  if ($q && ($q->post_status !== 'draft' || md5(get_post_meta($id, '_elementor_data', true)) !== $ids[$pg['slug']]['md5'])) { $out[$pg['slug']] = 'refus : publiée ou modifiée'; continue; }
  if (!$q && get_page_by_path($pg['slug'])) { $out[$pg['slug']] = 'refus : adresse prise'; continue; }
  $neuf = function ($e, $commun) use (&$neuf, &$n, $fiche, $im) {
    if (isset($e['CLONE'])) return $neuf($fiche, true);
    $e['id'] = $e['FIXE'] ?? dechex($n++); unset($e['FIXE']); $s = &$e['settings'];
    if (isset($s['image']) && !is_int($s['image']['id']) && strpos((string) $s['image']['id'], 'IMGID:') === 0) { $i = (int) $im[substr($s['image']['id'], 6)]; $s['image'] = ['id' => $i, 'url' => wp_get_attachment_url($i), 'alt' => $s['image']['alt'] ?? '']; }
    if ($commun) { array_walk_recursive($s, function (&$v, $k) { if ($k === 'url' && is_string($v) && preg_match('/^#(?!menu|hero|notifier|fermer)/', $v)) $v = home_url('/') . $v; });
      if (($e['widgetType'] ?? '') === 'image' && strpos($s['_css_classes'] ?? '', 'gv-logo-i') !== false) { $s['link_to'] = 'custom'; $s['link'] = ['url' => home_url('/'), 'is_external' => '', 'nofollow' => '', 'custom_attributes' => '']; } }
    $e['elements'] = array_map(fn($x) => $neuf($x, $commun), $e['elements'] ?? []); $e['isInner'] = $e['elType'] === 'container' && ($e['_p'] ?? true); return $e; };
  $d = array_merge(array_map(fn($k) => $neuf($b[$k], true), ['gv-haut', 'gv-barre']), array_map(fn($x) => $neuf($x, false), $pg['data']), array_map(fn($k) => $neuf($b[$k], true), ['gv-pied', 'gv-modal', 'gv-outils'])); foreach ($d as &$x) $x['isInner'] = false; unset($x);
  $post = ['post_type' => 'page', 'post_status' => 'draft', 'post_title' => $pg['titre'], 'post_name' => $pg['slug'], 'post_excerpt' => $pg['desc'], 'post_author' => $uid]; if ($q) $post['ID'] = $id;
  $id = $q ? wp_update_post($post, true) : wp_insert_post($post, true); if (is_wp_error($id)) return $id->get_error_message();
  update_post_meta($id, '_elementor_data', wp_slash(wp_json_encode($d))); foreach (['_elementor_edit_mode' => 'builder', '_elementor_template_type' => 'wp-page', '_elementor_version' => ELEMENTOR_VERSION, '_wp_page_template' => 'elementor_canvas', 'rank_math_title' => $pg['seo'], 'rank_math_description' => $pg['desc'], 'rank_math_facebook_image' => wp_get_attachment_url($im['partage']), 'rank_math_facebook_image_id' => $im['partage']] as $k => $v) update_post_meta($id, $k, $v);
  update_post_meta($id, '_elementor_page_settings', wp_slash(['hide_title' => 'yes', 'custom_css' => str_replace('.elementor-16', '.elementor-' . $id, $css16) . "\n" . preg_replace('/\.gv(?![\w-])/', '.elementor-' . $id, $in['css'])]));
  delete_post_meta($id, '_elementor_element_cache'); delete_post_meta($id, '_elementor_css'); $ids[$pg['slug']] = ['id' => $id, 'md5' => md5(get_post_meta($id, '_elementor_data', true))]; update_option('gsv_pages', $ids, false);
  $out[$pg['slug']] = [$id, get_post_status($id), json_decode(get_post_meta($id, '_elementor_data', true), true) === $d];
}
return $out;
