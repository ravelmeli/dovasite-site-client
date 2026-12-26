// Titre et description Google dans Rank Math ; le thème Hello n'ajoute plus sa propre description. Anciennes valeurs dans gsv_avant_titre.
$id = 16; $t = 'GSV Business Solutions – Envoi de colis des États-Unis au Cameroun'; $desc = trim(get_post_field('post_excerpt', $id)); $o = 'hello_elementor_settings_description_meta_tag';
if (!$desc) return ['refus' => 'extrait vide']; if (!has_action('wp_head', 'hello_elementor_add_description_meta_tag') && get_option($o) !== 'true') return ['refus' => 'fonction du thème introuvable'];
if (!get_option('gsv_avant_titre')) update_option('gsv_avant_titre', ['titre' => get_post_meta($id, 'rank_math_title', true), 'desc' => get_post_meta($id, 'rank_math_description', true), 'hello' => get_option($o, null)], false);
update_post_meta($id, 'rank_math_title', $t); update_post_meta($id, 'rank_math_description', $desc); update_option($o, 'true');
clean_post_cache($id); do_action('litespeed_purge_all');
return ['titre' => get_post_meta($id, 'rank_math_title', true), 'desc' => get_post_meta($id, 'rank_math_description', true), 'hello' => get_option($o)];
