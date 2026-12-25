<?php
// Relie la page « Création de site » au menu et à la page Services, puis la publie. Ne change que les liens indiqués.
$id = (int) get_option('dv_page_creation'); $u = 'https://dovasite.com/creation-de-site-internet-cameroun/';
if ($id !== 2684 || get_post_status($id) !== 'draft' || get_post($id)->post_name !== 'creation-de-site-internet-cameroun' || get_option('dv_avant_publication')) { return ['rien changé', $id, get_post_status($id)]; }
$lire = function ($d) { $m = get_post_meta($d, '_elementor_data', true); return is_array($m) ? $m : json_decode((string) $m, true); };
$M = $lire(2682); $S = $lire(1612); if (!is_array($M) || !is_array($S)) { return 'Données illisibles : rien changé.'; }
$av = ['menu' => $M, 'services' => $S]; $ok = ['menu' => [], 'services' => 0];
$chaque = function (&$l, $f) use (&$chaque) { foreach ($l as &$e) { $f($e); if (!empty($e['elements'])) { $chaque($e['elements'], $f); } } };
$chaque($M, function (&$e) use (&$ok, $u) { if (($e['widgetType'] ?? '') !== 'icon-list') { return; } foreach ($e['settings']['icon_list'] as &$i) { foreach (['Création de site', "Site d'une page", 'Site complet avec blog', "Je n'ai pas de site"] as $t) {
    if ($i['text'] === $t || strpos($i['text'], $t . ' <b>') === 0) { $i['link']['url'] = $u; $ok['menu'][] = $t; } } } });
$chaque($S, function (&$e) use (&$ok, $u) { if (($e['widgetType'] ?? '') === 'text-editor') { $e['settings']['editor'] = str_replace('<p>En plus de la création de sites, nous vous aidons', '<p>En plus de la <a href="' . $u . '" style="color:#CEF043">création de sites</a>, nous vous aidons', $e['settings']['editor'], $n); $ok['services'] += $n; } });
if (count($ok['menu']) !== 4 || count(array_unique($ok['menu'])) !== 4 || $ok['services'] !== 1) { return ['rien changé', $ok]; }
add_option('dv_avant_publication', $av, '', false); if (!get_option('dv_avant_publication')) { return 'Copie impossible : rien changé.'; }
$r = wp_update_post(['ID' => $id, 'post_status' => 'publish'], true); if (is_wp_error($r)) { return ['non publiée, liens inchangés', $r->get_error_message()]; }
foreach ([2682 => $M, 1612 => $S] as $d => $j) { update_post_meta($d, '_elementor_data', wp_slash(wp_json_encode($j))); delete_post_meta($d, '_elementor_element_cache'); delete_post_meta($d, '_elementor_css'); }
\Elementor\Plugin::$instance->files_manager->clear_cache(); do_action('litespeed_purge_all');
return ['etat' => get_post_status($id), 'adresse' => get_permalink($id), 'relu' => [$lire(2682) == $M, $lire(1612) == $S], 'ok' => $ok];
