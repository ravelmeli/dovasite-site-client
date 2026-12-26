"""Les quatre pages GSV (contact, à propos, FAQ, guide d'adresse) -> JSON pour pages.php. Usage : python3 pages.py sortie.json"""
import json, sys, copy
src = open('generer.py', encoding='utf-8').read(); __file__ = 'generer.py'; exec(src[:src.index('page = [')], globals())
SEP = '\u00a0'
def GH(*e, **k): return C('gv-ht', C('gv-w gv-htw', *e), tag='section', id='hero')
def h1(t): return H(t, 'gv-h1 gv-h1s', 'h1', typography_typography='custom', typography_font_family=P, typography_font_weight='800')
def intro(t): x = T(t, 'gv-ch'); x['settings'].update(typography_typography='custom', typography_font_family='DM Sans'); return x
def ACC(l):
    ACC.k = getattr(ACC, 'k', 0) + 1
    a = copy.deepcopy(faq['elements'][0]['elements'][1]); a['settings'].update(items=[dict(_id=idd(), item_title=q, element_css_id='') for q, _ in l], default_state='all_collapsed', title_tag='h3'); a['elements'] = [C('gv-rep', T(r)) for _, r in l]; a['FIXE'] = format(0x7000000 + ACC.k * 0x200000, 'x'); return a
def FIN(t, d, *b): return C('gv-fin', C('gv-w gv-finw', C('gv-col', H(t, 'gv-h2'), T(d)), C('gv-bts', *b)), tag='section')
NOTIF = lambda c='gv-b': B('Notifier un colis', '#notifier', c)
G = '/adresse-usa-colis-cameroun/'; CO = '/contact/'
MAPS = 'https://www.google.com/maps/search/?api=1&query=3479+Holmead+Place+NW+Washington+DC+20010'

# ---------- Contact
can = lambda i, t, d, u, c='': IB(i, f'<a href="{u}"' + (' target="_blank" rel="noopener"' if 'wa.me' in u else '') + f'>{t}</a>', d, 'gv-can ' + c, 'h2')
wa = can('phone', 'WhatsApp', 'Le plus rapide pour un prix, une adresse ou un colis en route.', WA + '?text=Bonjour%20GSV%2C%20je%20voudrais%20des%20informations.', 'gv-canw'); wa['settings']['selected_icon'] = I('whatsapp', 'fa-brands')
contact_p = [
 GH(C('gv-col', h1('Parlez-nous de votre colis'), intro('Une question, un devis ou un colis déjà parti\u00a0? Choisissez le moyen qui vous arrange. Notre équipe répond depuis Washington DC et Douala.'), C('gv-bts', B('Demander un devis', '#contact', 'gv-b gv-gd'), NOTIF('gv-b gv-gd gv-verre'))),
    C('gv-cans', wa, can('phone', '+1 (202) 528-5958', 'Pour nous parler de vive voix. C’est un numéro américain.', TEL), can('envelope', MAIL, 'Pour envoyer des factures, des photos ou une longue liste.', 'mailto:' + MAIL))),
 C('gv-s', C('gv-w', C('gv-tete gv-g', H('Où déposer, où retirer', 'gv-h2'), T('Votre colis arrive à Washington et vous attend au Cameroun.', 'gv-ch')), C('gv-lieux',
    C('gv-lieu', H('Washington DC', 'gv-h3', 'h3'), H('Vos colis arrivent ici', 'gv-vert', 'p'), T('<p>3479 Holmead place NW<br>Washington DC 20010, États-Unis</p><p>Livraisons FedEx, UPS, USPS, Amazon et DHL reçues du lundi au samedi.</p>'), C('gv-bts', B('Voir sur la carte', MAPS, 'gv-lien', 'map-marker-alt', 'on'), B('Remplir l’adresse', G, 'gv-lien', 'arrow-right'))),
    C('gv-lieu', H('Douala', 'gv-h3', 'h3'), H('Vous retirez ici', 'gv-vert', 'p'), T('<p>Agences de Bonapriso et d’Akwa</p><p>Livraison à domicile ou au bureau possible, sur demande.</p>'), C('gv-bts', B('Demander l’itinéraire', WA + '?text=Bonjour%20GSV%2C%20comment%20venir%20%C3%A0%20votre%20agence%20de%20Douala%20%3F', 'gv-lien', ('whatsapp', 'fa-brands'), 'on'))),
    C('gv-lieu', H('Yaoundé', 'gv-h3', 'h3'), H('Vous retirez ici', 'gv-vert', 'p'), T('<p>Agences de Bastos et du Centre</p><p>Livraison à domicile ou au bureau possible, sur demande.</p>'), C('gv-bts', B('Demander l’itinéraire', WA + '?text=Bonjour%20GSV%2C%20comment%20venir%20%C3%A0%20votre%20agence%20de%20Yaound%C3%A9%20%3F', 'gv-lien', ('whatsapp', 'fa-brands'), 'on'))))), tag='section'),
 C('gv-s gv-bleu-s', C('gv-w gv-2 gv-57', C('gv-col', H('Un devis juste dès la première réponse', 'gv-h2'), T('Plus votre demande est précise, plus le prix l’est aussi. Donnez-nous ces trois informations\u00a0:'),
    C('gv-prep', *[C('gv-prl', H(a, 'gv-h4', 'h3'), T(b)) for a, b in (('Ce que vous envoyez', 'Le lien de l’article ou une courte description. Un téléphone et un carton de vêtements n’ont pas le même tarif.'), ('Le poids, même approximatif', 'Regardez la fiche du produit sur le site de la boutique.'), ('La ville d’arrivée', 'Douala, Yaoundé ou une autre ville du Cameroun.'))])), dict(CLONE='gv-fiche')), tag='section', id='contact'),
]

# ---------- À propos
cote = lambda t, k, d, l: C('gv-cote', H(k, 'gv-vert', 'p'), H(t, 'gv-h3', 'h3'), T(d), LI('gv-ok', l))
av = lambda x: C('gv-avis', C('gv-l', H('★★★★★', 'gv-et5', 'p'), H(x[0], 'gv-puce', 'p')), T(f'<blockquote>{x[1]}</blockquote>'), C('gv-l gv-qui', C('gv-col', H(x[2], 'gv-h4', 'h3'), T(x[3])), H('Livraison vérifiée', 'gv-ver', 'p')))
apropos_p = [
 GH(C('gv-col', h1('Un pied à Washington, un pied au Cameroun'), intro('GSV Business Solutions reçoit vos achats américains, les expédie par avion et vous les remet à Douala, à Yaoundé ou chez vous.')), IMG('entrepot', 'Préparation des colis dans le centre de Washington DC', 'gv-ph gv-hph')),
 C('gv-s', C('gv-w gv-hist', H('Pourquoi GSV existe', 'gv-h2'), C('gv-col', T('Acheter aux États-Unis depuis le Cameroun était compliqué\u00a0: une carte refusée, une boutique qui ne livre pas, un colis bloqué sans explication.', 'gv-gros'), T('<p>GSV Business Solutions est née pour répondre à ces besoins concrets de la diaspora et des entrepreneurs camerounais. Nous vous donnons une adresse à Washington DC. Vos commandes y arrivent, nous les contrôlons, puis elles partent par avion avec le dédouanement déjà prévu dans le prix.</p><p>Que vous envoyiez un téléphone à un proche ou des commandes régulières pour votre boutique, vous savez qui appeler et où est votre colis.</p>'))), tag='section'),
 C('gv-s gv-clair', C('gv-w', C('gv-tete gv-g', H('Deux équipes pour un même colis', 'gv-h2')), C('gv-cotes',
    cote('Washington DC', 'Au départ', 'Au 3479 Holmead place NW, l’équipe reçoit vos paquets et prépare le vol.', ['Réception des livraisons du lundi au samedi', 'Contrôle, pesée et étiquette à votre nom', 'Regroupement de vos achats dans un seul carton', 'Photos avant le départ, si vous les demandez']),
    W('icon', 'gv-vol', selected_icon=I('plane')),
    cote('Douala et Yaoundé', 'À l’arrivée', 'Dans nos agences, l’équipe termine les formalités et vous prévient.', ['Dédouanement avec nos transitaires', 'Message WhatsApp dès que le colis est prêt', 'Retrait en agence', 'Livraison à domicile ou au bureau, sur demande']))), tag='section'),
 chiffres,
 C('gv-s', C('gv-w gv-hist', C('gv-col', H('Ce que vous pouvez attendre de nous', 'gv-h2'), T('Quatre règles simples, du premier message à la remise du colis.')), C('gv-regles', *[C('gv-prl', H(a, 'gv-h4', 'h3'), T(b)) for a, b in (('Un prix annoncé avant le départ', 'Le tarif au kilo comprend la réception à Washington, le vol et le dédouanement standard.'), ('Un colis contrôlé et scellé', 'Chaque paquet est pesé, étiqueté à votre nom, puis fermé par un scellé de sécurité avant le départ.'), ('Un départ chaque semaine', 'Comptez 5 à 7 jours ouvrés après le décollage pour Douala ou Yaoundé.'), ('Une vraie personne qui répond', 'Sur WhatsApp, 7j/7, pour vos questions, vos commandes et le suivi.'))])), tag='section'),
 C('gv-s gv-clair', C('gv-w', C('gv-tete gv-g', H('Ils nous confient leurs colis', 'gv-h2')), C('gv-av2', av(AV[2]), av(AV[1]))), tag='section'),
 FIN('Votre premier colis part d’ici', 'Remplissez l’adresse de Washington, passez votre commande et prévenez-nous.', B('Obtenir mon adresse USA', G, 'gv-b gv-gd', 'arrow-right'), B('Nous contacter', CO, 'gv-b gv-gd gv-verre')),
]

# ---------- FAQ
lk = lambda t, u: f'<a href="{u}">{t}</a>'
CAT = [
 ('adresse', 'Adresse et envoi', [
  ('Comment envoyer un colis à votre adresse aux USA\u00a0?', f"À la commande, mettez «\u00a0GSV Business solutions\u00a0» comme nom, votre nom comme prénom, puis 3479 Holmead place NW, Washington DC 20010. Ajoutez votre numéro camerounais et votre ville dans le complément d'adresse. {lk('Le guide', G)} remplit l'adresse pour vous."),
  ("Pourquoi ajouter mon numéro et ma ville dans le complément d'adresse\u00a0?", "C'est cette ligne qui nous dit à qui est le colis et où il va. Exemple\u00a0: +237 699 12 34 56 DLA pour Douala. Sans elle, l'identification prend plus de temps."),
  ("J'ai mon numéro de suivi, que dois-je faire\u00a0?", f"Prévenez-nous tout de suite avec le bouton {lk('Notifier un colis', '#notifier')}. Nous savons alors quoi attendre et pour qui."),
  ('Puis-je déposer un colis moi-même à Washington\u00a0?', f"Oui, au 3479 Holmead place NW. Écrivez-nous sur {lk('WhatsApp', WA)} avant de venir, pour être sûr que quelqu'un vous attend."),
  ('Y a-t-il des produits que vous ne pouvez pas transporter\u00a0?', f"Oui. Nous refusons par exemple les armes, les feux d'artifice, le gaz, les produits inflammables, les contrefaçons et les crèmes à l'hydroquinone. Pour un parfum, un aérosol, une batterie seule, un médicament ou un bijou, demandez-nous avant d'acheter. {lk('Voir la liste complète', G + '#produits')}."),
 ]),
 ('delais', 'Délais et suivi', [
  ('Combien de temps faut-il entre Washington DC et le Cameroun\u00a0?', "En moyenne 5 à 7 jours ouvrés après le décollage du vol hebdomadaire vers Douala ou Yaoundé."),
  ('Quand partent les avions\u00a0?', "Un départ a lieu chaque semaine. Demandez-nous la date du prochain vol sur WhatsApp."),
  ('Comment savoir où est mon colis\u00a0?', f"Écrivez votre référence dans {lk('le suivi', '/#suivi')}. L'équipe vous répond sur WhatsApp et vous dit à quelle étape il se trouve."),
 ]),
 ('prix', 'Prix et douane', [
  ("Combien coûte l'envoi\u00a0?", f"15\u00a0$ par kilo pour les vêtements et les colis du quotidien, 16\u00a0$ pour les cosmétiques et 18\u00a0$ pour l'électronique. Le {lk('calculateur', '/#calculateur')} donne une estimation en dollars et en FCFA."),
  ('Le dédouanement est-il compris\u00a0?', "Oui, nos tarifs aériens comprennent le dédouanement standard à Douala et à Yaoundé. Vous n'avez pas de démarche à faire à l'aéroport."),
  ("Y a-t-il des frais en plus\u00a0?", "La livraison à domicile ou au bureau ajoute 15\u00a0$. L'envoi vers une autre ville que Douala ou Yaoundé ajoute 25\u00a0$. Le calculateur affiche ces montants avant votre demande."),
 ]),
 ('achats', 'Achats assistés et regroupement', [
  ("Je n'ai pas de carte américaine, pouvez-vous acheter pour moi\u00a0?", "Oui. Envoyez-nous les liens des articles. Nous calculons le total en FCFA, vous réglez au Cameroun, puis nous passons la commande aux États-Unis."),
  ('Quelle est votre commission\u00a0?', "7\u00a0% du montant des achats."),
  ('Comment payer un achat assisté\u00a0?', "En FCFA au Cameroun, en espèces, par dépôt ou par virement."),
  ('Puis-je regrouper plusieurs commandes\u00a0?', "Oui. Nous gardons vos paquets gratuitement jusqu'à 30 jours à Washington DC, puis nous les mettons dans un seul carton pour réduire le poids facturé."),
  ('Pouvez-vous me montrer mes articles avant le départ\u00a0?', "Oui, demandez des photos de contrôle avant l'expédition."),
 ]),
 ('retrait', 'Retrait au Cameroun', [
  ('Où retirer mon colis\u00a0?', "À Douala, dans nos agences de Bonapriso et d'Akwa. À Yaoundé, à Bastos et au Centre. Vous recevez un SMS et un message WhatsApp dès que le colis est prêt."),
  ('Livrez-vous à domicile\u00a0?', "Oui, chez vous ou au bureau. Dites-le dans votre demande de devis."),
  ('Je suis à Bafoussam, à Kribi ou dans une autre ville\u00a0?', f"Nous livrons partout au Cameroun. Précisez votre ville dans {lk('votre demande', CO)}."),
 ]),
]
faq_p = [
 GH(C('gv-col', h1('Vos questions sur l’envoi de colis'), intro('Adresse, délais, prix, douane, retrait\u00a0: tapez un mot ou choisissez un sujet.'), W('html', 'gv-chq', html='<form class="cq" role="search" onsubmit="return false"><label for="cq">Rechercher une question</label><input id="cq" type="search" placeholder="Exemple : douane, photo, Bafoussam" autocomplete="off"><p aria-live="polite"></p></form>'))),
 C('gv-s', C('gv-w gv-pol', C('gv-somc', H('Sujets', 'gv-h4', 'p'), LI('gv-som', [(t, '#' + i) for i, t, _ in CAT], None), tag='nav'), C('gv-txt', *[C('gv-art gv-cat', H(t, 'gv-h3'), ACC(l), tag='section', id=i) for i, t, l in CAT])), tag='div'),
 FIN('Votre question n’est pas ici\u00a0?', 'Posez-la sur WhatsApp ou par e-mail. Une personne vous répond.', B('Écrire sur WhatsApp', WA + '?text=Bonjour%20GSV%2C%20j%27ai%20une%20question.', 'gv-b gv-gd', ('whatsapp', 'fa-brands'), 'on'), B('Page contact', CO, 'gv-b gv-gd gv-verre')),
 W('html', 'gv-js2', html='<script>' + lire('faq.js') + '</script>'),
]

# ---------- Guide d'adresse
g0 = lire('guide.html'); a = g0.index('<div class="ga-m">')
etiq = '''<div class="ga-m et"><p class="et-h"><b>Votre étiquette</b><span>Elle change quand vous remplissez le formulaire</span></p><div class="et-c"><p class="et-p"><span>USPS · UPS · FedEx</span><span>→ <b data-c="v">DLA</b></span></p><p class="et-l">SHIP TO</p><address><b>GSV Business solutions</b><br><span data-c="nom">Jean Dupont</span><br>3479 Holmead place NW<br><mark data-c="l2">+237 699 12 34 56 DLA</mark><br>Washington DC 20010, USA<br>Tel +1 (202) 528-5958</address><i class="et-b" aria-hidden="true"></i></div><p>La ligne jaune nous dit à qui est le colis. Ne l'oubliez jamais.</p></div></div>'''
# Sources : FAA (marchandises dangereuses), trade.gov Cameroun (avril 2026), USPS IMM Cameroun, ministère de la Santé du Cameroun (19 août 2022)
def pr(c, ic, t, d, l): return C('gv-pr3 ' + c, H(t, 'gv-h3', 'h3'), T(d), LI('gv-ok', l, ic))
PRODUITS = C('gv-s gv-clair', C('gv-w', C('gv-tete gv-g', H('Ce qui peut voyager, ce qui ne peut pas', 'gv-h2'), T('Les règles viennent de la sécurité aérienne et de la douane. Regardez cette liste avant de payer votre commande.', 'gv-ch')), C('gv-3 gv-prs',
    pr('p-oui', 'check', 'Voyage normalement', 'Vous pouvez commander.', ['Vêtements et chaussures neufs', 'Téléphones, ordinateurs et tablettes neufs, avec leur batterie à l’intérieur', 'Sacs, montres et accessoires', 'Livres et papeterie', 'Jouets sans pile ni batterie séparée', 'Crèmes et soins sans substance interdite', 'Articles de maison et petit équipement']),
    pr('p-dem', 'question', 'Demandez-nous avant', 'Possible ou non selon le produit, la quantité et les papiers.', ['Parfums, vernis et produits à base d’alcool', 'Aérosols\u00a0: déodorants, laques, mousses', 'Batteries seules et batteries externes', 'Médicaments et compléments alimentaires', 'Alcool et tabac', 'Vêtements et appareils électroniques d’occasion', 'Bijoux, or, argent et pierres précieuses', 'Pièces auto\u00a0: airbags, batteries, pièces ayant contenu du carburant']),
    pr('p-non', 'times', 'Nous ne transportons pas', 'Ces colis seront refusés.', ['Armes, munitions et explosifs', 'Feux d’artifice et pétards', 'Gaz, briquets et recharges', 'Essence, peintures et solvants inflammables', 'Javel concentrée, acides et produits corrosifs', 'Drogues et produits toxiques ou radioactifs', 'Contrefaçons', 'Crèmes à l’hydroquinone, au mercure ou aux corticoïdes', 'Batteries gonflées ou abîmées'])),
    C('gv-note', IB('question-circle', 'Un doute sur un article\u00a0?', 'Envoyez-nous le lien avant d’acheter. Cette liste est indicative et les règles peuvent changer.', 'gv-nb', 'p'), C('gv-bts', B('Demander sur WhatsApp', WA + '?text=Bonjour%20GSV%2C%20est-ce%20que%20cet%20article%20peut%20voyager%20%3F%20Lien%20%3A%20', 'gv-b', ('whatsapp', 'fa-brands'), 'on')))), tag='section', id='produits')
guide_p = [
 GH(C('gv-col', h1('Comment adresser vos colis aux USA pour une livraison au Cameroun'), intro('Remplissez trois cases, copiez l’adresse dans votre boutique, puis prévenez-nous. Nous nous occupons du reste.'), C('gv-bts', B('Créer mon adresse', '#adresse', 'gv-b gv-gd', 'arrow-right'), NOTIF('gv-b gv-gd gv-verre'))),
    C('gv-pas', *[C('gv-pasl', H(a_, 'gv-h3', 'h2'), T(b_)) for a_, b_ in (('Créez l’adresse', 'Votre nom, votre numéro et votre ville au Cameroun.'), ('Commandez', 'Collez l’adresse sur Amazon, eBay, Walmart, Shein ou une autre boutique.'), ('Prévenez-nous', 'Envoyez le numéro de suivi dès que la boutique vous le donne.'))])),
 C('gv-s gv-clair', C('gv-w', C('gv-tete gv-g', H('Votre adresse à Washington DC', 'gv-h2'), T('Chaque ligne se copie d’un clic. Gardez l’ordre\u00a0: c’est celui des boutiques américaines.', 'gv-ch')), W('html', 'gv-guide', html=g0[:a] + etiq)), tag='section', id='adresse'),
 C('gv-s', C('gv-w gv-hist', C('gv-col', H('Quand la boutique demande autre chose', 'gv-h2'), T('Les cases changent d’un site à l’autre. Voici où mettre chaque information.')), C('gv-regles', *[C('gv-prl', H(a_, 'gv-h4', 'h3'), T(b_)) for a_, b_ in (
    ('Une seule case pour le nom', 'Écrivez les deux à la suite\u00a0: GSV Business solutions Jean Dupont, avec votre nom à la place.'), ('Pas de case «\u00a0Apt, Suite, Unit\u00a0»', 'Cherchez «\u00a0Address line 2\u00a0». Votre numéro et votre ville vont là.'), ('Une liste pour l’État', 'Choisissez District of Columbia, souvent écrit DC. Ce n’est pas l’État de Washington, qui est de l’autre côté du pays.'), ('Un numéro de téléphone américain', 'Mettez le nôtre\u00a0: +1 (202) 528-5958. Le livreur peut ainsi nous joindre.'))])), tag='section'),
 PRODUITS,
 C('gv-s gv-nuit', C('gv-w', C('gv-tete gv-g', H('Trois oublis qui retardent un colis', 'gv-h2')), C('gv-3 gv-oub', *[C('gv-ou', H(a_, 'gv-h3', 'h3'), T(b_)) for a_, b_ in (('Votre nom sans celui de GSV', 'Le livreur cherche GSV Business solutions à cette adresse. Mettez toujours les deux noms.'), ('La ville d’arrivée', 'DLA pour Douala, YDE pour Yaoundé, BAF pour Bafoussam, KBI pour Kribi.'), ('Le numéro de suivi', 'Sans lui, nous découvrons votre colis à son arrivée. Avec lui, nous l’attendons.'))])), tag='section'),
 W('html', 'gv-js2', html='<script>' + lire('etiquette.js') + '</script>'),
 FIN('Votre commande est passée\u00a0?', 'Donnez-nous le numéro de suivi. Nous attendons votre colis à Washington DC.', NOTIF('gv-b gv-gd'), B('Aide sur WhatsApp', WA + '?text=Bonjour%20GSV%2C%20j%27ai%20besoin%20d%27aide%20pour%20l%27adresse.', 'gv-b gv-gd gv-verre', ('whatsapp', 'fa-brands'), 'on')),
]
PG = [('contact', 'Contact', 'Contact – GSV Business Solutions, envoi de colis USA Cameroun', 'WhatsApp, téléphone, e-mail et demande de devis. Dépôt à Washington DC, retrait à Douala et Yaoundé.', contact_p),
 ('a-propos', 'À propos de nous', 'À propos de GSV Business Solutions – Washington DC et Cameroun', 'GSV reçoit vos achats à Washington DC, les expédie par avion et vous les remet à Douala, à Yaoundé ou chez vous.', apropos_p),
 ('faq', 'FAQ', 'FAQ – Envoi de colis des USA au Cameroun | GSV', 'Adresse, délais, prix au kilo, douane, achats assistés et retrait : les réponses sur l’envoi de colis des USA au Cameroun.', faq_p),
 ('adresse-usa-colis-cameroun', 'Comment adresser vos colis aux USA pour une livraison au Cameroun', 'Adresse USA pour envoyer un colis au Cameroun | GSV', 'Créez votre adresse à Washington DC, copiez-la sur Amazon, eBay ou Shein et recevez votre colis au Cameroun en 5 à 7 jours ouvrés.', guide_p)]
json.dump(dict(css=lire('confidentialite.css').strip() + '\n' + lire('pages.css').strip(), pages=[dict(slug=s, titre=t, seo=o, desc=d, data=x) for s, t, o, d, x in PG]), open(sys.argv[1], 'w', encoding='utf-8'), ensure_ascii=False)
