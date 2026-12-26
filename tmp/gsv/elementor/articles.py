def art(html):
    """HTML simple -> blocs WordPress, pour rester modifiable dans l'éditeur."""
    import re; o = []
    for b in re.findall(r'<(p|h2|h3|ul|ol|table)>(.*?)</\1>', html, re.S):
        t, x = b; n_ = {'p': 'paragraph', 'h2': 'heading', 'h3': 'heading', 'ul': 'list', 'ol': 'list', 'table': 'table'}[t]; at = ' {"level":3}' if t == 'h3' else ' {"ordered":true}' if t == 'ol' else ''
        if t in ('ul', 'ol'): x = ''.join(f'<!-- wp:list-item --><li>{i}</li><!-- /wp:list-item -->' for i in re.findall(r'<li>(.*?)</li>', x, re.S))
        c = {'h2': ' class="wp-block-heading"', 'h3': ' class="wp-block-heading"', 'ul': ' class="wp-block-list"', 'ol': ' class="wp-block-list"'}.get(t, '')
        y = f'<figure class="wp-block-table"><table class="has-fixed-layout">{x}</table></figure>' if t == 'table' else f'<{t}{c}>{x}</{t}>'
        o.append(f'<!-- wp:{n_}{at} -->\n{y}\n<!-- /wp:{n_} -->')
    return '\n\n'.join(o)
tab = lambda h, *r: '<table><thead><tr>' + ''.join(f'<th>{i}</th>' for i in h) + '</tr></thead><tbody>' + ''.join('<tr>' + ''.join(f'<td>{i}</td>' for i in l) + '</tr>' for l in r) + '</tbody></table>'
ART = [
 dict(slug='acheter-sur-amazon-depuis-le-cameroun', titre='Comment acheter sur Amazon depuis le Cameroun', image='livraison', seo='Acheter sur Amazon depuis le Cameroun : le guide simple | GSV', desc='Adresse à remplir, paiement, choix du vendeur et suivi : comment commander sur Amazon US et recevoir votre colis à Douala ou Yaoundé.', html=art(f'''
<p>Beaucoup d’articles vendus sur Amazon US ne sont pas livrés au Cameroun. La solution est simple : vous les faites livrer à une adresse aux États-Unis, puis un transporteur les amène jusqu’à vous. Voici comment faire, étape par étape.</p>
<h2>1. Créez votre adresse américaine</h2>
<p>Avec GSV, vos colis arrivent à notre adresse de Washington DC. {lk('Notre guide', G)} la prépare avec votre nom, votre numéro et votre ville. Vous n’avez plus qu’à copier chaque ligne.</p>
<h2>2. Ajoutez l’adresse dans Amazon</h2>
<p>Sur amazon.com, ouvrez votre compte, puis la rubrique des adresses. Choisissez United States comme pays et remplissez ainsi :</p>
<ul><li><strong>Full name :</strong> GSV Business solutions, suivi de votre nom</li><li><strong>Address :</strong> 3479 Holmead place NW</li><li><strong>Apt, suite, unit :</strong> votre numéro camerounais et votre ville, par exemple +237 699 12 34 56 DLA</li><li><strong>City :</strong> Washington</li><li><strong>State :</strong> District of Columbia</li><li><strong>ZIP Code :</strong> 20010</li><li><strong>Phone number :</strong> +1 (202) 528-5958</li></ul>
<p>La ligne « Apt, suite, unit » est la plus importante pour nous. C’est elle qui dit à qui est le colis.</p>
<h2>3. Choisissez bien votre article</h2>
<p>Avant de payer, prenez deux minutes pour vérifier :</p>
<ul><li><strong>Le vendeur.</strong> Regardez qui vend et qui expédie, puis lisez les avis récents.</li><li><strong>La prise et la tension.</strong> Les États-Unis utilisent du 120 volts. Cherchez « 100-240V » sur l’appareil ou son chargeur, sinon il faudra un transformateur.</li><li><strong>Le poids du colis.</strong> Il figure souvent dans la fiche du produit et sert à calculer le transport.</li><li><strong>Le droit de voyager.</strong> Certains produits sont refusés dans l’avion. {lk('Consultez la liste', G + '#produits')}.</li></ul>
<h2>4. Payez, ou laissez-nous payer</h2>
<p>Si votre carte est acceptée, réglez directement sur Amazon. Si elle est refusée, envoyez-nous le lien de l’article. Nous l’achetons pour vous avec une commission de 7 %, et vous nous payez en FCFA au Cameroun.</p>
<h2>5. Prévenez-nous</h2>
<p>Dès qu’Amazon vous donne le numéro de suivi, envoyez-le-nous avec le bouton « Notifier un colis ». Plusieurs commandes en route ? Nous pouvons {lk('les réunir dans un seul carton', RG)}, avec 30 jours de stockage gratuit.</p>
<h2>Combien de temps en tout ?</h2>
<p>Comptez le délai de livraison d’Amazon jusqu’à Washington, puis 5 à 7 jours ouvrés après le décollage de notre vol hebdomadaire. Vous recevez un message WhatsApp quand le colis est prêt à être retiré.</p>''')),
 dict(slug='prix-envoi-colis-usa-cameroun', titre='Combien coûte l’envoi d’un colis des USA au Cameroun ? Trois exemples', image='hero', seo='Prix d’un colis USA Cameroun : 3 exemples calculés | GSV', desc='Combien coûte un colis des États-Unis au Cameroun ? Tarifs au kilo, suppléments et trois exemples calculés en dollars et en FCFA.', html=art(f'''
<p>Le prix dépend de trois choses : ce que vous envoyez, le poids et la ville d’arrivée. Voici nos tarifs, puis trois exemples que vous pouvez refaire vous-même.</p>
<h2>Les tarifs au kilo</h2>
{tab(('Contenu', 'Prix du kilo'), ('Vêtements et colis du quotidien', '15 $'), ('Cosmétiques et soins', '16 $'), ('Téléphones, ordinateurs, électronique', '18 $'), ('Pièces mécaniques et auto', '15 $'))}
<p>Ces prix comprennent la réception à Washington DC, le vol et le dédouanement standard au Cameroun.</p>
<p>Deux suppléments sont possibles : 15 $ pour une livraison à domicile ou au bureau, et 25 $ pour une autre ville que Douala ou Yaoundé.</p>
<h2>Exemple 1 : 3 kg de vêtements, retrait à Douala</h2>
<p>3 kg × 15 $ = <strong>45 $</strong>, soit environ 27 900 FCFA. Vous retirez le colis en agence, donc il n’y a pas de supplément.</p>
<h2>Exemple 2 : un ordinateur de 3 kg, livré à domicile à Yaoundé</h2>
<p>3 kg × 18 $ = 54 $. La livraison à domicile ajoute 15 $. Total : <strong>69 $</strong>, soit environ 42 780 FCFA.</p>
<h2>Exemple 3 : 10 kg de cosmétiques pour une boutique de Bafoussam</h2>
<p>10 kg × 16 $ = 160 $. L’envoi vers une autre ville ajoute 25 $. Total : <strong>185 $</strong>, soit environ 114 700 FCFA.</p>
<h2>Et si GSV achète pour vous ?</h2>
<p>Pour un achat assisté, ajoutez 7 % du prix de l’article. Pour un article à 200 $, la commission est de 14 $. Le transport se calcule ensuite au kilo, comme dans les exemples.</p>
<h2>Trois façons de payer moins</h2>
<ul><li><strong>Regroupez vos commandes.</strong> {lk('Un seul carton', RG)} évite de payer plusieurs livraisons.</li><li><strong>Retirez en agence</strong> si vous habitez Douala ou Yaoundé.</li><li><strong>Regardez le poids avant d’acheter.</strong> Deux articles semblables peuvent peser très différemment.</li></ul>
<h2>Obtenez votre prix</h2>
<p>{lk('Le calculateur', '/#calculateur')} donne une estimation en quelques secondes. Les montants en FCFA sont indicatifs, au taux de 620 FCFA pour 1 $. Pour un prix confirmé, {lk('demandez un devis', CO + '#contact')}.</p>''')),
 dict(slug='envoyer-telephone-ordinateur-cameroun', titre='Téléphone ou ordinateur : bien préparer son envoi des USA au Cameroun', image='entrepot', seo='Envoyer un téléphone ou un ordinateur des USA au Cameroun | GSV', desc='Téléphone débloqué, chargeur, batterie, emballage, facture : les vérifications à faire avant d’envoyer un appareil des USA au Cameroun.', html=art(f'''
<p>Un téléphone ou un ordinateur coûte cher, et une erreur se corrige mal une fois l’appareil arrivé. Voici les points à vérifier, dans l’ordre.</p>
<h2>Avant d’acheter</h2>
<h3>Prenez un téléphone débloqué</h3>
<p>Aux États-Unis, beaucoup de téléphones sont vendus avec un opérateur. Ils peuvent refuser une carte SIM camerounaise. Cherchez le mot « Unlocked » dans le titre et dans la description.</p>
<h3>Vérifiez la carte SIM</h3>
<p>Certains modèles vendus aux États-Unis n’ont pas de tiroir pour la carte SIM et n’utilisent que l’eSIM. C’est le cas des iPhone américains depuis l’iPhone 14. Demandez à votre opérateur au Cameroun s’il propose l’eSIM.</p>
<h3>Lisez le chargeur</h3>
<p>La plupart des chargeurs de téléphone et d’ordinateur acceptent de 100 à 240 volts. C’est écrit dessus en petit. Il vous faudra seulement un adaptateur de prise.</p>
<h3>Pensez au clavier</h3>
<p>Un ordinateur acheté aux États-Unis a presque toujours un clavier QWERTY.</p>
<h2>Avant l’envoi</h2>
<ul><li>Éteignez complètement l’appareil.</li><li>Laissez la batterie à l’intérieur.</li><li>Gardez la boîte d’origine et la facture.</li><li>Notez le numéro IMEI du téléphone, en composant *#06#, ou le numéro de série de l’ordinateur.</li><li>Pour un appareil déjà utilisé, sauvegardez vos données et demandez-nous avant l’envoi.</li></ul>
<h2>Les batteries</h2>
<p>Une batterie placée dans un appareil neuf voyage normalement. Une batterie vendue seule ou une batterie externe suit des règles plus strictes : demandez-nous avant d’acheter. Une batterie gonflée ou abîmée est toujours refusée.</p>
<h2>Ce que nous faisons à Washington</h2>
<p>Nous vérifions le colis, nous protégeons l’appareil sous bulle et nous notons son numéro IMEI ou son numéro de série. Vous pouvez demander des photos avant le départ.</p>
<h2>Le prix</h2>
<p>L’électronique coûte 18 $ le kilo, dédouanement standard compris. {lk('Voir tous les tarifs', FR + '#prix')} ou {lk('demander un devis', CO + '#contact')}.</p>''')),
]

import re as _r
def _esp(t): return _r.sub(r' (?=[?!:;»%$](?:\W|$)|kg\b|FCFA\b)', '\u00a0', _r.sub(r'(?<=«) ', '\u00a0', t))
def _html(t): return ''.join(x if x.startswith('<') else _r.sub(r'(?<=\d) (?=\d{3})', '\u00a0', _esp(x)) for x in _r.split(r'(<!--.*?-->|<[^>]+>)', t, flags=_r.S))
for _a in ART: _a['html'] = _html(_a['html']); _a['titre'] = _esp(_a['titre'])
