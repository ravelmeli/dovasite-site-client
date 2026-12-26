// Données structurées de la FAQ, du guide et du blog ; coupe les cinq blocs FAQ d'Elementor sur la page 28 ; nom public de l'auteur. Ancien contenu de la page 28 et ancien nom dans gsv_avant_rankmath2.
$b = get_post_meta(28, '_elementor_data', true); $d = json_decode($b, true); $n = 0; $u = get_userdata(1);
if (!get_option('gsv_avant_rankmath2')) add_option('gsv_avant_rankmath2', ['page28' => $b, 'nom' => $u->display_name], '', false);
$w = function (&$e) use (&$w, &$n) { foreach ($e as &$x) { if (($x['widgetType'] ?? '') === 'nested-accordion') { $x['settings']['faq_schema'] = ''; $n++; } if (!empty($x['elements'])) $w($x['elements']); } }; $w($d);
if ($n !== 5) return ['refus' => $n]; update_post_meta(28, '_elementor_data', wp_slash(wp_json_encode($d))); $ok = json_decode(get_post_meta(28, '_elementor_data', true), true) === $d; delete_post_meta(28, '_elementor_element_cache');
foreach ($in as $k => $x) update_post_meta($x[0], 'rank_math_schema_' . $k, wp_slash($x[1]));
$r = wp_update_user(['ID' => 1, 'display_name' => 'GSV Business Solutions']); clean_post_cache(28); do_action('litespeed_purge_all');
return [$n, $ok, is_wp_error($r) ? $r->get_error_message() : get_userdata(1)->display_name, get_userdata(1)->user_login === $u->user_login];
