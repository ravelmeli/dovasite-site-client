<?php
/**
 * Plugin Name: Dovasite, textes français
 * Description: Traduit les champs du formulaire de commentaires que l'extension laisse en anglais. Supprimer ce fichier annule l'effet.
 */
if (!defined('ABSPATH')) { exit; }
add_filter('elementor/widget/render_content', function ($html, $w) {
    if (!is_string($html) || $w->get_name() !== 'wpr-post-comments') { return $html; }
    return strtr($html, [
        'placeholder="Name*"' => 'placeholder="Nom*"', 'placeholder="Name"' => 'placeholder="Nom"',
        'placeholder="Email*"' => 'placeholder="E-mail*"', 'placeholder="http://Website"' => 'placeholder="Votre site (facultatif)"',
    ]);
}, 20, 2);
