# État du site au 25 décembre 2026

## Technique

- WordPress 7.2, thème `royal-elementor-kit`, Elementor 4.4.4 et Pro 4.4.3, Royal Elementor Addons 1.7.1074 et Pro, WooCommerce 11.4.1, Rank Math 1.0.285, Wordfence, Click to Chat, Customer Reviews for WooCommerce, Site Kit, LiteSpeed Cache, WPvivid, Novamira.
- Hébergeur o2switch. Mémoire PHP 256 Mo. Cache de page de quelques minutes : ajouter `?v=<nombre>` pour voir la version fraîche.
- Fuseau du site : UTC. Cameroun = UTC+1, donc 07:00 UTC = 8 h sur place.

## Pages et modèles

| Élément | Numéro | Note |
|---|---|---|
| Accueil | 8524 | Elementor, gabarit canvas |
| En-tête | 8539 | Modèle Royal, tout le site |
| Pied de page | 8540 | Modèle Royal, colonne « Informations légales » comprise |
| Contact | 816 | |
| À propos | 815 | `/a-propos-de-nous/` |
| Boutique | 995 | `/boutique/` ; ancienne adresse redirigée en 301 |
| Panier | 996 | Non indexé |
| Caisse, Compte, Avis | 997, 998, 7454 | Non indexés |
| Modèles boutique, catégories, produit | 458, 464, 475 | Style dans le CSS du kit |
| Pages légales | 8629 à 8634 | Mentions, vente, confidentialité, expédition, retour, facturation. Provisoires, à compléter et faire relire |
| Kit Elementor | 7 | CSS global : style du site, blog, boutique, pages légales |

Produits : 14, de type « externe », sans prix. Leur bouton ouvre WhatsApp avec un message prérempli au nom du produit.

## Articles

Quatre articles en ligne, page Blog 126 : 7985 (poulets de chair), 7995 (élevage le plus rentable), 7991 (monter un projet), 8001 (lapins). Puis 18 articles programmés à 07:00 UTC, catégorie 1 :

| Numéro | Sujet | Date |
|---|---|---|
| 8678 | Poussins, 7 premiers jours | 27 déc. 2026 |
| 8679 | Matériel pour 100 poulets | 29 déc. |
| 8680 | Aliment équilibré | 31 déc. |
| 8681 | Porcs | 2 janv. 2027 |
| 8682 | Baisse de ponte | 4 janv. |
| 8683 | Mycotoxines | 6 janv. |
| 8684 | Picage | 8 janv. |
| 8685 | Tourteau de palmiste | 10 janv. |
| 8686 | Œufs | 12 janv. |
| 8702 | Coût de 100 poulets | 14 janv. |
| 8703 | Pondeuses | 16 janv. |
| 8704 | Poussins de 1, 21 ou 45 jours | 18 janv. |
| 8705 | Chaleur | 20 janv. |
| 8706 | Vendre ses poulets | 22 janv. |
| 8707 | Construire un poulailler | 24 janv. |
| 8708 | Nettoyer entre deux bandes | 26 janv. |
| 8709 | Poissons | 28 janv. |
| 8710 | Saison des pluies | 30 janv. |

Garder cet ordre : chaque article ne renvoie qu'à des articles déjà publiés à sa date. Un article programmé donne une erreur 404 au public avant sa date, c'est normal.

## Rank Math

- Titres, descriptions, données structurées, plan du site `https://prolitcam.com/sitemap_index.xml` et `llms.txt` réglés. Source : `tmp/prolitcam/seo/rankmath.py`.
- Redirections : ancienne boutique vers `/boutique/` (n° 2), `/home-grocery-store-v1/` vers l'accueil.
- Google Search Console : non relié. La balise HTML du client ira dans le réglage `google_verify` de Rank Math.

## Vitesse

- Module `wp-content/mu-plugins/prolitcam-vitesse.php` version 1.1, source dans `tmp/prolitcam/vitesse/`. Agit seulement pour les visiteurs non connectés.
- Sur tout le site : police locale et copies WebP (`photo.jpg.webp`). Sur l'accueil seulement : styles regroupés, fichiers inutiles retirés, photo préchargée, jQuery en bas de page.
- Cache navigateur d'un an : bloc « Prolitcam Vitesse » dans `.htaccess`.
- PageSpeed mobile de l'accueil, mesuré par le client : 73 avant, 100 après. Contact : 71 sur mobile, une seule mesure (styles non regroupés). Boutique, produits et blog non mesurés.
