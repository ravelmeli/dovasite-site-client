// Publie l'accueil avec les deux sens. Refuse si l'accueil a changé depuis l'aperçu. Copie dans gsv_avant_deux_sens.
$b = get_post_meta(16, '_elementor_data', true); $s = get_post_meta(16, '_elementor_page_settings', true);
if (json_decode($b, true) != $in['avant']) return ['refus' => 'accueil modifié']; if (empty($s['custom_css']) || strpos($s['custom_css'], 'gv-ret') !== false) return ['refus' => 'css'];
if (!get_option('gsv_avant_deux_sens')) add_option('gsv_avant_deux_sens', ['donnees' => $b, 'reglages' => $s], '', false);
$s['custom_css'] .= "\n" . $in['css']; update_post_meta(16, '_elementor_page_settings', wp_slash($s)); update_post_meta(16, '_elementor_data', wp_slash(wp_json_encode($in['data'])));
$r = [json_decode(get_post_meta(16, '_elementor_data', true), true) == $in['data'], get_post_meta(16, '_elementor_page_settings', true) === $s, get_post_status(16)];
delete_post_meta(16, '_elementor_element_cache'); clean_post_cache(16); \Elementor\Plugin::$instance->files_manager->clear_cache(); do_action('litespeed_purge_all'); return $r;
