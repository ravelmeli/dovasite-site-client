---
name: prolitcam-site
description: Reprendre ou poursuivre le travail sur le site WordPress https://prolitcam.com/ de Prolitcam SARL (Bafoussam) - accueil, en-tête, pied de page, boutique, fiches produits, panier, blog, articles programmés, pages légales, Rank Math (SEO et moteurs IA), vitesse, WhatsApp, retour en arrière. À utiliser dès qu'une demande cite Prolitcam, son site, sa boutique, ses articles ou son score PageSpeed, même sans nommer cette compétence.
---

# Site Prolitcam

Site client de Dovasite / RAVKEN LLC : aliments pour volailles, porcs et lapins, poussins, matériel d'élevage et conseils. Refait en décembre 2026 avec Elementor. Répondre en français simple.

État relevé le 25 décembre 2026. Le site a pu changer depuis : vérifier en ligne avant de s'appuyer sur un numéro de page, une date ou un réglage.

## Lire selon le besoin

- [État du site](references/etat-du-site.md) : numéros des pages, modèles, produits, articles programmés, réglages, extensions.
- [Méthodes](references/methodes.md) : exécuter une modification avec Novamira, écrire et programmer des articles, images, style, SEO, vitesse, contrôles. À lire avant toute modification.
- [Retour en arrière](references/retour-en-arriere.md) : où se trouve l'ancienne version de chaque élément.
- [Historique et suite](references/historique-et-suite.md) : travaux faits, décisions, informations attendues, idées non autorisées.

Les sources sont dans le dépôt `ravelmeli/dovasite-site-client`, dossiers `tmp/prolitcam/` et `output/prolitcam/`. Les scripts réutilisables sont dans `scripts/` à côté de ce fichier.

## Règles à respecter

1. **Accord avant tout changement visible.** Une demande précise vaut accord pour ce qu'elle demande, pas pour le reste. Proposer le reste, sans le faire.
2. **Les approbations Novamira appartiennent à la personne.** Ne jamais approuver, rejeter ni contourner une demande. Donner le lien et attendre. Ne pas renvoyer un appel en attente.
3. **Ne jamais modifier, désactiver ni supprimer l'extension Novamira**, ni révoquer ses accès : c'est le seul lien avec le site.
4. **Aucun identifiant, mot de passe ou jeton** dans le dépôt, un message ou cette compétence. Si l'accès manque, demander à la personne de le reconfigurer.
5. **Garder l'ancienne version** (brouillon, option WordPress ou fichier) avant de remplacer. Ne pas supprimer ce que l'on n'a pas créé.
6. **Ne rien inventer** : prix, avis clients, numéros légaux, années d'expérience, chiffres techniques. Un exemple fictif doit être signalé comme tel.
7. **Vérifier en ligne** après chaque changement, sur téléphone (390 px) et ordinateur (1366 px), puis dire ce qui a été vérifié et ce qui ne l'a pas été.

## Repères

| Élément | Valeur |
|---|---|
| WhatsApp et téléphone | 691 46 48 74 (`237691464874` dans les liens `wa.me`) |
| Adresse | Carrefour Printemps, Marché B, Bafoussam |
| Horaires affichés | Lundi au samedi, 8 h à 18 h (à confirmer par le client) |
| E-mail affiché | contact@prolitcam.com |
| Direction visuelle | « Version 3 », olive et jaune pâle |
| Couleurs | `#8B9271`, `#646B4B`, `#474D31`, `#FFF3A3`, fond `#F4F3EE`, texte `#181A12` |
| Police | Rethink Sans, hébergée sur le site |
| Commande | Par WhatsApp : 14 produits « externes », sans prix affiché |

Ne pas revenir aux versions 1 et 2 des maquettes : elles ont été abandonnées. La section 4 de `output/prolitcam/guide-corrections.md` décrit encore la version 2.

## Déroulement type

1. Lire l'état du site et les méthodes, puis l'historique si la demande touche un travail déjà fait.
2. Regarder l'état réel en ligne et retrouver la source dans `tmp/prolitcam/`.
3. Préparer et tester hors du site quand c'est possible.
4. Appliquer avec Novamira : le code vérifie l'état attendu, sauvegarde, modifie, puis relit.
5. Contrôler en ligne, sans charger trop de pages à la fois : l'hébergeur bloque (erreur 429).
6. Mettre à jour la source, `output/prolitcam/guide-corrections.md` et les références de cette compétence. Enregistrer sur la branche prévue par la session.
