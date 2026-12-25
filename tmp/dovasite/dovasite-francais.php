<?php
/**
 * Plugin Name: Dovasite, textes français
 * Description: Traduit le formulaire de commentaires et la recherche de la FAQ, que l'extension laisse en anglais. Supprimer ce fichier annule l'effet.
 */
if (!defined('ABSPATH')) { exit; }
add_filter('elementor/widget/render_content', function ($html, $w) {
    if (!is_string($html)) { return $html; }
    if ($w->get_name() === 'wpr-advanced-accordion') { return str_replace('title="Search"', 'title="Rechercher"', $html); }
    if ($w->get_name() !== 'wpr-post-comments') { return $html; }
    return strtr($html, [
        'placeholder="Name*"' => 'placeholder="Nom*"', 'placeholder="Name"' => 'placeholder="Nom"',
        'placeholder="Email*"' => 'placeholder="E-mail*"', 'placeholder="http://Website"' => 'placeholder="Votre site (facultatif)"',
    ]);
}, 20, 2);
