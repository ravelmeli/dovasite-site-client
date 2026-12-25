<?php
/**
 * Plugin Name: Prolitcam – Vitesse
 * Description: Accélère le site public : police hébergée ici, image d'accueil prioritaire, images WebP, styles regroupés et fichiers inutiles retirés de l'accueil. Pour l'arrêter : supprimer ce fichier, ou mettre l'option pl_vitesse_off à 1. Pour comparer : ajouter ?pl_vitesse=non à une adresse.
 * Version: 1.1
 */
if (!defined('ABSPATH')) { exit; }

function pl_vit_actif() {
	static $r = null;
	if ($r !== null) { return $r; }
	$r = !is_admin() && !wp_doing_ajax() && !(defined('REST_REQUEST') && REST_REQUEST) && !is_user_logged_in() && !is_feed() && !is_preview()
		&& !isset($_GET['elementor-preview']) && (($_GET['pl_vitesse'] ?? '') !== 'non') && !get_option('pl_vitesse_off');
	return $r;
}

/* Police : Rethink Sans est servie par le site, Google Fonts n'est plus appelé */
add_filter('elementor/frontend/print_google_fonts', function ($v) { return pl_vit_actif() ? false : $v; });

add_action('wp_head', function () {
	if (!pl_vit_actif()) { return; }
	$u = content_url('uploads/prolitcam-vitesse/');
	$lat = 'U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+0304,U+0308,U+0329,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD';
	$ext = 'U+0100-02BA,U+02BD-02C5,U+02C7-02CC,U+02CE-02D7,U+02DD-02FF,U+0304,U+0308,U+0329,U+1D00-1DBF,U+1E00-1E9F,U+1EF2-1EFF,U+2020,U+20A0-20AB,U+20AD-20C4,U+2113,U+2C60-2C7F,U+A720-A7FF';
	if (is_front_page()) {
		$h = pl_vit_heros();
		if (!empty($h['mobile'])) { echo '<link rel="preload" as="image" fetchpriority="high" media="(max-width: 767px)" href="' . esc_url($h['mobile']) . '">' . "\n"; }
		if (!empty($h['grand'])) { echo '<link rel="preload" as="image" fetchpriority="high"' . (empty($h['mobile']) ? '' : ' media="(min-width: 768px)"') . ' href="' . esc_url($h['grand']) . '">' . "\n"; }
	}
	echo '<link rel="preload" as="font" type="font/woff2" crossorigin href="' . esc_url($u . 'rethink-sans-latin.woff2') . '">' . "\n" . '<style id="pl-police">';
	foreach ([['normal', 'latin-ext', $ext], ['normal', 'latin', $lat], ['italic', 'italic-latin', $lat]] as $f) {
		echo '@font-face{font-family:"Rethink Sans";font-style:' . $f[0] . ';font-weight:400 800;font-display:swap;src:url(' . esc_url($u . 'rethink-sans-' . $f[1] . '.woff2') . ') format("woff2");unicode-range:' . $f[2] . '}';
	}
	echo '</style>' . "\n";
}, 1);

/* Première image de fond de la page d'accueil, telle que réglée dans Elementor */
function pl_vit_heros() {
	$d = json_decode((string) get_post_meta(get_queried_object_id(), '_elementor_data', true), true);
	$c = function ($l) use (&$c) {
		foreach ((array) $l as $e) {
			$s = $e['settings'] ?? [];
			if (!empty($s['background_image']['url'])) { return ['grand' => $s['background_image']['url'], 'mobile' => $s['background_image_mobile']['url'] ?? '']; }
			$r = $c($e['elements'] ?? []);
			if ($r) { return $r; }
		}
		return [];
	};
	return $c($d);
}

add_action('template_redirect', function () { if (pl_vit_actif()) { ob_start('pl_vit_page'); } }, 0);

function pl_vit_page($h) {
	if (strlen($h) < 5000 || stripos($h, '</html>') === false) { return $h; }
	try {
		$n = pl_vit_images($h);
		if (is_front_page()) { $n = pl_vit_accueil($n); }
		return is_string($n) && strlen($n) > 5000 && stripos($n, '</html>') !== false ? $n : $h;
	} catch (\Throwable $e) { return $h; }
}

/* JPEG et PNG : copie WebP faite une seule fois à côté de l'original (fichier.jpg.webp). Rend l'adresse à utiliser. */
function pl_vit_webp($url, $rel, $toujours = false) {
	static $reste = 6;
	$f = WP_CONTENT_DIR . '/uploads/' . rawurldecode($rel); $non = (array) get_option('pl_vitesse_sans_webp', []);
	if (strpos($rel, '..') !== false || in_array($rel, $non, true)) { return $url; }
	if (is_file($f . '.webp')) { return $url . '.webp'; }
	if ((!$toujours && $reste < 1) || !is_file($f) || !function_exists('imagewebp')) { return $url; }
	$reste--; $tmp = $f . '.' . getmypid() . '.tmp'; $ok = false;
	$i = @imagecreatefromstring((string) file_get_contents($f));
	if ($i) { imagepalettetotruecolor($i); imagealphablending($i, false); imagesavealpha($i, true); $ok = imagewebp($i, $tmp, 74); imagedestroy($i); }
	if ($ok && filesize($tmp) > 0 && filesize($tmp) < 0.9 * filesize($f)) { rename($tmp, $f . '.webp'); return $url . '.webp'; }
	if (is_file($tmp)) { unlink($tmp); }
	$non[] = $rel; update_option('pl_vitesse_sans_webp', $non, false);
	return $url;
}

function pl_vit_images($h) {
	$re = '#' . preg_quote(content_url('uploads/'), '#') . '([^\s"\',?]+\.(?:jpe?g|png))(?=[\s"\',])#i';
	return preg_replace_callback('/<img\b[^>]*>/i', function ($m) use ($re) {
		return preg_replace_callback($re, function ($x) { return pl_vit_webp($x[0], $x[1]); }, $m[0]);
	}, $h);
}

function pl_vit_accueil($h) {
	/* 1. Fichiers sans effet sur l'accueil (vérifié élément par élément le 25/12/2026) */
	$css = ['/customer-reviews-woocommerce/', '/photoswipe/', '/font-awesome/', '/text-animations', '/royal-elementor-addons/assets/css/frontend'];
	$js = ['/customer-reviews-woocommerce/', '/photoswipe/', '/royal-elementor-addons/assets/js/'];
	$dans = function ($t, $l) { foreach ($l as $x) { if (strpos($t, $x) !== false) { return true; } } return false; };
	/* Une fenêtre Royal Addons ajoutée plus tard a besoin de ses fichiers : dans ce cas on les garde */
	if (strpos($h, 'wpr-template-popup') !== false || preg_match('/data-widget_type="wpr-/', $h)) { $css = array_slice($css, 0, 2); $js = array_slice($js, 0, 2); }
	$h = preg_replace_callback('#<script\b[^>]*\bsrc=[^>]*></script>\s*#i', function ($m) use ($js, $dans) { return $dans($m[0], $js) ? '' : $m[0]; }, $h);

	/* 2. Une seule feuille de style locale dans l'en-tête, dans le même ordre (celles du bas de page ne bougent pas) */
	$site = home_url('/'); $L = []; $ok = true;
	preg_match_all('#<link\b[^>]*\brel=[\'"]stylesheet[\'"][^>]*>#i', (string) strstr($h, '</head>', true), $M);
	foreach ($M[0] as $t) {
		if (!preg_match('#\bhref=[\'"]([^\'"]+)#', $t, $u)) { continue; }
		$url = html_entity_decode($u[1]);
		if ($dans($url, $css)) { $L[$t] = null; continue; }
		if (strpos($url, $site) !== 0) { continue; }
		$f = ABSPATH . rawurldecode(strtok(substr($url, strlen($site)), '?'));
		if (strpos($f, '..') !== false || !is_file($f)) { $ok = false; break; }
		$L[$t] = [$f, strtok($url, '?'), preg_match('#\bmedia=[\'"]([^\'"]+)#', $t, $md) ? $md[1] : 'all'];
	}
	if ($ok && $L) {
		$k = '3'; foreach ($L as $x) { if ($x) { $k .= $x[0] . filemtime($x[0]) . filesize($x[0]) . $x[2]; } }
		$nom = 'accueil-' . substr(md5($k), 0, 12) . '.css'; $dir = WP_CONTENT_DIR . '/uploads/prolitcam-vitesse/';
		if (!is_file($dir . $nom)) {
			$o = '';
			foreach ($L as $x) {
				if (!$x) { continue; }
				$c = (string) file_get_contents($x[0]);
				if (stripos($c, '@import') !== false) { return $h; }
				$c = preg_replace('#^\xEF\xBB\xBF|@charset [^;]+;#', '', $c);
				$c = preg_replace('#/\*.*?\*/#s', '', $c);
				$b = dirname($x[1]) . '/';
				$c = preg_replace_callback('#url\(\s*([\'"]?)(?!data:|https?:|//|/|\#)([^\'")]+)\1\s*\)#i', function ($m) use ($b) { return 'url(' . $m[1] . $b . $m[2] . $m[1] . ')'; }, $c);
				$c = preg_replace('#[ \t]*[\r\n]+\s*#', "\n", $c);
				if ($c === null) { return $h; }
				$o .= $x[2] === 'all' ? $c . "\n" : '@media ' . $x[2] . '{' . $c . "}\n";
			}
			/* Photos de fond en WebP */
			$o = preg_replace_callback('#(?<=[("\'])' . preg_quote(content_url('uploads/'), '#') . '([^\s"\'()?]+\.(?:jpe?g|png))(?=["\')])#i', function ($m) { return pl_vit_webp($m[0], $m[1], true); }, $o);
			wp_mkdir_p($dir);
			if (strlen($o) < 20000 || file_put_contents($dir . $nom . '.tmp', $o) !== strlen($o)) { return $h; }
			rename($dir . $nom . '.tmp', $dir . $nom);
			foreach ((array) glob($dir . 'accueil-*.css') as $v) { if (filemtime($v) < time() - 30 * DAY_IN_SECONDS) { unlink($v); } }
		}
		$lien = '<link rel="stylesheet" id="pl-accueil-css" href="' . esc_url(content_url('uploads/prolitcam-vitesse/' . $nom)) . '">'; $mis = false;
		foreach ($L as $t => $x) { $r = ''; if ($x && !$mis) { $r = $lien; $mis = true; } $h = str_replace($t, $r, $h); }
		$h = str_replace($lien, $lien . '<style>.pswp{display:none}</style>', $h);
	}

	/* 3. jQuery passe du haut au bas de page, avant le premier script qui s'en sert */
	$fin = strpos($h, '</head>');
	if ($fin && preg_match_all('#<script id="jquery-(?:core|migrate)-js"[^>]*></script>\s*#', substr($h, 0, $fin), $q)) {
		$n = str_replace($q[0], '', $h); $d = strpos($n, '</head>');
		if (preg_match('#<script(?![^>]*\bdefer\b)[^>]*\bsrc=#', $n, $p, PREG_OFFSET_CAPTURE, $d)) { $h = substr_replace($n, implode('', $q[0]), $p[0][1], 0); }
	}

	/* Les préchargements passent après la balise viewport : avant elle, un téléphone se croit large et charge aussi la photo d'ordinateur */
	if (preg_match('#<meta\b[^>]*name=["\']viewport["\'][^>]*>#i', $h, $v) && preg_match_all('#<link rel="preload" as="image"[^>]*>\s*#', $h, $q)) {
		$h = str_replace($q[0], '', $h); $h = substr_replace($h, "\n" . implode('', $q[0]), strpos($h, $v[0]) + strlen($v[0]), 0);
	}

	/* 4. Priorité à la photo d'accueil et tailles réelles des petites images */
	$h = preg_replace_callback('/<img\b[^>]*>/', function ($m) {
		$t = str_replace(' fetchpriority="high"', '', $m[0]);
		if (preg_match('/wp-image-(8530|8526|8527|8528)\b/', $t, $i)) { $t = preg_replace('/ sizes="[^"]*"/', ' sizes="' . ($i[1] === '8530' ? '110px' : '(max-width: 767px) 120px, 200px') . '"', $t); }
		return $t;
	}, $h);
	return $h;
}
