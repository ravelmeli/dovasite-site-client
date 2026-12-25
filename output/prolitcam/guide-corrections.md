# Prolitcam : guide de corrections et de refonte

Relevé fait le 25/12/2026 sur les pages publiques. Rien n'a été modifié sur le site.
Numéro à utiliser partout : **+237 691 46 48 74**.

> **Direction choisie le 25/12/2026 : version 3** (`maquette-accueil-v3.html`), création originale vert olive et jaune pâle. Elle remplace la version 2 et son storyboard. La section 4 ci-dessous décrit encore la version 2 et sera refaite après validation. Aucune modification du site sans feu vert explicite.
>
> Couleurs : olive #8B9271, olive foncé #646B4B, olive profond #474D31, jaune pâle #FFF3A3, fond #F4F3EE, texte #181A12. Police : Rethink Sans (Google Fonts).

> **Mise en ligne du 25/12/2026.** Nouvel accueil (page 8524), en-tête (modèle Royal 8539) et pied de page (modèle Royal 8540) actifs sur tout le site. Couleurs et police : Elementor > Réglages du site > CSS personnalisé.
>
> Retour en arrière : remettre la page d'accueil n° 41 (Réglages > Lecture), puis réactiver « Grocery Store V1 Header » (441) et « Grocery Store V1 Footer » (452) dans Royal Addons > Theme Builder, condition « tout le site ». Ces éléments ont été conservés.

> **Pages Contact (816) et À propos (815) refaites le 25/12/2026**, lien Boutique ajouté au menu. Anciennes versions gardées en brouillon : pages 8550 et 8549.

## 0. Avant de commencer
1. Faire une sauvegarde complète (fichiers + base de données).
2. Travailler sur une copie de test (staging) si l'hébergeur le permet.
3. Mettre à jour Royal Addons, Elementor et WooCommerce sur la copie d'abord.

## 1. Urgent : pages à mettre en brouillon
Pages > Toutes les pages > Modification rapide > État : Brouillon.

| Page | Problème |
|---|---|
| À propos | Texte de démonstration en latin/anglais, « GreenBee Company », équipe fictive |
| Conditions générales de vente | En italien, au nom d'une autre boutique (Borsa-Uncinetto) |
| Politique de confidentialité | En italien, contact d'une autre boutique |
| Politique de retour | En italien, promet 30 jours de retour pour une autre boutique |
| Politique d'expédition | En italien, délais de livraison internationaux |
| Conditions de facturation | En italien, annonce carte bancaire, PayPal, Apple Pay |

La confidentialité doit être remplacée rapidement, car le site a un formulaire de contact. Informations à fournir pour rédiger les nouvelles versions : raison sociale exacte, RCCM et NIU, moyens de paiement, zones et délais de livraison, règles de retour (animaux vivants et aliments compris).

## 2. Corrections rapides
| Où | Corriger |
|---|---|
| Pied de page | Remplacer 683 64 18 48 par 691 46 48 74 |
| Accueil | Donner un lien à « Découvrir nos produits » (x2), « En savoir plus » et aux vignettes Œuf, Abreuvoir, Caisse, Mangeoire, Lunettes |
| En-tête et pied de page | Mettre les vrais liens Facebook et TikTok, ou supprimer les icônes. Idem Twitter et Pinterest |
| Accueil | Supprimer le lien vers demosites.royal-elementor-addons.com |
| Panier | Supprimer « Debating me breeding be answered. » |
| Page boutique | Changer `shop-grocery-store-v1` en `boutique`, puis rediriger l'ancienne adresse |
| Fiches L-Lysine et Phosphate | Remplacer `$\ge$` par ≥ et `$\le$` par ≤ |
| Article lapins | Rétablir les accents et apostrophes |

Textes anglais à traduire dans les widgets : In Stock > En stock ; Show More / Load More > Voir plus ; End of Content > Fin de la liste ; All / All Product > Tous les produits ; You may be interested in > Vous aimerez aussi ; customer reviews > avis clients ; Shop > Boutique ; Cart > Panier.

## 3. Textes prêts à coller

### Accueil : référencement
- **Titre :** Prolitcam | Aliments, poussins et matériel d'élevage à Bafoussam
- **Description :** Aliments pour volailles, porcs et lapins, poussins, matériel d'élevage et conseils à Bafoussam. Commandez sur WhatsApp : 691 46 48 74.
- **Titre principal (balise H1) :** Tout pour réussir votre élevage, à Bafoussam

Une extension SEO (Rank Math ou Yoast) permet de saisir titre et description.

### À propos
> **Votre partenaire d'élevage à Bafoussam**
>
> Prolitcam SARL accompagne les éleveurs de volailles, de porcs et de lapins. Nous proposons des matières premières et additifs pour l'alimentation animale, des poussins et du matériel d'élevage.
>
> Nous aidons aussi à préparer les projets : étude, installation, conseils et suivi. Notre mission est de vous aider à réussir durablement.
>
> Retrouvez-nous au Carrefour Printemps, Marché B, du lundi au samedi, de 8 h à 18 h.

À compléter avec du vrai : année de création, nom du responsable, photos de la boutique et de l'équipe.

### Fiche Bio Earn
> Bio Earn est un additif pour aliments composés destiné aux poules pondeuses. Il s'incorpore à la ration pour soutenir la digestion et la qualité des œufs.
>
> **Dosage :** suivez les indications du fabricant ou demandez conseil à notre équipe.

Les chiffres (ponte +1 à 2 %, œuf +2 g, mortalité jusqu'à -90 %) sont retirés. Ne les remettre qu'avec la fiche technique du fabricant, et en le citant.

### Bouton WhatsApp
Modèle de lien (remplacer le nom du produit) :

`https://wa.me/237691464874?text=Bonjour%20Prolitcam%2C%20je%20souhaite%20commander%20%3A%20Mangeoire`

## 4. Nouveau design dans Elementor
Référence visuelle : `maquette-accueil-v2.html` (la version 1 reste disponible pour comparaison).

**Réglages globaux** (Réglages du site > Couleurs et Typographie)

| Élément | Valeur |
|---|---|
| Bleu nuit (titres, bandeaux) | #0A1452 |
| Jaune (boutons, cartes fortes) | #FCC902, texte #070D38 |
| Vert (icônes, sur-titres) | #2F7D1B |
| Crème (cartes, fonds) | #FFFBE9 |
| Police principale | Poppins, 600 pour les titres, 400 pour le texte |
| Sur-titres manuscrits | Kaushan Script, 23 px |
| Arrondis | 22 px pour les cartes, 34 px pour les bandeaux |

**Sections de l'accueil, dans l'ordre**

| Section | À utiliser |
|---|---|
| En-tête et bannière | Royal Theme Builder > Header, puis conteneur avec image de fond et coins bas arrondis |
| Trois tuiles vertes, carte jaune | Conteneurs avec marge haute négative (-62 px et -130 px) ; remettre la carte à 0 sur tablette et mobile |
| Produits | Royal Woo Grid, 4 colonnes (2 sur mobile), 8 produits |
| Poussins | Trois cartes, puis grande image avec marge haute de -70 px |
| Services | Six boîtes à icône, 3 colonnes |
| Comment commander | Photo détourée (PNG transparent) sur bloc jaune, liste à icônes |
| Votre demande | Image de fond et formulaire jaune qui déborde de 60 px |
| Équipements, conseils, marques | Trois images cliquables, article du blog, noms de marques |
| Pied de page | Royal Theme Builder > Footer |
| Bouton fixe mobile | Extension Click to Chat, déjà installée |

Le formulaire de la maquette ouvre WhatsApp avec le message rédigé. Dans Elementor, il faut un petit script (widget HTML), ou un formulaire classique envoyé par e-mail.

Masquer le panier de l'en-tête tant que la commande passe par WhatsApp.

## 5. Vérification finale
- Cliquer sur chaque bouton, sur ordinateur et sur téléphone.
- Envoyer une commande test sur WhatsApp et un message par le formulaire.
- Chercher les mots « GreenBee », « Borsa » et « grocery » : aucun résultat attendu.
- Vider le cache, puis contrôler la vitesse avec PageSpeed Insights.

## 6. Informations attendues
- Liste des poussins et aliments, avec les prix.
- Liens Facebook et TikTok.
- Informations légales (section 1).

## Panier, boutique et fiches produits (mis en ligne le 25/12/2026)
- Panier (996) : ancienne version dans le brouillon 8596 « Panier (ancienne version) ».
- Boutique (458), catégories (464), fiches produits (475) : le style est dans le CSS du kit, bloc « Boutique, catégories et fiches produits ». Retirer ce bloc rend l'ancien style. Anciens contenus : `tmp/prolitcam/elementor/boutique-ancienne.json`.
- Textes et mesures des fiches avant correction : `tmp/prolitcam/elementor/produits-avant.json`.
- Boutique : 12 produits par page (option `wpr_woo_shop_ppp`, absente auparavant).

## Rank Math (25/12/2026)
- Réglages et textes : `tmp/prolitcam/seo/rankmath.py`. Anciens réglages copiés dans l'option WordPress `pl_rankmath_sauvegarde`.
- Pages non indexées : Panier, Passer à la caisse, Compte, Avis Client. Modèles et menus retirés du plan du site.
- Redirection 301 : `/home-grocery-store-v1/` vers l'accueil.

## Série de neuf articles programmés
Articles 8678 à 8686, un tous les deux jours à 8 h (heure du Cameroun, 07:00 UTC), du 27 décembre 2026 au 12 janvier 2027. Sources : `tmp/prolitcam/articles/serie2/`. Pour en arrêter un : Articles > Planifié > passer en brouillon. Chaque article ne renvoie qu'à des articles déjà publiés à sa date : garder l'ordre si les dates changent.

## Deuxième série de neuf articles programmés
Articles 8702 à 8710, un tous les deux jours à 8 h (heure du Cameroun), du 14 au 30 janvier 2027. Sources : `tmp/prolitcam/articles/serie3/`. Ne pas utiliser de balise `<table>` dans un article : le style mobile du blog lui ajoute les étiquettes de l'article 7995.

## Vitesse du site (25 décembre 2026)

- Module `wp-content/mu-plugins/prolitcam-vitesse.php` (source : `tmp/prolitcam/vitesse/`). Les visiteurs non connectés en profitent ; l'éditeur Elementor n'est pas concerné.
- Comparer sans le module : ajouter `?pl_vitesse=non` à une adresse. Tout arrêter : supprimer ce fichier, ou mettre l'option `pl_vitesse_off` à `1`.
- Cache du navigateur : bloc « Prolitcam Vitesse » à la fin de `.htaccess`. Ancien contenu dans l'option `pl_vitesse_htaccess_avant`.
- Accueil 8524 : photo en WebP (8712, téléphone 8713), vignette 8714, titres des trois cartes en h2. Ancienne version dans l'option `pl_accueil_avant_vitesse`.
- Police Rethink Sans servie depuis `wp-content/uploads/prolitcam-vitesse/` ; adresse changée dans le CSS du kit 7.
- Les copies WebP (`photo.jpg.webp`) sont créées à côté des originaux, qui restent intacts.
- Si un widget Royal Addons ou un bloc d'avis clients est ajouté à l'accueil, revoir la liste des fichiers retirés dans `pl_vit_accueil`. Les widgets Royal Addons sont détectés seuls, pas les avis clients.
- Une image remplacée sous le même nom peut rester un an dans le navigateur des visiteurs : donner un nouveau nom au fichier.
