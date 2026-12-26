// Publie la page 3 et ajoute les liens : pied de page (accueil et page 3), phrase sous les deux formulaires. Copie de l'accueil dans gsv_avant_liens.
$u = home_url('/politique-de-confidentialite/'); $brut = get_post_meta(16, '_elementor_data', true); $reg = get_post_meta(16, '_elementor_page_settings', true); $d = json_decode($brut, true); $d3 = json_decode(get_post_meta(3, '_elementor_data', true), true);
if (!$d || !$d3 || get_post_field('post_name', 3) !== 'politique-de-confidentialite') return ['refus' => 'lecture'];
if (strpos($brut, 'politique-de-confidentialite') !== false) return ['refus' => 'liens déjà présents'];
$l = 0; $f = 0; $n = 0x5d10000; $w = function (&$e, $pied) use (&$w, &$l, &$f, &$n, $u) { $out = []; foreach ($e as $x) {
  $cl = $x['settings']['css_classes'] ?? $x['settings']['_css_classes'] ?? ''; $p2 = $pied || strpos($cl, 'gv-bas') !== false;
  if ($p2 && ($x['widgetType'] ?? '') === 'icon-list') { array_unshift($x['settings']['icon_list'], ['_id' => dechex($n++), 'text' => 'Confidentialité', 'selected_icon' => ['value' => 'fas fa-lock', 'library' => 'fa-solid'], 'link' => ['url' => $u, 'is_external' => '', 'nofollow' => '', 'custom_attributes' => '']]); $l++; }
  if (!empty($x['elements'])) $w($x['elements'], $p2); $out[] = $x;
  if (($x['widgetType'] ?? '') === 'form') { $out[] = ['id' => dechex($n++), 'elType' => 'widget', 'widgetType' => 'text-editor', 'isInner' => false, 'settings' => ['_css_classes' => 'gv-conf', 'editor' => '<p>Vos informations servent à traiter votre demande. <a href="' . esc_url($u) . '" target="_blank" rel="noopener">Politique de confidentialité</a></p>'], 'elements' => []]; $f++; }
} $e = $out; }; $w($d, false); $a = [$l, $f]; $w($d3, false);
if ($a !== [1, 2] || $l !== 2 || $f !== 2) return ['refus' => [$a, $l, $f]];
if (!get_option('gsv_avant_liens')) update_option('gsv_avant_liens', ['data' => $brut, 'reglages' => $reg], false);
$reg['custom_css'] = rtrim($reg['custom_css']) . "\n" . '.elementor-16 .gv-conf.elementor-widget-text-editor{margin-top:12px;font-size:14px;line-height:1.5;color:#475569}.elementor-16 .gv-conf a{color:#15459E;text-decoration:underline;text-underline-offset:3px}';
$ok = []; foreach ([16 => $d, 3 => $d3] as $i => $x) { update_post_meta($i, '_elementor_data', wp_slash(wp_json_encode($x))); $ok[$i] = json_decode(get_post_meta($i, '_elementor_data', true), true) === $x; }
update_post_meta(16, '_elementor_page_settings', wp_slash($reg));
update_post_meta(3, 'rank_math_title', 'Politique de confidentialité – GSV Business Solutions'); update_post_meta(3, 'rank_math_description', get_post_field('post_excerpt', 3));
$r = wp_update_post(['ID' => 3, 'post_status' => 'publish'], true); if (is_wp_error($r)) return $r->get_error_message();
foreach ([16, 3] as $i) { delete_post_meta($i, '_elementor_element_cache'); delete_post_meta($i, '_elementor_css'); \Elementor\Core\Files\CSS\Post::create($i)->update(); clean_post_cache($i); } do_action('litespeed_purge_all');
return ['relu' => $ok, 'statut' => [get_post_status(3), get_post_status(16)], 'url' => get_permalink(3), 'ajouts' => $a];
