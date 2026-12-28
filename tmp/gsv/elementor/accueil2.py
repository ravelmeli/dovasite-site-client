"""Accueil avec les deux sens. Usage : python3 accueil2.py accueil-actuel.json sortie.json (part des données en ligne, ne change que les points ci-dessous)."""
import json, sys, copy
d = json.load(open(sys.argv[1], encoding='utf-8')); avant = copy.deepcopy(d); n = [0x5f00000]; U = 'https://gsvbs.com/envoi-colis-cameroun-usa/'
def idd(): n[0] += 1; return format(n[0], 'x')
def tous(e):
    for x in e: yield x; yield from tous(x['elements'])
def un(f):
    r = [x for x in tous(d) if f(x)]; assert len(r) == 1, len(r); return r[0]
def rempl(k, a, b): x = un(lambda x: isinstance(x['settings'].get(k), str) and a in x['settings'][k]); x['settings'][k] = x['settings'][k].replace(a, b)
def W(t, c, **s): return dict(id=idd(), elType='widget', widgetType=t, isInner=False, settings=dict(_css_classes=c, **s), elements=[])
def C(c, *e): return dict(id=idd(), elType='container', isInner=True, settings=dict(content_width='full', flex_direction='column', css_classes=c, html_tag='div'), elements=list(e))
L = lambda u: dict(url=u, is_external='', nofollow='', custom_attributes='')
# 1. Haut de page : un bouton par sens
rempl('editor', 'Fret aérien express (5-7 jours), stockage & consolidation gratuite, et achats assistés sur les plus grands sites américains.', 'Recevez vos achats américains à Douala et Yaoundé en 5 à 7 jours ouvrés, ou envoyez un colis du Cameroun partout aux États-Unis.')
b = un(lambda x: x['settings'].get('text') == "Voir le Guide d'Adresse USA"); b['settings']['text'] = 'Recevoir au Cameroun'
b = un(lambda x: x['settings'].get('text') == 'Notifier un Colis Envoyé'); b['settings'].update(text='Envoyer aux États-Unis', link=L(U))
# 2. Bandeau du deuxième sens, sous les trois cartes
fl = un(lambda x: x['settings'].get('text') == 'Simuler fret aérien')['settings']['selected_icon']; ok = un(lambda x: x['widgetType'] == 'icon-list' and x['settings']['icon_list'][0]['text'] == 'Départs chaque semaine') if 0 else next(x for x in tous(d) if x.get('widgetType') == 'icon-list' and x['settings'].get('_css_classes') == 'gv-ok')
def li(t): i = copy.deepcopy(ok['settings']['icon_list'][0]); i.update(_id=idd(), text=t); return i
bande = C('gv-ret', C('gv-ret-t', W('heading', 'gv-h3', title='Du Cameroun vers les États-Unis', header_size='h2'), W('text-editor', 'gv-p', editor='<p>Pagnes, vêtements, livres, documents\u00a0: déposez votre colis à Douala, nous le livrons à vos proches ou à vos clients.</p>')),
    W('icon-list', 'gv-ok', icon_list=[li('Livraison partout aux États-Unis'), li('Droits de douane américains compris'), li('Prix sur devis, par WhatsApp')]),
    W('button', 'gv-b', text='Envoyer un colis', link=L(U), selected_icon=copy.deepcopy(fl), icon_align='row-reverse'))
w = un(lambda x: 'gv-monte' in x['settings'].get('css_classes', '')); sec = un(lambda x: w in x['elements'])
sec['elements'].insert(sec['elements'].index(w) + 1, C('gv-w gv-ret-w', bande))
# 3. Simulateur, mission, questions
x = un(lambda x: x.get('widgetType') == 'text-editor' and 'Estimez instantanément' in x['settings']['editor']); x['settings']['editor'] = x['settings']['editor'].replace('</p>', f' Pour un envoi vers les États-Unis, <a href="{U}#demande">demandez un devis</a>.</p>'); x['settings']['_css_classes'] += ' gv-lsim'
rempl('editor', 'le meilleur service de livraison USA → Cameroun.', 'le meilleur service de livraison entre les USA et le Cameroun.')
rempl('title', 'Tout savoir sur nos expéditions USA → Cameroun', 'Tout savoir sur nos expéditions entre les USA et le Cameroun')
f = un(lambda x: x.get('widgetType') == 'nested-accordion'); f['settings']['items'].append(dict(_id=idd(), item_title='Envoyez-vous aussi des colis du Cameroun vers les États-Unis ?', element_css_id=''))
r = copy.deepcopy(f['elements'][0]); r['id'] = idd(); r['elements'][0]['id'] = idd(); r['elements'][0]['settings']['editor'] = f'<p>Oui. Vous déposez votre colis à Douala, nous l’expédions par avion et nous le livrons à l’adresse de votre choix aux États-Unis. Le prix est donné sur devis, droits de douane américains compris. Certains produits sont refusés, comme la viande de brousse\u00a0: <a href="{U}#produits">voir la liste</a>.</p>'; f['elements'].append(r)
# 4. Formulaire de devis
fo = un(lambda x: x.get('widgetType') == 'form' and any(c['custom_id'] == 'service' for c in x['settings']['form_fields']))
for c in fo['settings']['form_fields']:
    if c['custom_id'] == 'service': c['field_options'] += '\nCameroun → USA (sur devis)|Envoi Cameroun → USA'
    if c['custom_id'] == 'ville': c['field_label'] = "Ville d'arrivée"; c['field_options'] += '\nÉtats-Unis (ville à préciser)|États-Unis'
ids = [x['id'] for x in tous(d)]; assert len(ids) == len(set(ids))
json.dump(dict(id=16, quoi='page', avant=avant, data=d, css=open('accueil2.css', encoding='utf-8').read().replace('.gv.gv', '.elementor-16.elementor-16')), open(sys.argv[2], 'w', encoding='utf-8'), ensure_ascii=False); print('ok', len(ids))
