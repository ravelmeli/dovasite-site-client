// Publie la page Accueil et en fait la page d'accueil. Garde les anciens réglages dans gsv_avant_publication.
$id = (int) get_option('gsv_page_brouillon'); $p = get_post($id);
if (!$p || $p->post_status !== 'draft' || $p->post_title !== 'Accueil') return ['refus' => 'état inattendu', 'statut' => $p ? $p->post_status : null];
$av = ['show_on_front' => get_option('show_on_front'), 'page_on_front' => get_option('page_on_front')];
update_option('gsv_avant_publication', $av, false);
$r = wp_update_post(['ID' => $id, 'post_status' => 'publish'], true); if (is_wp_error($r)) return ['erreur' => $r->get_error_message()];
update_option('page_on_front', $id); update_option('show_on_front', 'page');
\Elementor\Core\Files\CSS\Post::create($id)->update();
do_action('litespeed_purge_all');
return ['id' => $id, 'statut' => get_post_status($id), 'lien' => get_permalink($id), 'front' => [get_option('show_on_front'), get_option('page_on_front')], 'avant' => $av];
