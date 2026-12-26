<?php
// Rend le menu du téléphone défilant : ajoute deux règles CSS dans dovasite-menu.php. Copie de l'ancien fichier d'abord.
$f = WPMU_PLUGIN_DIR . '/dovasite-menu.php'; $s = file_get_contents($f);
if (md5($s) !== '6cf335d06d801cbdaf61b280f48f5efb' || substr_count($s, $in['a']) !== 1) { return 'Fichier différent de celui attendu : rien changé.'; }
$n = str_replace($in['a'], $in['b'], $s); if (md5($n) !== $in['md5']) { return 'Résultat inattendu : rien changé.'; }
add_option('dv_avant_menu_defilement', $s, '', false); if (get_option('dv_avant_menu_defilement') !== $s) { return 'Copie impossible : rien changé.'; }
if (file_put_contents($f . '.tmp', $n) !== strlen($n) || !rename($f . '.tmp', $f)) { return 'Écriture impossible.'; }
if (function_exists('opcache_invalidate')) { opcache_invalidate($f, true); }
do_action('litespeed_purge_all');
return ['ecrit' => md5_file($f) === $in['md5']];
