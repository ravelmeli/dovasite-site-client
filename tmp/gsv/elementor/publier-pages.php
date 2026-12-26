// Publie les quatre pages, relie menu et pied de page partout, corrige la phrase des parfums sur l'accueil. Copie de l'accueil et de la page 3 dans gsv_avant_pages.
$ids = get_option('gsv_pages'); $l = array_column($ids, 'id'); if (count($l) !== 4) return ['refus' => 'pages'];
foreach ($ids as $s => $x) if (get_post_status($x['id']) !== 'draft' || md5(get_post_meta($x['id'], '_elementor_data', true)) !== $x['md5'] || get_post_field('post_name', $x['id']) !== $s) return ['refus' => $s . ' modifiée ou déjà publiée'];
$g = home_url('/adresse-usa-colis-cameroun/'); $co = home_url('/contact/'); $lien = fn($t, $u) => ['_id' => substr(md5($t), 0, 7), 'text' => $t, 'selected_icon' => ['value' => '', 'library' => ''], 'link' => ['url' => $u, 'is_external' => '', 'nofollow' => '', 'custom_attributes' => '']];
$vieux = 'Vêtements de marque, parfums & compléments alimentaires'; $neuf = 'Vêtements de marque, chaussures et accessoires'; $avant = []; $prets = []; $res = [];
foreach (array_merge([16, 3], $l) as $id) { $brut = get_post_meta($id, '_elementor_data', true); $d = json_decode($brut, true); if (!$d) return ['refus' => 'lecture ' . $id]; if ($id < 20) $avant[$id] = $brut; $n = ['menu' => 0, 'pied' => 0, 'phrase' => 0];
  $w = function (&$e) use (&$w, &$n, $g, $co, $lien, $vieux, $neuf) { foreach ($e as &$x) { if (($x['widgetType'] ?? '') === 'icon-list') { $c = $x['settings']['_css_classes'] ?? ''; $nav = strpos($c, 'gv-nav') !== false; $pn = strpos($c, 'gv-pn') !== false;
      foreach ($x['settings']['icon_list'] as &$i) { if (($nav || $pn) && $i['text'] === 'Guide Adresse USA') { $i['link']['url'] = $g; $n[$nav ? 'menu' : 'pied']++; } if (($nav || $pn) && $i['text'] === 'Contact') { $i['link']['url'] = $co; $n[$nav ? 'menu' : 'pied']++; } if (html_entity_decode($i['text']) === $vieux) { $i['text'] = $neuf; $n['phrase']++; } } unset($i);
      if ($pn) { $k = array_pop($x['settings']['icon_list']); array_push($x['settings']['icon_list'], $lien('À propos de nous', home_url('/a-propos/')), $lien('FAQ', home_url('/faq/')), $k); } }
    if (!empty($x['elements'])) $w($x['elements']); } }; $w($d);
  if ($n['menu'] !== 2 || $n['pied'] !== 2 || $n['phrase'] !== ($id === 16 ? 1 : 0)) return ['refus' => [$id, $n]]; $prets[$id] = $d; }
if (!get_option('gsv_avant_pages')) update_option('gsv_avant_pages', $avant, false);
foreach ($prets as $id => $d) { update_post_meta($id, '_elementor_data', wp_slash(wp_json_encode($d))); $res[$id] = json_decode(get_post_meta($id, '_elementor_data', true), true) === $d; }
foreach ($ids as $s => $x) { $r = wp_update_post(['ID' => $x['id'], 'post_status' => 'publish'], true); if (is_wp_error($r)) return $r->get_error_message(); $res[$s] = [get_post_status($x['id']), get_permalink($x['id'])]; }
foreach (array_keys($prets) as $id) { delete_post_meta($id, '_elementor_element_cache'); clean_post_cache($id); } \Elementor\Plugin::$instance->files_manager->clear_cache(); do_action('litespeed_purge_all');
return $res;
