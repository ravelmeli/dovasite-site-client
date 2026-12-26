<?php
// Crée et publie la page « Boutique en ligne », puis relie l'élément « Boutique en ligne » du méga menu (2682). Même structure que la page 2684.
global $wpdb; $slug = 'boutique-en-ligne-cameroun'; $u = 'https://dovasite.com/' . $slug . '/';
if (get_option('dv_page_boutique') || get_option('dv_avant_page_boutique') || $wpdb->get_var($wpdb->prepare("SELECT ID FROM $wpdb->posts WHERE post_name=%s", $slug))) { return 'Page déjà présente : rien changé.'; }
$lire = function ($d) { $m = get_post_meta($d, '_elementor_data', true); return is_array($m) ? $m : json_decode((string) $m, true); };
$P = $lire(2684); $M = $lire(2682); if (!is_array($M) || ($P[0]['elements'][0]['widgetType'] ?? '') !== 'html') { return 'Données illisibles : rien changé.'; }
$av = $M; $n = 0;
$va = function (&$l) use (&$va, &$n, $u) { foreach ($l as &$e) { if (($e['widgetType'] ?? '') === 'icon-list') { foreach ($e['settings']['icon_list'] as &$i) { if (strpos($i['text'], 'Boutique en ligne <b>') === 0) { $i['link']['url'] = $u; $n++; } } unset($i); } if (!empty($e['elements'])) { $va($e['elements']); } } };
$va($M); if ($n !== 1) { return ['rien changé', $n]; }
$P[0]['id'] = 'dbf0001'; $P[0]['settings']['_title'] = 'Page Boutique en ligne'; $P[0]['elements'][0]['id'] = 'dbf0002'; $P[0]['elements'][0]['settings'] = ['html' => $in['html']];
add_option('dv_avant_page_boutique', ['menu' => $av], '', false); if (!get_option('dv_avant_page_boutique')) { return 'Copie impossible : rien changé.'; }
$id = wp_insert_post(['post_type' => 'page', 'post_status' => 'draft', 'post_title' => 'Boutique en ligne au Cameroun', 'post_name' => $slug, 'comment_status' => 'closed'], true);
if (is_wp_error($id)) { delete_option('dv_avant_page_boutique'); return ['page non créée', $id->get_error_message()]; }
add_option('dv_page_boutique', $id, '', false);
foreach (['_elementor_edit_mode' => 'builder', '_elementor_template_type' => 'wp-page', '_elementor_version' => ELEMENTOR_VERSION, '_wp_page_template' => 'elementor_canvas',
 'rank_math_title' => 'Création de boutique en ligne au Cameroun | Dovasite', 'rank_math_description' => 'Vendez en ligne au Cameroun : catalogue, panier, stocks, zones de livraison et paiement à la livraison. Boutique dès 349 000 FCFA, devis sans engagement.', 'rank_math_focus_keyword' => 'boutique en ligne au Cameroun'] as $k => $v) { update_post_meta($id, $k, $v); }
update_post_meta($id, '_elementor_page_settings', ['hide_title' => 'yes']); update_post_meta($id, '_elementor_data', wp_slash(wp_json_encode($P)));
if ($lire($id) != $P) { return ['laissée en brouillon, menu inchangé : contenu relu différent', $id]; }
$wpdb->update($wpdb->posts, ['post_content' => $in['txt']], ['ID' => $id]); clean_post_cache($id);
$wpdb_ok = wp_update_post(['ID' => $id, 'post_status' => 'publish'], true); if (is_wp_error($wpdb_ok)) { return ['brouillon, menu inchangé', $id, $wpdb_ok->get_error_message()]; }
update_post_meta(2682, '_elementor_data', wp_slash(wp_json_encode($M))); delete_post_meta(2682, '_elementor_element_cache'); delete_post_meta(2682, '_elementor_css');
\Elementor\Plugin::$instance->files_manager->clear_cache(); do_action('litespeed_purge_all');
return ['page' => $id, 'etat' => get_post_status($id), 'adresse' => get_permalink($id), 'relu' => [$lire($id) == $P, $lire(2682) == $M]];
