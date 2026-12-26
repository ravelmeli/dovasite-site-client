// Rend le brouillon comme un visiteur le verrait, sans le publier et sans rien écrire.
$id = (int) get_option('gsv_page_brouillon'); wp_set_current_user(0);
global $wp_query, $wp_the_query, $post; $wp_query = new WP_Query(['page_id' => $id, 'post_type' => 'page', 'post_status' => 'draft']); $wp_the_query = $wp_query;
if (!$wp_query->have_posts()) { $p = get_post($id); $wp_query->posts = [$p]; $wp_query->post = $p; $wp_query->post_count = 1; $wp_query->found_posts = 1; $wp_query->is_page = $wp_query->is_singular = true; $wp_query->is_404 = $wp_query->is_home = false; $wp_query->queried_object = $p; $wp_query->queried_object_id = $id; }
$post = get_post($id); setup_postdata($post); show_admin_bar(false);
$e = \Elementor\Plugin::$instance; $e->frontend->init(); $e->documents->switch_to_document($e->documents->get($id));
ob_start(); include ELEMENTOR_PATH . 'modules/page-templates/templates/canvas.php'; $h = ob_get_clean();
$css = \Elementor\Core\Files\CSS\Post::create($id)->get_content();
$h = str_replace('</head>', '<style id="css-page">' . $css . '</style></head>', $h);
return base64_encode(gzencode($h, 9));
