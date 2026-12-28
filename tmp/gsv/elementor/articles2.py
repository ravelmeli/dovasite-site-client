"""Article Cameroun -> USA (brouillon). Usage : python3 articles2.py sortie.json"""
import json, sys, re
S = open('articles.py', encoding='utf-8').read(); exec(S[:S.index('ART = [')]); exec(S[S.index('import re as _r'):S.index('for _a in ART')])
B = 'https://gsvbs.com'; U = B + '/envoi-colis-cameroun-usa/'
lk = lambda t, u: f'<a href="{u}">{t}</a>'
ext = lambda t, u: f'<a href="{u}" target="_blank" rel="noopener">{t}</a>'
A = dict(slug='envoyer-colis-cameroun-etats-unis', titre='Comment envoyer un colis du Cameroun aux États-Unis', image='hero', seo='Comment envoyer un colis du Cameroun aux États-Unis | GSV', desc='Produits acceptés, aliments, liste du contenu, douane américaine et prix : comment préparer un colis du Cameroun pour vos proches ou clients aux USA.', html=art(f'''
<p>Des pagnes pour une cousine à Houston, des livres pour un étudiant, des articles pour un client à Washington : envoyer un colis du Cameroun aux États-Unis est possible. Le plus important se passe avant le départ. Voici comment préparer votre colis pour qu’il passe la douane sans mauvaise surprise.</p>
<h2>1. Vérifiez que chaque article peut entrer aux États-Unis</h2>
<p>La douane américaine contrôle surtout ce qui vient d’un animal ou d’une plante. Ce tableau vous donne une première idée.</p>
{tab(('Voyage normalement', 'À vérifier avant', 'Refusé'), ('Vêtements, pagnes et tissus neufs', 'Épices, café, arachides et autres aliments secs', 'Viande de brousse, même séchée ou fumée'), ('Chaussures et accessoires', 'Poisson fumé et crevettes séchées', 'Viande et bouillons contenant de la viande'), ('Livres, photos et documents', 'Savons, beurre de karité et cosmétiques', 'Fruits et légumes frais, terre'), ('Bijoux fantaisie', 'Bois sculpté, paniers, cuir et masques', 'Ivoire et peaux d’animaux protégés'))}
<p>{lk('La liste complète', U + '#produits')} se trouve sur notre page d’envoi vers les États-Unis. En cas de doute, envoyez-nous une photo avant d’emballer.</p>
<h2>2. Faites attention à la nourriture</h2>
<p>Chaque produit a sa règle. Voici les plus importantes.</p>
<ul><li><strong>La viande.</strong> Ne mettez ni viande de brousse, ni viande séchée, ni bouillon à base de viande. {ext('La douane américaine saisit la viande de brousse', 'https://cbp.gov/newsroom/local-media-release/minnesota-cbp-stops-deadly-introduction-bushmeat-us')}.</li><li><strong>Le café, les épices et les arachides.</strong> Le café torréfié, la plupart des épices sèches et les arachides grillées {ext('sont en général admis', 'https://www.aphis.usda.gov/traveling-with-ag-products/coffee-tea-honey-nuts-spices')}. Un inspecteur peut toujours les contrôler.</li><li><strong>Les graines et les plantes.</strong> Il faut un certificat phytosanitaire, et parfois un permis.</li></ul>
<p>La plupart des aliments doivent aussi {ext('être annoncés à l’administration américaine', 'https://www.fda.gov/industry/fda-import-process/Prior-Notice-imported-foods')} avant l’arrivée du colis. Dites-nous donc tout ce que vous mettez dans le carton, même un petit paquet d’épices.</p>
<h2>3. Écrivez une liste précise</h2>
<p>Notez chaque article, sa quantité et sa vraie valeur. Une description vague retarde le colis.</p>
{tab(('À éviter', 'À écrire'), ('Vêtements', '2 robes en coton neuves, 40 $'), ('Cadeaux', '1 collier fantaisie, 15 $'), ('Nourriture', '500 g de café torréfié, 10 $'))}
<p>N’indiquez jamais une valeur plus basse pour payer moins. Le colis peut être bloqué.</p>
<h2>4. Emballez pour un long trajet</h2>
<ul><li>Choisissez un carton solide et neuf.</li><li>Protégez les objets fragiles un par un.</li><li>Mettez les poudres et les épices dans des sachets bien fermés.</li><li>Gardez les factures si vous en avez.</li><li>Laissez le carton ouvert : nous vérifions le contenu avec vous.</li></ul>
<h2>5. Déposez le colis à Douala</h2>
<p>Écrivez-nous sur WhatsApp avant de venir. Donnez-nous le contenu, le poids approximatif et la ville d’arrivée. Il nous faut aussi le nom complet, l’adresse avec le code postal et le numéro de téléphone de la personne qui reçoit.</p>
<h2>Qui paie la douane américaine ?</h2>
<p>Depuis août 2025, les colis de 800 $ ou moins {ext('ne profitent plus de l’ancienne dispense', 'https://www.federalregister.gov/documents/2026/06/24/2026-12670/indefinite-suspension-of-the-de-minimis-exemption-for-merchandise-arriving-through-all-modes-other')} : même un petit envoi passe par une déclaration en douane. Avec GSV, les droits de douane américains sont compris dans le prix. Votre proche n’a rien à payer à la réception.</p>
<h2>Vous envoyez pour vendre ?</h2>
<p>Un envoi commercial demande une facture. Selon le produit, il faut aussi d’autres documents, par exemple pour les aliments et les cosmétiques. Parlez-nous de votre projet avant d’acheter la marchandise.</p>
<h2>Combien ça coûte ?</h2>
<p>Le prix dépend du contenu, du poids et de la ville d’arrivée. Nous vous le donnons avant le départ, avec le délai. {lk('Demandez votre prix', U + '#demande')} en quelques lignes.</p>
<p>Les règles américaines changent souvent. Cet article a été vérifié en décembre 2026 et ne remplace pas la réponse de la douane pour un produit précis.</p>'''))
A['html'] = _html(A['html']); A['titre'] = _esp(A['titre'])
json.dump(dict(modeles=[], css='', articles=[A]), open(sys.argv[1], 'w', encoding='utf-8'), ensure_ascii=False); print(len(re.sub('<[^>]+>', ' ', A['html']).split()), 'mots', len(A['seo']), len(A['desc']))
