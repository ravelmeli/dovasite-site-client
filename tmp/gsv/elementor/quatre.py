"""Tarifs, FAQ, Contact, À propos avec les deux sens. Usage : python3 quatre.py quatre.json(pages en ligne) a2.json(accueil publié) sortie.json"""
import json, sys, copy, re
D = json.load(open(sys.argv[1], encoding='utf-8')); A = json.load(open(sys.argv[2], encoding='utf-8'))['data']; avant = copy.deepcopy(D); U = 'https://gsvbs.com/envoi-colis-cameroun-usa/'; n = [0x5f10000]
def idd(): n[0] += 1; return format(n[0], 'x')
def tous(e):
    for x in e: yield x; yield from tous(x['elements'])
def un(d, f): r = [x for x in tous(d) if f(x)]; assert len(r) == 1, len(r); return r[0]
def neuf(x):
    x = copy.deepcopy(x)
    for y in tous([x]):
        y['id'] = idd()
        for k in ('icon_list', 'items'):
            for i in y['settings'].get(k, []): i['_id'] = idd()
    return x
def rempl(p, k, a, b): x = un(D[p], lambda x: isinstance(x['settings'].get(k), str) and a in x['settings'][k]); x['settings'][k] = x['settings'][k].replace(a, b)
cl = lambda x: x['settings'].get('css_classes', '').split()
def bande(titre, texte, liste, bouton, url):
    b = neuf(un(A, lambda x: 'gv-ret-w' in cl(x))); t = list(tous([b]))
    for x in t:
        s = x['settings']; w = x.get('widgetType')
        if w == 'heading': s['title'] = titre
        if w == 'text-editor': s['editor'] = f'<p>{texte}</p>'
        if w == 'icon-list':
            for i, l in zip(s['icon_list'], liste): i['text'] = l
        if w == 'button': s['text'] = bouton; s['link']['url'] = url
    return b
def form(p):
    f = un(D[p], lambda x: x.get('widgetType') == 'form' and any(c['custom_id'] == 'service' for c in x['settings']['form_fields'])); m = un(A, lambda x: x.get('widgetType') == 'form' and any(c['custom_id'] == 'service' for c in x['settings']['form_fields']))
    for c in f['settings']['form_fields']:
        for y in m['settings']['form_fields']:
            if c['custom_id'] == y['custom_id'] and c['custom_id'] in ('service', 'ville'): c['field_label'] = y['field_label']; c['field_options'] = y['field_options']
TA, FA, CO, AP = '53', '28', '26', '27'
# Tarifs
un(D[TA], lambda x: x['settings'].get('_element_id') == 'compris')['elements'].append(bande('Du Cameroun vers les États-Unis', 'Le prix dépend du contenu, du poids et de la ville d’arrivée. Nous vous le donnons avant le départ du colis.', ['Prix sur devis', 'Droits de douane américains compris', 'Livraison partout aux États-Unis'], 'Demander un prix', U + '#demande')); form(TA)
# Contact
rempl(CO, 'editor', 'Votre colis arrive à Washington et vous attend au Cameroun.', 'Vos achats arrivent à Washington et vous attendent au Cameroun. Pour un envoi vers les États-Unis, déposez votre colis à Douala.')
do = un(D[CO], lambda x: 'gv-lieu' in cl(x) and any(y['settings'].get('title') == 'Douala' for y in x['elements'])); h = un([do], lambda x: x['settings'].get('title') == 'Vous retirez ici'); h['settings']['title'] = 'Vous retirez et déposez ici'
t = un([do], lambda x: 'Bonapriso' in str(x['settings'].get('editor'))); t['settings']['editor'] += f'<p>Dépôt des colis <a href="{U}">pour les États-Unis</a>\u00a0: écrivez-nous avant de venir.</p>'
rempl(CO, 'editor', 'Douala, Yaoundé ou une autre ville du Cameroun.', 'Au Cameroun ou aux États-Unis, selon le sens de votre envoi.'); form(CO)
# À propos
rempl(AP, 'editor', 'et vous les remet à Douala, à Yaoundé ou chez vous.', 'et vous les remet à Douala, à Yaoundé ou chez vous. Nous livrons aussi vos colis du Cameroun partout aux États-Unis.')
s = un(D[AP], lambda x: 'gv-s' in cl(x) and any('gv-cotes' in cl(y) for y in tous(x['elements']))); s['elements'].append(bande('Et dans l’autre sens', 'Vous déposez votre colis à Douala. Il part par avion et arrive chez votre proche ou votre client aux États-Unis.', ['Articles vérifiés avant le départ', 'Droits de douane américains compris', 'Livraison partout aux États-Unis'], 'Envoyer un colis', U))
# FAQ
Q = [('Comment envoyer un colis du Cameroun aux États-Unis ?', f'Dites-nous d’abord ce que vous envoyez, le poids et la ville d’arrivée. Nous vérifions les articles, puis vous déposez le colis à Douala. Il part par avion et nous le livrons à l’adresse de votre choix. <a href="{U}">Voir les étapes</a>.'),
 ('Où déposer mon colis pour les États-Unis ?', 'À Douala. Écrivez-nous sur WhatsApp avant de venir\u00a0: nous vous indiquons l’agence. Apportez le colis ouvert, avec la liste de son contenu et la valeur de chaque article.'),
 ('Combien coûte un envoi vers les États-Unis ?', f'Le prix est donné sur devis, avec le délai. Il dépend du contenu, du poids et de la ville d’arrivée. <a href="{U}#demande">Demander un prix</a>.'),
 ('Mon proche doit-il payer la douane américaine ?', 'Non. Les droits de douane américains sont compris dans notre prix.'),
 ('Quels produits ne pouvez-vous pas envoyer aux États-Unis ?', f'La viande de brousse, la viande, les fruits et légumes frais, l’ivoire ou les contrefaçons, par exemple. Pour les aliments secs, les cosmétiques et l’artisanat en bois, demandez-nous avant. <a href="{U}#produits">Voir la liste</a>.'),
 ('Puis-je envoyer des marchandises à vendre ?', 'Oui, après accord. Il faut une facture, et parfois d’autres documents selon le produit. Parlez-nous de votre projet avant d’acheter la marchandise.')]
c = un(D[FA], lambda x: x['settings'].get('_element_id') == 'retrait'); m = neuf(c); m['settings']['_element_id'] = 'vers-usa'; T = 'Du Cameroun vers les États-Unis'
un([m], lambda x: x.get('widgetType') == 'heading')['settings']['title'] = T; a = un([m], lambda x: x.get('widgetType') == 'nested-accordion'); i0, r0 = a['settings']['items'][0], a['elements'][0]; a['settings']['items'] = []; a['elements'] = []
for q, r in Q:
    a['settings']['items'].append({**i0, '_id': idd(), 'item_title': q}); y = neuf(r0); un([y], lambda x: x.get('widgetType') == 'text-editor')['settings']['editor'] = f'<p>{r}</p>'; a['elements'].append(y)
p = next(x for x in tous(D[FA]) if c in x['elements']); p['elements'].insert(p['elements'].index(c) + 1, m)
l = un(D[FA], lambda x: x['settings'].get('_css_classes') == 'gv-som')['settings']['icon_list']; k = copy.deepcopy(l[-1]); k.update(_id=idd(), text=T); k['link']['url'] = k['link']['url'].replace('#retrait', '#vers-usa'); l.append(k)
base = [x for x in open('accueil2.css', encoding='utf-8').read().split('\n')]
css = '\n'.join(base).replace('.gv.gv .gv-w.gv-monte.e-con{padding-bottom:0}', '').replace('padding-top:28px;padding-bottom:70px', 'margin-top:48px') + '\n.gv.gv .gv-lieu .gv-p a{color:var(--b);font-weight:600;text-decoration:underline;text-underline-offset:3px}'
out = {}
for i, d in D.items():
    ids = [x['id'] for x in tous(d)]; assert len(ids) == len(set(ids)), i
    out[i] = dict(id=int(i), quoi='page', avant=avant[i], data=d, css=css.replace('.gv.gv', f'.elementor-{i}.elementor-{i}'))
txt = lambda t: re.sub(r'<[^>]+>', '', t).replace('\u00a0', ' ')
json.dump(dict(pages=out, faq=[{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': txt(r)}} for q, r in Q]), open(sys.argv[3], 'w', encoding='utf-8'), ensure_ascii=False); print('ok', {i: len(list(tous(d))) for i, d in D.items()})
