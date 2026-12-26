"""FAQ en un seul bloc, guide en étapes, blog. Usage : python3 rankmath2.py sortie.json"""
import json, re, sys
s0 = open('pages.py', encoding='utf-8').read(); exec(s0[:s0.index('faq_p = [')], globals())
txt = lambda t: re.sub(r'<[^>]+>', '', t).replace('\u00a0', ' ')
m = lambda t: {'title': t, 'type': 'template', 'shortcode': '', 'isPrimary': '1'}
org = {'@id': 'https://gsvbs.com/#organization'}
faq_ = {'@type': 'FAQPage', 'metadata': m('FAQ'), 'mainEntity': [{'@type': 'Question', 'name': txt(q), 'acceptedAnswer': {'@type': 'Answer', 'text': txt(r)}} for _, _, l in CAT for q, r in l]}
et = [('Créez l’adresse', 'Remplissez votre nom, votre numéro et votre ville au Cameroun. Le guide prépare l’adresse de Washington DC à copier.'), ('Commandez', 'Collez l’adresse dans Amazon, eBay, Walmart, Shein ou une autre boutique américaine : 3479 Holmead place NW, Washington DC 20010, avec votre numéro et votre ville dans le complément d’adresse.'), ('Prévenez-nous', 'Envoyez le numéro de suivi à GSV Business Solutions dès que la boutique vous le donne.')]
guide = {'@type': 'HowTo', 'metadata': m('HowTo'), 'name': 'Comment adresser vos colis aux USA pour une livraison au Cameroun', 'description': 'Créer son adresse à Washington DC et recevoir ses achats américains au Cameroun.', 'step': [{'@type': 'HowToStep', 'name': a, 'text': b} for a, b in et]}
blog = {'@type': 'Blog', 'metadata': m('Blog'), 'name': 'Blog GSV Business Solutions', 'description': 'Conseils pour acheter aux États-Unis et recevoir vos colis au Cameroun.', 'publisher': org}
json.dump({'FAQPage': [28, faq_], 'HowTo': [29, guide], 'Blog': [36, blog]}, open(sys.argv[1], 'w'), ensure_ascii=False); print(len(faq_['mainEntity']), 'questions')
