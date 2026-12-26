# dovasite.com : corrections du 25 décembre 2026

## Fait
- Prix de l'article 371 : 119 000 et 349 000 FCFA, comme sur l'accueil.
- Prolitcam ajouté en premier dans les projets (image 2680).
- Phrase de travail retirée (Accueil et À propos). Article 367 renommé, ancienne adresse redirigée.
- Lien WhatsApp expiré remplacé partout. Numéro du site : +237 650 671 275.
- Liens du bas de page, menu rond, cartes de projets.
- Site en français : langue, dates, menu, formulaires, commentaires, packs français des extensions.

## Revenir en arrière
Les anciennes valeurs sont dans la table des options de WordPress :
`dv_avant_corrections_1`, `dv_avant_lien_whatsapp`, `dv_avant_retouches_1`, `dv_avant_francais`, `dv_avant_telephone`, `dv_avant_avocat` (ordre des projets), `dv_avant_formulaires`.
Le petit module `wp-content/mu-plugins/dovasite-francais.php` traduit les commentaires et la recherche de la FAQ : le supprimer annule son effet.
Les scripts utilisés sont dans `tmp/dovasite/`.

## Reste à faire
- Formulaires : réglés sur contact@dovasite.com (script `formulaires.php`), message d'essai à confirmer.
- Pages légales, liens des réseaux sociaux, adresses réelles des 4 autres projets.
- Page « Note » publiée mais vide. Vitesse sur téléphone (55/100 le 25 décembre). Titres H1.

## Méga menu « Services » (en ligne depuis le 25 décembre 2026)
- **Modèle Elementor :** « Méga menu Services » (n° 2682). Textes, liens et images s'y modifient.
- **Module :** `wp-content/mu-plugins/dovasite-menu.php`. **Page Services :** partie « Tous nos services » (16 services avec prix ou « Sur devis »).
- **Visible par les visiteurs ?** Oui (`dv_menu_actif` = 1). Mettre 0 et vider le cache le cache de nouveau, ainsi que la partie « Tous nos services ».
- **Aussi changé :** « Votre site dès 7 jours » en bas de page, carte Domaine « Inclus la première année dès l'offre Vitrine ».
- **Déjà en ligne :** phrases de travail retirées (Accueil, À propos), bouton « Découvrir les services » vers la page Services, nouveaux choix dans le formulaire de contact.
- **Retour en arrière :** `dv_avant_menu` (pages 7, 13, 1612 et 1845 avant l'installation), `dv_avant_menu_prix` (menu, page Services et module avant l'ajout des prix), `dv_avant_activation` (page Services, pied de page et module avant l'activation).
- **Contrôle du 25 décembre :** 7 pages, 16 liens sur ordinateur et téléphone, aucun débordement.

## Page « Création de site internet au Cameroun » (brouillon)
- **Page n° 2684**, en brouillon : invisible pour les visiteurs. Adresse prévue : `/creation-de-site-internet-cameroun/`. Aperçu (connecté au site) : `https://dovasite.com/?page_id=2684&preview=true`.
- **Image ajoutée :** n° 2683 (Prolitcam sur téléphone). Les styles sont dans le CSS personnalisé de la page.
- **Avant de publier :** savoir si les sites d'avocat, de restaurant et de boutique sont de vrais projets ; décider du nombre de corrections ; relier la page au menu et à la page Services.

## Page « Création de site internet au Cameroun » : version interactive en ligne

- Page 2684, en ligne : https://dovasite.com/creation-de-site-internet-cameroun/ (reliée au menu Services et à la page Services).
- Tout le contenu est dans un seul bloc HTML Elementor. Sources : `tmp/dovasite/page-creation/v3/` (`page.html`, `page.css`, `page.js`, `images/`). Envoi : `tmp/dovasite/page-creation/remplacer.php`.
- Les textes des 5 métiers, les questions et le mur de sites se modifient dans `page.js`. Les prix des packs se modifient dans `page.html`, et aussi dans les réponses de `page.js`.
- Images ajoutées à la médiathèque : 2686 à 2694.
- Retour en arrière : option WordPress `dv_avant_page_v3` (contenu, réglages, modèle de page et texte de l'ancienne version). Les liens d'avant la publication sont dans `dv_avant_publication`.

## Retrait de Prolitcam et défilement du menu (26 décembre 2026)

- Prolitcam n'est plus montré sur dovasite.com (demande du client) : carte de l'accueil, image et lien « Élevage » du méga menu, mur et exemple « Élevage » de la page Création de site. Ne pas le remettre. Les images restent seulement dans la médiathèque. Copie d'avant : option `dv_avant_retrait_prolitcam`.
- Menu du téléphone : le panneau ne défilait pas (`overflow:hidden` de Royal Addons). Corrigé dans `mu-plugins/dovasite-menu.php`. Copie d'avant : option `dv_avant_menu_defilement`.
- Aperçu Boutique en ligne : section Prolitcam retirée, page pas encore publiée.

## Page Boutique en ligne publiée (26 décembre 2026)

- Page 2695 : https://dovasite.com/boutique-en-ligne-cameroun/ (modèle `elementor_canvas`, conteneur `dbf0001`, widget HTML `dbf0002`). Source : `tmp/dovasite/page-boutique/`.
- Le lien « Boutique en ligne » du menu Services (2682) y mène. Copie du menu d'avant : option `dv_avant_page_boutique`.
- Pour revenir en arrière : remettre le menu depuis cette option, puis passer la page 2695 en brouillon.

## Nouveaux services dans le menu et sur la page Services (26 décembre 2026)

- Ajoutés : Migration de site, Accompagnement GEO, Netlinking, Audits (technique, sémantique, concurrentiel), rubrique « IA et automatisation ». « SEO et Google » devient « SEO et GEO ».
- Modifiés : méga menu 2682, page Services 1612, `mu-plugins/dovasite-menu.php`. Source : `tmp/dovasite/menu-ia/` (le script `menu/construire.py` est antérieur à ces ajouts).
- Copie d'avant des trois : option `dv_avant_menu_services_2`.
- Sites de référence du client : voir `inspirations.md`.

## Pause du 26 décembre 2026 : où reprendre

Le client met dovasite.com en pause pour un autre site. Rien n'est à moitié publié.

**Prêt, pas en ligne :** calculateur de prix, `tmp/dovasite/page-calculateur/`. Avant de publier :
1. L'identité visuelle (60 000 FCFA) comprend-elle le logo (20 000 FCFA) ?
2. Le mois de maintenance des formules est-il le même service que la maintenance à 10 000 FCFA par mois ?
3. Accord du client pour publier et ajouter au menu Services, dans « Tarifs ».

**Attendu du client :** réception des deux e-mails « ESSAI » sur contact@dovasite.com ; adresses des sites avocat, restaurant et boutique (captures en anglais à refaire) ; liens des réseaux sociaux ; informations légales.

**Idées suivantes :** pages par métier, page SEO et GEO, page Migration, vitesse sur téléphone, page vide « Note » (2674).

**À la fin du projet :** révoquer le mot de passe d'application.
