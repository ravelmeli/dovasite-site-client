# Prolitcam : guide de corrections et de refonte

Relevé fait le 25/12/2026 sur les pages publiques. Rien n'a été modifié sur le site.
Numéro à utiliser partout : **+237 691 46 48 74**.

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
Référence visuelle : `maquette-accueil.html`.

**Réglages globaux** (Réglages du site > Couleurs et Typographie)

| Élément | Valeur |
|---|---|
| Bleu nuit (titres, bandeaux) | #0A1452 |
| Vert (boutons) | #7AB51D, texte #0B1A02 |
| Bleu (liens) | #1A56E8 |
| Vert pâle (fonds) | #EEF6DF |
| Rouge (prix) | #D8261C |
| Police | Archivo, 800 pour les titres, 400 pour le texte |

**Sections de l'accueil, dans l'ordre**

| Section | À utiliser |
|---|---|
| En-tête fixe | Royal Theme Builder > Header + Sticky Section |
| Bannière | Conteneur avec image de fond, titre H1, deux boutons |
| Trois besoins | Trois conteneurs cliquables avec image de fond |
| Matériel, matières premières | Royal Woo Grid, 4 colonnes (2 sur mobile), filtré par catégorie |
| Poussins | Conteneur en deux colonnes, liste et bouton WhatsApp |
| Services, trois étapes | Titres et textes simples |
| Contact | Image, coordonnées et boutons |
| Bouton fixe mobile | Extension Click to Chat, déjà installée |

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
