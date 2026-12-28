// Rend un brouillon (page, article ou catégorie) comme un visiteur le verrait, sans publier ni écrire. $in : quoi (page|article|categorie), id.
// Aperçu : données reçues à la place de celles du site, en mémoire seulement.
add_filter('get_post_metadata', function ($v, $i, $k) use ($in) { static $st = null; if ((int) $i !== (int) $in['id']) return $v; if ($k === '_elementor_data') return [wp_json_encode($in['data'])]; if ($k === '_elementor_element_cache') return ['']; if ($k === '_elementor_page_settings') { if ($st === null) { $st = []; $c = wp_cache_get((int) $in['id'], 'post_meta') ?: update_meta_cache('post', [(int) $in['id']])[(int) $in['id']]; $st = maybe_unserialize($c['_elementor_page_settings'][0]); } return [$st]; } return $v; }, 10, 3);
$o = get_option('gsv_blog'); $id = (int) $in['id']; $arts = array_column($o['articles'], 'id'); wp_set_current_user(0); show_admin_bar(false);
add_filter('pre_option_date_format', fn() => 'j F Y'); // sera réglé à la publication
add_action('pre_get_posts', function ($q) use ($arts) { if ($q->get('post_type') === 'post' || $q->is_category()) { $q->set('post_status', ['publish', 'draft']); $x = array_diff($arts, (array) $q->get('post__not_in')); $q->set('post__in', $x); } }, 999);
global $wp_query, $wp_the_query, $post; $e = \Elementor\Plugin::$instance;
if ($in['quoi'] === 'categorie') { $wp_query = new WP_Query(['category_name' => 'import-export', 'posts_per_page' => 9]); $tpl = $o['categorie']['id']; }
else { $wp_query = new WP_Query(); $p = get_post($id); $wp_query->posts = [$p]; $wp_query->post = $p; $wp_query->post_count = $wp_query->found_posts = 1; $wp_query->is_singular = true; $wp_query->{$in['quoi'] === 'page' ? 'is_page' : 'is_single'} = true; $wp_query->queried_object = $p; $wp_query->queried_object_id = $id; $post = $p; setup_postdata($p); $tpl = $in['quoi'] === 'page' ? $id : $o['article']['id']; }
$wp_the_query = $wp_query; $e->frontend->init(); $doc = $e->documents->get($tpl);
if ($in['quoi'] === 'page') $e->documents->switch_to_document($doc); else $e->modules_manager->get_modules('page-templates')->set_print_callback(function () use ($tpl, $e) { echo $e->frontend->get_builder_content($tpl, false); });
ob_start(); include ELEMENTOR_PATH . 'modules/page-templates/templates/canvas.php'; $h = ob_get_clean();
$css = \Elementor\Core\Files\CSS\Post::create($tpl)->get_content();
return base64_encode(gzencode(str_replace('</head>', '<style id="css-page">' . $css . $in['css'] . '</style></head>', $h), 9));
