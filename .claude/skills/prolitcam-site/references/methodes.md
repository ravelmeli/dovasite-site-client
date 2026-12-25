# Méthodes

## 1. Modifier le site avec Novamira

Charger la compétence `novamira` si elle est disponible. Commande de base :

```bash
novamira --site prolitcam.com --yes run novamira/execute-php --input @appel.json --json
```

`scripts/preparer_php.py` fabrique `appel.json` à partir d'un fichier PHP et de données. Le code PHP renvoie son résultat avec `return`. Le champ `novamira_review` décrit honnêtement le changement : `attention` de 0 à 10, `summary`, `request_id`.

**Structure d'un changement sûr :** vérifier que le contenu actuel est celui attendu, sinon s'arrêter ; sauvegarder l'ancien ; modifier ; relire et renvoyer des preuves. Pour un fichier ou `.htaccess`, tester plusieurs pages après chaque étape et annuler l'étape si l'une échoue. Modèle : `tmp/prolitcam/vitesse/maj_accueil.py`.

**Si la réponse contient `novamira_confirmation` :**
1. Donner à la personne le lien `https://prolitcam.com/wp-admin/admin.php?page=novamira-ai-activity&request=<id>`.
2. Lancer en arrière-plan la commande d'attente fournie dans la réponse (`wait_command`).
3. Lire le résultat avec `novamira/confirmation-status` et `{"request_id":"<id>"}`, dans `tool_result.structuredContent.return_value`.
4. Ne renvoyer l'appel que si l'outil le demande, ou si aucune demande n'est enregistrée et que le site prouve que rien n'a été exécuté.

Pour une page Elementor, passer par `\Elementor\Plugin::$instance->documents->get($id, false)->save([...])` afin que les styles soient régénérés. Conserver tous les réglages existants de la page : les fusionner, ne pas les remplacer. Dans `update_post_meta`, protéger le JSON avec `wp_slash`.

## 2. Style

- CSS de l'accueil : `elementor/page.css` ; en-tête : `header.css` ; pied de page : `footer.css`. CSS du kit : `site.css`, `blog.css`, `boutique.css`, `legal/`. `build.py` construit l'accueil, l'en-tête et le pied de page.
- Modifier la source et le site en même temps, pour qu'ils restent identiques.
- Le site doit rester modifiable dans Elementor : préférer des widgets natifs et des classes `pl-…` à un bloc HTML unique.
- Les effets sont coupés quand l'appareil demande moins d'animations. Garder ce comportement.

## 3. Images

- Format WebP, sous 200 Ko, avec texte alternatif. Photos libres de droits seulement, en attendant celles du client.
- Envoi : `scripts/envoyer_images.py <dossier>`, vers `wp-content/uploads/2026/12/` par défaut. N'écrase rien.
- Donner un **nouveau nom** à une image remplacée, car le navigateur garde l'ancienne pendant un an.

## 4. Articles de blog

1. Proposer les sujets, attendre le choix, puis rédiger. Longueur habituelle : 900 à 1 000 mots, français simple, titres en questions, sources en fin d'article.
2. Écrire en mini-markdown, comme `articles/serie3/*.md`. Blocs : `[[fig|image|alt|légende]]`, `[[duo|…]]`, `[[mini|texte|message]]`, `[[appel|titre|texte|message]]`, `[[sources|…]]`, `[[table|a;b;c|…]]`.
3. Lancer `python3 articles/serie3/serie3.py <dossier de travail>` : il produit le HTML, contrôle les liens internes et prépare la programmation. Copier ce dossier pour une nouvelle série.
4. Deux appels WhatsApp par article, liens vers des produits réels, titre et description Rank Math, image mise en avant.
5. Programmer à 07:00 UTC, puis vérifier : statut `future`, date, tâche de publication, contenu identique.

**Pas de balise `<table>` dans un article.** Le style mobile du blog lui ajoute les étiquettes de l'article 7995. Le bloc `[[table|…]]` produit une grille sans ce défaut.

Vaccins, maladies, dosages et désinfection : citer une source et recommander une relecture par un vétérinaire ou un technicien.

## 5. Pages légales

Textes générés par `legal/pages.py` avec `legal/infos.json`. Les champs vides correspondent aux informations non reçues ; `provisoire.py` fait une version sans elles. À réception : remplir, régénérer, faire relire par un juriste, republier. Base utilisée : loi camerounaise n° 2010/021 sur le commerce électronique. La loi n° 2024/017 sur les données personnelles n'a été connue que par un article de presse : la vérifier à la source.

## 6. Vitesse

- Mesurer : `scripts/mesurer.sh <nom> <adresse> [desktop]`. Attendre une minute entre deux mesures.
- Voir une page sans le module : `?pl_vitesse=non`. Les images et le cache navigateur restent actifs dans ce cas.
- Avant de changer le module : tester hors ligne, puis comparer avec `scripts/comparer_page.js`.
- Un nouvel élément sur l'accueil peut avoir besoin d'un fichier retiré. Voir les listes `$css` et `$js` dans `pl_vit_accueil`. Les widgets Royal Addons sont détectés seuls, **pas les avis clients**.
- CSS et JavaScript inutilisés d'Elementor : laissés volontairement.

## 7. Contrôles et pièges

- **Erreur 429 :** l'hébergeur bloque les chargements rapprochés. Une page qui semble cassée pendant les tests peut l'être seulement pour cette raison. Regarder les codes de réponse avant de conclure.
- `scripts/comparer_page.js` charge les fichiers un par un et compare chaque élément avec et sans le module.
- Après un changement, l'adresse sans `?v=` peut montrer l'ancienne page pendant quelques minutes.
- Contrôler les débordements horizontaux à 390 px, les images manquantes, les onglets, la FAQ, le menu et les liens WhatsApp.
- Ne pas laisser de fichiers de test dans le dépôt.
