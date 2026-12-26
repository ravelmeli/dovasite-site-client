// Met en ligne les animations : script du bloc gv-js, styles ajoutés à la fin du CSS de la page, styles Elementor dans la page. Copie dans gsv_avant_animations.
$id = 16; $brut = get_post_meta($id, '_elementor_data', true); $d = json_decode($brut, true); $reg = get_post_meta($id, '_elementor_page_settings', true); if (!$d || !is_array($reg)) return ['erreur' => 'lecture'];
$n = 0; $w = function (&$e) use (&$w, &$n, $in) { foreach ($e as &$x) { if (($x['widgetType'] ?? '') === 'html' && strpos($x['settings']['html'] ?? '', '<script>(function(){function va(){if(window.gvPret)') === 0) { $x['settings']['html'] = '<script>' . $in['js'] . '</script>'; $n++; } if (!empty($x['elements'])) $w($x['elements']); } }; $w($d);
if ($n !== 1) return ['refus' => 'blocs script : ' . $n];
if (!get_option('gsv_avant_animations')) update_option('gsv_avant_animations', ['data' => $brut, 'reglages' => $reg, 'print' => get_option('elementor_css_print_method')], false);
$css = preg_replace('/\.gv(?![\w-])/', '.elementor-' . $id, $in['css']); $p = strpos($reg['custom_css'], '/* Place des photos réservée'); $base = $p === false ? $reg['custom_css'] : substr($reg['custom_css'], 0, $p); $reg['custom_css'] = rtrim($base) . "\n" . $css;
update_post_meta($id, '_elementor_data', wp_slash(wp_json_encode($d))); update_post_meta($id, '_elementor_page_settings', wp_slash($reg)); update_option('elementor_css_print_method', 'internal');
delete_post_meta($id, '_elementor_element_cache'); \Elementor\Plugin::$instance->files_manager->clear_cache(); clean_post_cache($id); do_action('litespeed_purge_all');
$r = get_post_meta($id, '_elementor_page_settings', true);
return ['script' => $n, 'relu' => json_decode(get_post_meta($id, '_elementor_data', true), true) === $d, 'css_relu' => $r['custom_css'] === $reg['custom_css'], 'print' => get_option('elementor_css_print_method'), 'statut' => get_post_status($id)];
