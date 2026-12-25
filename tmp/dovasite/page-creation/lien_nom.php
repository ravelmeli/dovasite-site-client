<?php
// Page Création de site (2684) : le nom tapé arrive dans le message WhatsApp. Change une seule ligne du bloc.
$l = get_post_meta(2684, '_elementor_data', true); $j = is_array($l) ? $l : json_decode((string) $l, true); $h = $j[0]['elements'][0]['settings']['html'] ?? '';
if (($j[0]['elements'][0]['id'] ?? '') !== 'dcf0002' || substr_count($h, $in['a']) !== 1) { return ['rien changé', substr_count($h, $in['a'])]; }
$j[0]['elements'][0]['settings']['html'] = str_replace($in['a'], $in['b'], $h);
update_post_meta(2684, '_elementor_data', wp_slash(wp_json_encode($j))); delete_post_meta(2684, '_elementor_element_cache'); clean_post_cache(2684); do_action('litespeed_purge_all');
$l = get_post_meta(2684, '_elementor_data', true); $l = is_array($l) ? $l : json_decode($l, true); return ['relu' => $l == $j];
