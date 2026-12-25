<?php
// Les deux formulaires (Contact 13, panneau « Nous Contacter » 179) écrivent à contact@dovasite.com ; la réponse part vers le client.
$c = 'contact@dovasite.com'; $new = []; $av = [];
foreach ([13 => 'e59b149', 179 => '6729fc22'] as $d => $w) {
    $m = get_post_meta($d, '_elementor_data', true); $j = is_array($m) ? $m : json_decode((string) $m, true); $n = 0;
    $f = function (&$l) use (&$f, &$n, &$av, $w, $d, $c) { foreach ($l as &$e) {
        if ($e['id'] === $w && in_array('3b128ac', array_column($e['settings']['form_fields'], '_id'), true)) {
            foreach (['email_to' => $c, 'email_from' => $c, 'email_reply_to' => '[id="3b128ac"]'] as $k => $v) { $av[$d][$k] = $e['settings'][$k] ?? null; $e['settings'][$k] = $v; } $n++;
        }
        if (!empty($e['elements'])) { $f($e['elements']); } } };
    $f($j); if ($n !== 1) { return "Formulaire $w introuvable : rien changé."; }
    $new[$d] = $j;
}
add_option('dv_avant_formulaires', $av, '', false);
foreach ($new as $d => $j) { update_post_meta($d, '_elementor_data', wp_slash(wp_json_encode($j))); delete_post_meta($d, '_elementor_element_cache'); }
global $wpdb; $s = $wpdb->query("DELETE FROM {$wpdb->postmeta} WHERE meta_key IN ('_wpr_form_settings_e59b149','_wpr_form_settings_6729fc22')"); // recopie régénérée à l'affichage
wp_cache_flush(); if (class_exists('\Elementor\Plugin')) { \Elementor\Plugin::$instance->files_manager->clear_cache(); } do_action('litespeed_purge_all');
$r = []; foreach ([13 => 'e59b149', 179 => '6729fc22'] as $d => $w) { $x = \WprAddons\Classes\Utilities::wpr_get_form_mail_settings($d, $w); $r[$d] = is_array($x) ? array_intersect_key($x, array_flip(['email_to', 'email_from', 'email_from_name', 'email_reply_to', 'email_subject'])) : $x; }
return ['reglages' => $r, 'copies_effacees' => $s];
