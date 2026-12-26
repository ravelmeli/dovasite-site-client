<?php
// Ajoute migration, SEO/GEO, netlinking, audits et IA au méga menu (2682), à la page Services (1612) et au fichier du menu. Avec « essai », n'écrit rien.
if (get_option('dv_avant_menu_services_2')) { return 'Déjà fait : rien changé.'; }
$U = 'https://dovasite.com/services/#'; $C = $in['c']; $ok = [];
$lire = function ($d) { $m = get_post_meta($d, '_elementor_data', true); return is_array($m) ? $m : json_decode((string) $m, true); };
$M = $lire(2682); $S = $lire(1612); if (!is_array($M) || !is_array($S)) { return 'Données illisibles : rien changé.'; }
$av = ['menu' => $M, 'services' => $S];
$pris = []; $rel = function ($l) use (&$rel, &$pris) { foreach ($l as $e) { $pris[$e['id']] = 1; $rel($e['elements'] ?? []); } }; $rel($M); $rel($S);
$num = 0; $nid = function () use (&$num, &$pris) { do { $i = 'dcg' . sprintf('%04x', ++$num); } while (isset($pris[$i])); $pris[$i] = 1; return $i; };
$neuf = function ($e) use (&$neuf, $nid) { $e['id'] = $nid(); foreach ($e['elements'] ?? [] as $k => $x) { $e['elements'][$k] = $neuf($x); } return $e; };
$cl = function ($e) { return ' ' . ($e['settings']['css_classes'] ?? '') . ' ' . ($e['settings']['_css_classes'] ?? '') . ' '; };
$li = function ($m, $f) use ($nid, $U) { $m['_id'] = $nid(); $m['text'] = $f[1]; $m['link']['url'] = $U . $f[0]; return $m; };
$ou = function ($items, $a) use ($U) { foreach ($items as $k => $i) { if (($i['link']['url'] ?? '') === $U . $a) { return $k; } } return -1; };

// Menu
$menu = function (&$l) use (&$menu, &$ok, $C, $cl, $li, $ou, $neuf, $nid, $U) { foreach ($l as &$e) {
    if (strpos($cl($e), ' dvm-cats ') !== false) { $L = &$e['settings']['icon_list'];
        if (count($L) !== 6 || $L[2]['text'] !== 'SEO et Google') { return; }
        $L[2]['text'] = $C['seo']['titre'] . '<small>' . $C['seo']['sous'] . '</small>';
        $n = $li($L[3], [$C['ia']['lien'], $C['ia']['titre'] . '<small>' . $C['ia']['sous'] . '</small>']); $n['selected_icon'] = ['value' => 'fas fa-project-diagram', 'library' => 'fa-solid'];
        array_splice($L, 4, 0, [$n]); $ok[] = 'rubriques'; unset($L); continue; }
    if (strpos($cl($e), ' dvm-pans ') !== false) { $P = &$e['elements']; if (count($P) !== 6) { return; }
        $A = &$P[1]['elements'][0]['elements'][1]['settings']['icon_list']; $k = $ou($A, 'refonte'); if ($k < 0) { return; } array_splice($A, $k + 1, 0, [$li($A[$k], $C['migration'])]); unset($A); $ok[] = 'migration';
        $A = &$P[2]['elements'][0]['elements'][1]['settings']['icon_list']; $k = $ou($A, 'seo'); if ($k < 0) { return; } $m = $A[$k]; $A[$k]['text'] = $C['seo']['renomme'][1];
        array_splice($A, $k + 1, 0, array_map(function ($f) use ($li, $m) { return $li($m, $f); }, $C['seo']['plus'])); unset($A); $ok[] = 'seo';
        $D = &$P[2]['elements'][1]['elements']; if (count($D) !== 2 || ($D[0]['settings']['title'] ?? '') !== 'Conseils') { return; }
        $h = $neuf($D[0]); $h['settings']['title'] = 'Audits'; $a = $neuf($D[1]); $a['settings']['_css_classes'] .= ' dvm-aud'; $a['settings']['icon_list'] = array_map(function ($f) use ($li, $m) { return $li($m, $f); }, $C['audits']);
        $D[0]['settings']['_css_classes'] .= ' dvm-t2'; array_splice($D, 0, 0, [$h, $a]); unset($D); $ok[] = 'audits';
        $ia = $neuf($P[3]); $A = &$P[3]['elements'][0]['elements'][1]['settings']['icon_list']; $k = $ou($A, 'automatisations'); if ($k < 0) { return; } array_splice($A, $k, 1); unset($A);
        $ia['elements'][0]['elements'][1]['settings']['icon_list'] = array_map(function ($f) use ($li, $m) { return $li($m, $f); }, $C['ia']['fiches']);
        $ia['elements'][1]['elements'][0]['settings']['title'] = 'Votre assistant répond';
        $t = function ($h, $c) use ($nid) { return ['id' => $nid(), 'elType' => 'widget', 'widgetType' => 'text-editor', 'isInner' => false, 'settings' => ['editor' => $h, '_css_classes' => $c], 'elements' => []]; };
        $ia['elements'][1]['elements'] = [$ia['elements'][1]['elements'][0], $t($C['ia']['chat'], 'dvm-chat'), $t('<p>' . $C['ia']['note'] . '</p>', 'dvm-note')];
        array_splice($P, 4, 0, [$ia]); unset($P); $ok[] = 'ia'; continue; }
    if (!empty($e['elements'])) { $menu($e['elements']); } } };
$menu($M);

// Page Services
$page = function (&$l) use (&$page, &$ok, $C, $cl, $neuf) { foreach ($l as &$e) {
    if (strpos($cl($e), ' dvs ') === false) { if (!empty($e['elements'])) { $page($e['elements']); } continue; }
    $B = $e['elements']; $R = []; $mod = null; foreach ($B as $b) { foreach ($b['elements'] ?? [] as $c) { if (($c['settings']['_element_id'] ?? '') === 'securite') { $mod = $c; $grille = $b; } } } if (!$mod) { return; }
    $carte = function ($f) use ($mod, $neuf) { $k = $neuf($mod); $k['settings']['_element_id'] = $f[0]; $k['elements'][0]['settings']['title'] = $f[1]; $k['elements'][1]['settings']['editor'] = '<p>' . $f[2] . '</p>'; $k['elements'][2]['settings']['title'] = 'Sur devis'; return $k; };
    $groupe = function ($h3, $t, $fs) use ($grille, $neuf, $carte) { $h = $neuf($h3); $h['settings']['title'] = $t; $g = $grille; $g['elements'] = []; $g = $neuf($g); $g['elements'] = array_map($carte, $fs); return [$h, $g]; };
    foreach ($B as $b) { $t = $b['settings']['title'] ?? '';
        if ($t === 'SEO et Google') { $b['settings']['title'] = $C['seo']['titre']; $ok[] = 'titre'; }
        if ($t === 'Réseaux sociaux et publicité') { array_push($R, ...$groupe($b, 'Audits', $C['audits'])); $ok[] = 'gr-audits'; }
        if ($t === 'Logo, design et vidéo') { array_push($R, ...$groupe($b, $C['ia']['titre'], $C['ia']['fiches'])); $ok[] = 'gr-ia'; }
        $K = []; foreach ($b['elements'] ?? [] as $c) { $i = $c['settings']['_element_id'] ?? '';
            if ($i === 'automatisations') { $ok[] = 'deplacee'; continue; }
            if ($i === 'seo') { $c['elements'][0]['settings']['title'] = $C['seo']['renomme'][1]; $ok[] = 'fiche-seo'; }
            $K[] = $c; if ($i === 'refonte') { $K[] = $carte($C['migration']); $ok[] = 'fiche-migration'; } if ($i === 'seo') { array_push($K, ...array_map($carte, $C['seo']['plus'])); } }
        if (!empty($b['elements'])) { $b['elements'] = $K; } $R[] = $b; }
    $e['elements'] = $R; } };
$page($S);
$attendu = ['rubriques', 'migration', 'seo', 'audits', 'ia', 'fiche-migration', 'titre', 'fiche-seo', 'gr-audits', 'deplacee', 'gr-ia'];

// Fichier du menu
$f = WPMU_PLUGIN_DIR . '/dovasite-menu.php'; $s = file_get_contents($f); $n = $s; foreach ($in['r'] as [$a, $b]) { if (substr_count($n, $a) !== 1) { return ['rien changé', 'fichier', mb_substr($a, 0, 60)]; } $n = str_replace($a, $b, $n); }
if (md5($s) !== $in['avant'] || md5($n) !== $in['apres']) { return ['rien changé', 'fichier différent']; }
$plan = []; $vu = []; $double = 0; $fiches = []; $par = function ($l) use (&$par, &$plan, &$vu, &$double, &$fiches) { foreach ($l as $e) { $double += isset($vu[$e['id']]) ? 1 : 0; $vu[$e['id']] = 1; foreach ($e['settings']['icon_list'] ?? [] as $i) { $plan[] = strip_tags($i['text']); } if (!empty($e['settings']['_element_id'])) { $fiches[] = $e['settings']['_element_id']; } $par($e['elements'] ?? []); } }; $par($M); $par($S);
if ($ok != $attendu || $double) { return ['rien changé', $ok, $double]; }
if (!empty($in['essai'])) { return ['essai' => $ok, 'menu' => $plan, 'fiches' => $fiches]; }

add_option('dv_avant_menu_services_2', $av + ['fichier' => $s], '', false); if (!get_option('dv_avant_menu_services_2')) { return 'Copie impossible : rien changé.'; }
if (file_put_contents($f . '.tmp', $n) !== strlen($n) || !rename($f . '.tmp', $f)) { return 'Écriture du fichier impossible : contenus inchangés.'; }
if (function_exists('opcache_invalidate')) { opcache_invalidate($f, true); }
foreach ([2682 => $M, 1612 => $S] as $d => $j) { update_post_meta($d, '_elementor_data', wp_slash(wp_json_encode($j))); delete_post_meta($d, '_elementor_element_cache'); delete_post_meta($d, '_elementor_css'); }
\Elementor\Plugin::$instance->files_manager->clear_cache(); do_action('litespeed_purge_all');
return ['fait' => $ok, 'relu' => [$lire(2682) == $M, $lire(1612) == $S, md5_file($f) === $in['apres']]];
