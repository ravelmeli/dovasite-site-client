"""Tarifs et achats assistés -> JSON pour pages.php. Usage : python3 pages3.py sortie.json"""
import copy, json, sys
s0 = open('pages2.py', encoding='utf-8').read(); exec(s0[:s0.index('archive = [')], globals())
TA, AA = '/tarifs/', '/achats-assistes-usa/'
N = '\u00a0'
cat = {i: l for i, _, l in CAT}
fc = lambda u: f'{round(u * 620):,}'.replace(',', N) + N + 'FCFA'

recu = f'''<div class="rc" role="table" aria-label="Exemple de prix"><p class="rc-t"><b>Exemple</b><span>5 kg de vêtements, de Washington DC à Douala</span></p>
<div role="row"><span role="cell">Transport, 5 kg × 15 $</span><b role="cell">75{N}$</b></div><div role="row"><span role="cell">Dédouanement standard</span><b role="cell">Compris</b></div><div role="row"><span role="cell">Stockage, jusqu’à 30 jours</span><b role="cell">Gratuit</b></div><div role="row"><span role="cell">Retrait en agence</span><b role="cell">Gratuit</b></div>
<div class="rc-s" role="row"><span role="cell">Total</span><b role="cell">75{N}$ <i>≈ {fc(75)}</i></b></div></div>'''
L4 = [('Vêtements et colis du quotidien', 15), ('Cosmétiques et soins', 16), ('Téléphones, ordinateurs et électronique', 18), ('Pièces mécaniques et auto', 15)]
grille = '<table class="px gr"><thead><tr><th scope="col">Ce que vous envoyez</th>' + ''.join(f'<th scope="col">{k}{N}kg</th>' for k in (1, 5, 10, 20)) + '</tr></thead><tbody>' + ''.join(f'<tr><th scope="row">{t}</th>' + ''.join(f'<td>{p * k}{N}$<span>{fc(p * k)}</span></td>' for k in (1, 5, 10, 20)) + '</tr>' for t, p in L4) + f'</tbody></table><p class="px-n">Montants en FCFA indicatifs, au taux de 620 FCFA pour 1{N}$.</p>'
tarifs_p = [
 GH(C('gv-col', h1(f'15{N}$ le kilo, dédouanement compris'), intro('Un prix au kilo, selon ce que vous envoyez. Vous connaissez le montant avant le départ du colis.'), C('gv-bts', B('Calculer mon prix', '#calculateur', 'gv-b gv-gd', 'arrow-right'), B('Demander un devis', '#contact', 'gv-b gv-gd gv-verre'))), W('html', 'gv-rcw', html=recu)),
 C('gv-s', C('gv-w', tg('Le prix selon le contenu et le poids', 'Pour un envoi vers Douala ou Yaoundé, avec retrait en agence.'), W('html', 'gv-pxw', html=grille)), tag='section', id='grille'),
 C('gv-s gv-clair', C('gv-w gv-2 gv-cpt', C('gv-du', H('Compris dans le prix', 'gv-h2'), LI('gv-ok', ['Réception, contrôle et pesée à Washington DC', 'Stockage jusqu’à 30 jours', 'Regroupement de vos achats dans un seul carton', 'Vol vers Douala ou Yaoundé', 'Dédouanement standard', 'Message WhatsApp quand le colis est prêt'])),
    C('gv-du', H('En plus, si vous le demandez', 'gv-h2'), W('html', 'gv-pxw', html=f'<table class="px"><tbody><tr><th scope="row">Livraison à domicile ou au bureau</th><td>15{N}$<span>{fc(15)}</span></td></tr><tr><th scope="row">Autre ville que Douala ou Yaoundé</th><td>25{N}$<span>{fc(25)}</span></td></tr><tr><th scope="row">Achat assisté</th><td>7{N}%<span>du prix d’achat</span></td></tr></tbody></table>'), B('Comment marche l’achat assisté', AA, 'gv-lien', 'arrow-right'))), tag='section', id='compris'),
 C('gv-s gv-nuit', C('gv-w', tg('Calculez votre envoi'), W('html', 'gv-calc', html=lire('calcul.html'))), tag='section', id='calculateur'),
 C('gv-s', C('gv-w gv-hist', C('gv-col', H('Bon à savoir', 'gv-h2'), B('Voir trois exemples détaillés', '/prix-envoi-colis-usa-cameroun/', 'gv-lien', 'arrow-right')), regles([
    ('Quand payez-vous le transport\u00a0?', 'À la pesée ou à la livraison. Le site ne vous demande aucun paiement en ligne.'), ('Le poids qui compte', 'C’est celui que nous mesurons à Washington DC. L’estimation du site sert à prévoir votre budget.'),
    ('Un colis mixte', 'Un carton peut contenir des vêtements et un téléphone. Dites-nous ce qu’il y a dedans\u00a0: chaque type d’article a son tarif.'), ('Un gros volume ou un objet encombrant', 'Demandez un devis avant d’acheter. Nous étudions le prix avec vous.')])), tag='section'),
 C('gv-s gv-bleu-s', C('gv-w gv-2 gv-57', C('gv-col', H('Un prix confirmé pour votre colis', 'gv-h2'), T('Dites-nous ce que vous envoyez, le poids approximatif et la ville d’arrivée. Nous vous répondons avec un montant et un délai.'), C('gv-bts', B('Demander sur WhatsApp', WA + '?text=Bonjour%20GSV%2C%20je%20voudrais%20un%20prix%20pour%20un%20envoi.', 'gv-b', ('whatsapp', 'fa-brands'), 'on'))), dict(CLONE='gv-fiche')), tag='section', id='contact'),
]

ach = f'''<form class="aa" data-taux="620" data-com="7" onsubmit="return false"><h2>Combien allez-vous payer{N}?</h2>
<label for="aa-p">Prix de l’article, en dollars</label><div class="aa-i"><input id="aa-p" type="number" inputmode="decimal" min="1" max="20000" step="any" value="200"><span>$</span></div>
<div class="aa-2"><div><label for="aa-t">Type d’article</label><select id="aa-t"><option value="15">Vêtements</option><option value="16">Cosmétiques, soins</option><option value="18">Électronique</option><option value="15">Pièces auto</option><option value="15">Autre, quotidien</option></select></div><div><label for="aa-k">Poids, en kilos</label><input id="aa-k" type="number" inputmode="decimal" min="0.1" max="500" step="any" value="2"></div></div>
<dl aria-live="polite"><div><dt>Article</dt><dd data-a="p">200 $</dd></div><div><dt>Commission GSV, 7{N}%</dt><dd data-a="c">14 $</dd></div><div><dt>Transport et dédouanement</dt><dd data-a="t">30 $</dd></div><div class="aa-s"><dt>Total estimé</dt><dd><b data-a="s">244 $</b><span data-a="x">≈ {fc(244)}</span></dd></div></dl>
<p>Retrait à Douala ou Yaoundé. La boutique peut ajouter une taxe de vente américaine et ses frais de livraison.</p></form>'''
dem = '''<form class="dm" onsubmit="return false"><label for="dm-l">Lien de l’article</label><input id="dm-l" type="url" inputmode="url" placeholder="https://www.amazon.com/…" autocomplete="off">
<label for="dm-d">Taille, couleur, modèle</label><input id="dm-d" type="text" placeholder="Exemple : taille 9 US, noir" autocomplete="off">
<div class="aa-2"><div><label for="dm-q">Quantité</label><input id="dm-q" type="number" inputmode="numeric" min="1" max="999" value="1"></div><div><label for="dm-v">Ville d’arrivée</label><select id="dm-v"><option>Douala</option><option>Yaoundé</option><option>Bafoussam</option><option>Kribi</option><option>Garoua</option><option>Autre ville</option></select></div></div>
<button type="button">Envoyer sur WhatsApp</button><p role="status">Votre message s’ouvre dans WhatsApp. Vous pouvez le relire avant de l’envoyer.</p></form>'''
mq = copy.deepcopy(marques['elements'][0]['elements'][1]); assert mq['settings']['css_classes'] == 'gv-8'; mq['settings']['css_classes'] = 'gv-bq'
achats = [
 GH(C('gv-col', h1('Choisissez aux USA, payez en FCFA'), intro('Votre carte est refusée, ou vous n’en avez pas\u00a0? Envoyez-nous le lien. Nous achetons l’article aux États-Unis et nous vous l’expédions au Cameroun.'), C('gv-bts', B('Envoyer un lien', '#demande', 'gv-b gv-gd', 'arrow-right'), B('Voir les étapes', '#etapes', 'gv-b gv-gd gv-verre'))), W('html', 'gv-aaw', html=ach)),
 C('gv-s', C('gv-w', tg('Du lien à la livraison'), C('gv-qua', *[C('gv-qu', H(a, 'gv-h3', 'h3'), T(b)) for a, b in (('Vous envoyez le lien', 'Un seul article ou toute une liste, avec la taille, la couleur et la quantité.'), ('Nous donnons le total', 'Vous recevez le montant en FCFA avant toute dépense.'), ('Vous payez au Cameroun', 'En espèces, par dépôt ou par virement. Nous passons ensuite la commande sous 24 heures.'), ('Nous recevons et expédions', 'L’article arrive à Washington DC. Nous vérifions qu’il correspond, puis il prend l’avion.'))])), tag='section', id='etapes'),
 C('gv-s gv-bleu-s', C('gv-w gv-2 gv-57', C('gv-col', H('Préparez votre demande', 'gv-h2'), T('Un lien et quelques précisions suffisent pour recevoir un prix. Plusieurs articles\u00a0? Envoyez le premier, puis ajoutez les autres liens dans la conversation.')), W('html', 'gv-dmw', html=dem)), tag='section', id='demande'),
 C('gv-s', C('gv-w', tg('Où nous achetons pour vous', 'Une autre boutique américaine vous plaît\u00a0? Envoyez-nous le lien quand même.'), mq), tag='section'),
 C('gv-s gv-clair', C('gv-w gv-hist', C('gv-col', H('Avant de choisir', 'gv-h2'), T('Un article mal choisi est difficile à renvoyer depuis le Cameroun. Vérifiez ces quatre points.')), regles([
    ('La taille', 'Les tailles américaines sont différentes. Regardez le guide des tailles de la boutique, surtout pour les chaussures.'), ('Le téléphone débloqué', f'Cherchez le mot «{N}Unlocked{N}». {lk("Lisez nos conseils", "/envoyer-telephone-ordinateur-cameroun/")} avant de commander un téléphone.'),
    ('La tension électrique', f'Cherchez «{N}100-240V{N}» sur la fiche. Un appareil prévu seulement pour 120 volts ne se branche pas directement au Cameroun.'), ('Le droit de voyager', f'Certains produits sont limités ou refusés dans l’avion. {lk("Voir la liste", G + "#produits")}.')])), tag='section'),
 C('gv-s', C('gv-w gv-hist', H('Questions sur les achats assistés', 'gv-h2'), ACC(cat['achats'][1:])), tag='section'),
 FIN('Vous avez déjà trouvé votre article\u00a0?', 'Envoyez le lien. Nous vous répondons avec le total en FCFA.', B('Envoyer un lien', '#demande', 'gv-b gv-gd', 'arrow-right'), B('Voir tous les tarifs', TA, 'gv-b gv-gd gv-verre')),
 W('html', 'gv-js2', html='<script>' + lire('achat.js') + '</script>'),
]
SEO = [('tarifs', 'Tarifs', 'Tarifs colis USA Cameroun : dès 15 $/kg | GSV', 'Tous les tarifs GSV pour envoyer un colis des États-Unis au Cameroun : prix au kilo, suppléments, exemples et calculateur en dollars et en FCFA.', tarifs_p),
 ('achats-assistes-usa', 'Achats assistés USA', 'Acheter aux USA sans carte, payer en FCFA | GSV', 'Pas de carte acceptée sur Amazon, eBay ou Walmart ? GSV achète pour vous aux États-Unis, vous payez en FCFA et recevez au Cameroun. Commission de 7 %.', achats)]
css = '\n'.join(lire(f).strip() for f in ('confidentialite.css', 'pages.css', 'pages2.css', 'pages3.css'))
json.dump(dict(css=css, pages=[dict(slug=s, titre=t, seo=o, desc=d, data=x) for s, t, o, d, x in SEO]), open(sys.argv[1], 'w', encoding='utf-8'), ensure_ascii=False)
