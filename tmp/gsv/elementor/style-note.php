// Vérifie que le style de la phrase sous les formulaires est enregistré, puis régénère les styles de l'accueil.
$r = get_post_meta(16, '_elementor_page_settings', true); $regle = '.elementor-16.elementor-16 .gv-conf.elementor-widget-text-editor{margin-top:12px;font-size:14px;line-height:1.5;color:#475569}.elementor-16.elementor-16 .gv-conf a{color:#15459E;text-decoration:underline;text-underline-offset:3px}';
$avant = strpos($r['custom_css'], 'gv-conf'); $p = strpos($r['custom_css'], '.elementor-16 .gv-conf.elementor-widget'); $base = $p === false ? $r['custom_css'] : substr($r['custom_css'], 0, $p);
if (strpos($base, 'gv-conf') === false) { $r['custom_css'] = rtrim($base) . "\n" . $regle; update_post_meta(16, '_elementor_page_settings', wp_slash($r)); }
delete_post_meta(16, '_elementor_element_cache'); \Elementor\Plugin::$instance->files_manager->clear_cache(); clean_post_cache(16); do_action('litespeed_purge_all');
return ['avant' => $avant, 'maintenant' => strpos(get_post_meta(16, '_elementor_page_settings', true)['custom_css'], 'gv-conf') !== false];
