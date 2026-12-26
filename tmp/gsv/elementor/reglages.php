// Site en français, titre et description pour Google, article de démonstration en brouillon. Anciens réglages dans gsv_avant_reglages.
require_once ABSPATH . 'wp-admin/includes/translation-install.php'; require_once ABSPATH . 'wp-admin/includes/file.php'; require_once ABSPATH . 'wp-admin/includes/class-wp-upgrader.php';
if (get_post_status(16) !== 'publish') return ['refus' => 'page 16 non publiée'];
if (!get_option('gsv_avant_reglages')) update_option('gsv_avant_reglages', ['WPLANG' => get_option('WPLANG'), 'blogname' => get_option('blogname'), 'blogdescription' => get_option('blogdescription'), 'extrait16' => get_post(16)->post_excerpt, 'post1' => get_post_status(1)], false);
$l = in_array('fr_FR', get_available_languages(), true) ? 'fr_FR' : wp_download_language_pack('fr_FR');
if ($l === 'fr_FR') update_option('WPLANG', 'fr_FR');
update_option('blogname', 'GSV Business Solutions'); update_option('blogdescription', 'Envoi de colis des États-Unis au Cameroun');
wp_update_post(['ID' => 16, 'post_excerpt' => 'Envoyez vos colis de Washington DC à Douala et Yaoundé en 5 à 7 jours. Fret aérien, dédouanement inclus, 30 jours de stockage gratuit et achats assistés.']);
$p = get_post(1); $h = 'introuvable'; if ($p && $p->post_title === 'Hello world!') { wp_update_post(['ID' => 1, 'post_status' => 'draft']); $h = get_post_status(1); }
do_action('litespeed_purge_all');
return ['langue' => get_option('WPLANG'), 'nom' => get_option('blogname'), 'slogan' => get_option('blogdescription'), 'extrait' => get_post(16)->post_excerpt, 'hello' => $h, 'data_ok' => is_array(json_decode(get_post_meta(16, '_elementor_data', true), true))];
