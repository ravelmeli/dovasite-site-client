// Nom public de l'auteur : gsvbs (nom affiché, pseudo, adresse d'auteur). L'identifiant de connexion ne change pas. Anciennes valeurs dans gsv_avant_auteur.
$u = get_userdata(1); $l = $u->user_login; if (!get_option('gsv_avant_auteur')) add_option('gsv_avant_auteur', ['display_name' => $u->display_name, 'nickname' => $u->nickname, 'user_nicename' => $u->user_nicename], '', false);
$r = wp_update_user(['ID' => 1, 'display_name' => 'gsvbs', 'nickname' => 'gsvbs', 'user_nicename' => 'gsvbs']); if (is_wp_error($r)) return $r->get_error_message(); do_action('litespeed_purge_all');
$u = get_userdata(1); return [$u->display_name, $u->nickname, $u->user_nicename, 'connexion inchangée' => $u->user_login === $l];
