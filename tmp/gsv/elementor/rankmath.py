"""Réglages Rank Math de GSV (moteurs de recherche et IA). Usage : python3 rankmath.py sortie.json (données pour rankmath.php)"""
import json, sys
RES = "GSV Business Solutions est une entreprise d'envoi de colis des États-Unis vers le Cameroun. Elle reçoit les achats à son adresse de Washington DC, les expédie par avion à Douala et à Yaoundé en 5 à 7 jours ouvrés, dédouanement standard compris, à partir de 15 $ le kilo."
PLUS = """## Informations clés
- Activité : fret aérien USA → Cameroun, regroupement de colis, achats assistés aux États-Unis.
- Adresse de réception : 3479 Holmead place NW, Washington DC 20010, États-Unis. Livraisons reçues du lundi au samedi.
- Retrait au Cameroun : Douala (Bonapriso, Akwa) et Yaoundé (Bastos, Centre). Livraison à domicile et vers les autres villes sur demande.
- Délai : 5 à 7 jours ouvrés après le décollage du vol hebdomadaire.
- Prix au kilo : 15 $ vêtements, colis du quotidien et pièces auto ; 16 $ cosmétiques ; 18 $ téléphones, ordinateurs et électronique. Dédouanement standard compris.
- Suppléments : 15 $ pour une livraison à domicile ou au bureau ; 25 $ pour une autre ville que Douala ou Yaoundé.
- Stockage à Washington DC : gratuit jusqu'à 30 jours, avec regroupement dans un seul carton.
- Achats assistés : GSV achète sur Amazon, eBay, Walmart et d'autres boutiques américaines pour une commission de 7 %. Paiement en FCFA au Cameroun, en espèces, par dépôt ou par virement.
- Produits limités ou refusés : https://gsvbs.com/adresse-usa-colis-cameroun/#produits
- Contact : WhatsApp et téléphone +1 (202) 528-5958, e-mail hello@gsvbs.com."""
T = dict(knowledgegraph_type='company', knowledgegraph_name='GSV Business Solutions', website_name='GSV Business Solutions', website_alternate_name='GSV', local_business_type='LocalBusiness', organization_description=RES, url='https://gsvbs.com', email='hello@gsvbs.com',
  phone_numbers=[dict(type='customer support', number='+1-202-528-5958')], local_address=dict(streetAddress='3479 Holmead place NW', addressLocality='Washington', addressRegion='DC', postalCode='20010', addressCountry='US'), price_range='15 $ à 18 $ le kilo', opening_hours=[], local_seo_about_page=27, local_seo_contact_page=26,
  disable_author_archives='on', noindex_archive_subpages='on', search_title='Recherche : %search_query% %page% %sep% %sitename%', pt_page_default_rich_snippet='off', title_separator='–', **{'404_title': 'Page introuvable %sep% %sitename%', 'pt_e-floating-buttons_custom_robots': 'on', 'pt_e-floating-buttons_robots': ['noindex'], 'pt_e-floating-buttons_link_suggestions': 'off'})
G = dict(breadcrumbs='on', breadcrumbs_home_label='Accueil', breadcrumbs_separator='›', breadcrumbs_archive_format='Articles : %s', breadcrumbs_search_format='Résultats pour : %s', breadcrumbs_404_label='Page introuvable', toc_block_title='Sommaire', content_ai_post_types=['post', 'page'], llms_post_types=['page', 'post'], llms_taxonomies=['category'], llms_limit=100, llms_summary=RES, llms_extra_content=PLUS)
M = {'authors_sitemap': 'off', 'include_featured_image': 'on', 'pt_e-floating-buttons_sitemap': 'off', 'pt_product_sitemap': 'off'}
K = {16: 'envoi colis USA Cameroun', 26: 'contact GSV Business Solutions', 27: 'GSV Business Solutions', 28: 'questions envoi colis Cameroun', 29: 'adresse USA Cameroun', 34: 'fret aérien USA Cameroun', 35: 'regroupement de colis USA', 36: 'acheter aux USA depuis le Cameroun', 53: 'tarif colis USA Cameroun', 54: 'achat assisté USA', 39: 'acheter sur Amazon depuis le Cameroun', 40: 'prix envoi colis USA Cameroun', 41: 'envoyer un téléphone au Cameroun'}
zone = [{'@type': 'Country', 'name': 'Cameroun'}, {'@type': 'City', 'name': 'Douala'}, {'@type': 'City', 'name': 'Yaoundé'}]
def serv(nom, typ, desc, offre=None):
    return {'@type': 'Service', 'metadata': {'title': 'Service', 'type': 'template', 'shortcode': '', 'isPrimary': '1'}, 'name': nom, 'description': desc, 'serviceType': typ, 'provider': {'@id': 'https://gsvbs.com/#organization'}, 'areaServed': zone, **({'offers': {'@type': 'Offer', 'priceCurrency': 'USD', 'availability': 'https://schema.org/InStock', **offre}} if offre else {})}
S = {34: serv('Fret aérien USA → Cameroun', 'Fret aérien', 'Transport de colis par avion de Washington DC à Douala et Yaoundé en 5 à 7 jours ouvrés, dédouanement standard compris.', {'price': '15', 'description': 'Prix par kilo, à partir de 15 $'}),
 53: serv('Envoi de colis des États-Unis au Cameroun', 'Envoi de colis', 'Prix au kilo : 15 $ vêtements et colis du quotidien, 16 $ cosmétiques, 18 $ électronique, 15 $ pièces auto. Dédouanement standard compris.', {'price': '15', 'description': 'Prix par kilo, à partir de 15 $'}),
 35: serv('Regroupement de colis à Washington DC', 'Regroupement de colis', 'Stockage gratuit jusqu’à 30 jours et regroupement de plusieurs achats dans un seul carton avant l’envoi au Cameroun.'),
 54: serv('Achats assistés aux États-Unis', 'Achat assisté', 'GSV achète pour vous dans les boutiques américaines avec une commission de 7 %. Paiement en FCFA au Cameroun.')}
json.dump(dict(t=T, g=G, m=M, k=K, s=S, cat=['Import export USA – Cameroun : conseils et guides | GSV', 'Acheter aux États-Unis, préparer un envoi, connaître les prix : tous les conseils de GSV pour importer vos colis au Cameroun.', 'import export USA Cameroun']), open(sys.argv[1], 'w'), ensure_ascii=False)
