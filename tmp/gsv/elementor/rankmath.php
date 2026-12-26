// Règle Rank Math. Anciens réglages gardés dans l'option gsv_avant_rankmath (options, modules, mots-clés).
$o = []; $K = ['t' => 'rank-math-options-titles', 'g' => 'rank-math-options-general', 'm' => 'rank-math-options-sitemap'];
if (!get_option('gsv_avant_rankmath')) { $s = ['rank_math_modules' => get_option('rank_math_modules')]; foreach ($K as $k) $s[$k] = get_option($k); add_option('gsv_avant_rankmath', $s, '', false); }
$im = get_option('gsv_images'); $in['t'] += ['knowledgegraph_logo_id' => 20, 'knowledgegraph_logo' => wp_get_attachment_url(20), 'open_graph_image_id' => $im['partage'], 'open_graph_image' => wp_get_attachment_url($im['partage'])];
foreach ($K as $a => $k) { $v = get_option($k); if (!is_array($v)) return 'illisible : ' . $k; update_option($k, array_merge($v, $in[$a])); $o[$k] = count($in[$a]); }
foreach ($in['k'] as $i => $x) { if (get_post_status($i) !== 'publish') { $o['absent'][] = $i; continue; } update_post_meta($i, 'rank_math_focus_keyword', $x); }
foreach ($in['s'] as $i => $x) update_post_meta($i, 'rank_math_schema_Service', $x);
foreach (['title', 'description', 'focus_keyword'] as $j => $x) update_term_meta(get_term_by('slug', 'import-export', 'category')->term_id, 'rank_math_' . $x, $in['cat'][$j]);
$m = array_values(array_diff((array) get_option('rank_math_modules'), ['woocommerce', 'buddypress', 'bbpress', 'acf', 'web-stories'])); update_option('rank_math_modules', $m); $o['modules'] = $m;
if (class_exists('\RankMath\Sitemap\Cache')) \RankMath\Sitemap\Cache::invalidate_storage(); delete_option('rewrite_rules'); do_action('litespeed_purge_all'); return $o;
