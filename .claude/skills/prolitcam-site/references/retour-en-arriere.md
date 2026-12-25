# Retour en arrière

Demander l'accord avant tout retour en arrière visible. Vérifier d'abord que la sauvegarde existe encore.

| Élément | Ancienne version |
|---|---|
| Accueil d'origine | Page 41, en brouillon : la publier, puis Réglages > Lecture |
| Accueil avant l'optimisation | Option `pl_accueil_avant_vitesse` (`data` et `settings`) |
| En-tête et pied de page d'origine | Modèles 441 et 452, à réactiver dans Royal Addons > Theme Builder |
| Contact, À propos | Brouillons 8550 et 8549 |
| Panier | Brouillon 8596 |
| Pages légales d'origine | Brouillons 3, 13, 7240, 7244, 7247 (en italien, d'une autre boutique : ne pas republier) |
| Boutique, catégories, produits | `tmp/prolitcam/elementor/boutique-ancienne.json` ; retirer aussi le bloc boutique du CSS du kit |
| Textes des produits | `tmp/prolitcam/elementor/produits-avant.json` |
| Réglages Rank Math | Option `pl_rankmath_sauvegarde` |
| Adresse de la boutique | Ancien identifiant `shop-grocery-store-v1` ; retirer alors la redirection n° 2 |
| `.htaccess` | Option `pl_vitesse_htaccess_avant`, ou retirer le bloc « Prolitcam Vitesse » |
| Module de vitesse | Option `pl_vitesse_off` à `1`, ou supprimer le fichier du module |
| Article programmé | Articles > Planifié > passer en brouillon |

Ne pas supprimer le dossier `wp-content/uploads/prolitcam-vitesse/` : le CSS du kit y prend la police, même quand le module est arrêté.
