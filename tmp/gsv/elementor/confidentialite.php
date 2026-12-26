// Remplit la page 3 (« Privacy Policy » de WordPress) en BROUILLON, avec l'en-tête et le pied de page de l'accueil. Ancienne version dans gsv_avant_confidentialite.
$id = 3; $q = get_post($id); if (!$q || $q->post_status !== 'draft') return ['refus' => 'page 3 pas en brouillon'];
if (!get_option('gsv_avant_confidentialite')) { if ($q->post_modified_gmt !== $q->post_date_gmt || get_post_meta($id, '_elementor_data', true)) return ['refus' => 'page modifiée par quelqu’un']; update_option('gsv_avant_confidentialite', ['titre' => $q->post_title, 'nom' => $q->post_name, 'contenu' => $q->post_content, 'modele' => get_post_meta($id, '_wp_page_template', true)], false); }
$a = json_decode(get_post_meta(16, '_elementor_data', true), true); $b = []; foreach ($a as $x) $b[strtok($x['settings']['css_classes'] ?? '', ' ')] = $x;
foreach (['gv-haut', 'gv-barre', 'gv-pied', 'gv-outils'] as $k) if (empty($b[$k])) return ['refus' => $k];
$n = 0x5c10000; $c = function ($e) use (&$c, &$n) { $e['id'] = dechex($n++); $s = &$e['settings'];
  array_walk_recursive($s, function (&$v, $k) { if ($k === 'url' && is_string($v) && preg_match('/^#(?!menu|hero)/', $v)) $v = home_url('/') . $v; });
  if (($e['widgetType'] ?? '') === 'image') { $s['link_to'] = 'custom'; $s['link'] = ['url' => home_url('/'), 'is_external' => '', 'nofollow' => '', 'custom_attributes' => '']; }
  // la fenêtre « Notifier » n'existe que sur l'accueil
  $e['elements'] = array_map($c, array_values(array_filter($e['elements'] ?? [], fn($x) => ($x['settings']['link']['url'] ?? '') !== '#notifier'))); return $e; };
$d = array_merge([$c($b['gv-haut']), $c($b['gv-barre'])], $in['data'], [$c($b['gv-pied']), $c($b['gv-outils'])]);
$css = str_replace('.elementor-16', '.elementor-' . $id, get_post_meta(16, '_elementor_page_settings', true)['custom_css']) . "\n" . preg_replace('/\.gv(?![\w-])/', '.elementor-' . $id, $in['css']);
$r = wp_update_post(['ID' => $id, 'post_title' => 'Politique de confidentialité', 'post_name' => 'politique-de-confidentialite', 'post_status' => 'draft', 'post_content' => '', 'post_excerpt' => 'Comment GSV Business Solutions utilise, partage, garde et supprime les informations que vous nous confiez pour vos envois de colis.'], true); if (is_wp_error($r)) return $r->get_error_message();
update_post_meta($id, '_elementor_data', wp_slash(wp_json_encode($d))); update_post_meta($id, '_elementor_edit_mode', 'builder'); update_post_meta($id, '_elementor_template_type', 'wp-page'); update_post_meta($id, '_elementor_version', ELEMENTOR_VERSION); update_post_meta($id, '_wp_page_template', 'elementor_canvas');
update_post_meta($id, '_elementor_page_settings', wp_slash(['hide_title' => 'yes', 'custom_css' => $css]));
delete_post_meta($id, '_elementor_element_cache'); delete_post_meta($id, '_elementor_css'); \Elementor\Core\Files\CSS\Post::create($id)->update();
$m = get_post_meta($id, '_elementor_css', true); return ['polices' => $m['fonts'] ?? null, 'id' => $id, 'statut' => get_post_status($id), 'relu' => json_decode(get_post_meta($id, '_elementor_data', true), true) === json_decode(wp_json_encode($d), true), 'blocs' => count($d), 'accueil' => get_post_status(16)];
