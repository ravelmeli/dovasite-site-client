"""Version longue des articles : textes ajoutés, photos et appels à l'action. Écrit final/<id>.html"""
import json,os,re,sys
from urllib.parse import quote
A=os.path.dirname(os.path.abspath(__file__))+'/';U='https://prolitcam.com/wp-content/uploads/2026/12/'
wa=lambda m:'https://wa.me/237691464874?text='+quote(m)
def img(n,alt,w=1200,h=628):return f'<img src="{U}{n}.webp" alt="{alt}" width="{w}" height="{h}" loading="lazy" />'
def fig(n,alt,cap):return f'<figure class="pl-fig">{img(n,alt)}<figcaption>{cap}</figcaption></figure>'
def duo(a,b,cap):return f'<figure class="pl-fig pl-duo">{img(*a,800,600)}{img(*b,800,600)}<figcaption>{cap}</figcaption></figure>'
def mini(t,m):return f'<div class="pl-appel pl-petit"><strong>{t}</strong> <a href="{wa(m)}">Écrire au 691 46 48 74</a></div>'
def appel(t,p,m):return f'<div class="pl-appel"><h2>{t}</h2><p>{p}</p><p class="pl-num"><a href="tel:+237691464874">691 46 48 74</a></p><p class="pl-bts"><a href="{wa(m)}">Demander un conseil</a> <a href="{wa("Bonjour Prolitcam, je souhaite acheter un produit : ")}">Acheter un produit</a></p></div>'
def lire(i):return open(f'{A}{i}.html').read().strip()
def av(t,titre,bloc):
    assert t.count(titre)==1,titre;return t.replace(titre,'\n'+bloc+'\n'+titre)
def fin(t,bloc):
    k=t.rindex('\n\n<strong>');return t[:k]+'\n\n'+bloc
O={}
t=lire(7985)
t=av(t,'<h2>2. Choisir de bons poussins</h2>','''Pensez aussi à l'orientation. Un bâtiment allongé d'est en ouest limite l'entrée du soleil, et des ouvertures grillagées sur les longs côtés laissent circuler l'air. Prévoyez des bâches ou des rideaux que vous pouvez monter et descendre selon la météo.''')
t=av(t,'<h2>3. Réussir les deux premières semaines</h2>','''Le jour de la livraison, faites voyager les poussins aux heures fraîches et installez-les sans attendre. Donnez-leur d'abord de l'eau propre, puis l'aliment. Trempez délicatement le bec de quelques poussins dans l'abreuvoir : les autres suivront.''')
t=av(t,'<h2>4. Donner le bon aliment au bon moment</h2>',fig('blog-poussins-sous-lampe','Jeunes oiseaux sous une lampe chauffante, avec un abreuvoir','Au démarrage, la chaleur, l\'eau et l\'aliment doivent être tout proches les uns des autres.')+'''
Contrôlez aussi le jabot, la petite poche située à la base du cou. Quelques heures après l'arrivée, il doit être souple et bien rempli chez presque tous les poussins. S'il est vide, vérifiez la température et l'accès à l'eau et à l'aliment.
'''+mini('Besoin de poussins ou d\'un aliment de démarrage ?','Bonjour Prolitcam, je cherche des poussins ou un aliment de démarrage.'))
t=av(t,'<h2>5. Respecter l\'espace et aérer</h2>',duo(('blog-abreuvoir','Abreuvoir automatique à cloche pour volailles'),('blog-mangeoire','Mangeoire à trémie pour volailles'),'Un abreuvoir à cloche et une mangeoire à trémie, réglés à la hauteur du dos des poulets.')+'''
Relevez le matériel au fur et à mesure que les poulets grandissent et nettoyez les abreuvoirs tous les jours. Pesez aussi une dizaine de sujets chaque semaine : si le poids n'avance plus, cherchez vite la cause.

Stockez l'aliment sur des palettes, dans un local sec et fermé. Un aliment humide ou moisi peut rendre toute la bande malade : ne l'utilisez jamais.''')
t=av(t,'<h2>7. Préparer la vente dès le premier jour</h2>','''<h2>Les erreurs les plus fréquentes</h2>
<ul>
<li>recevoir les poussins dans un bâtiment encore froid ;</li>
<li>mettre trop de poulets pour «&nbsp;rentabiliser&nbsp;» la surface ;</li>
<li>manquer d'argent pour l'aliment avant la fin du cycle ;</li>
<li>attendre plusieurs jours avant d'appeler un vétérinaire ;</li>
<li>enchaîner deux bandes sans vrai nettoyage.</li>
</ul>
Gardez cette liste affichée dans le bâtiment et relisez-la avant chaque nouvelle bande.''')
O[7985]=fin(t,appel('Vous préparez votre première bande ?','Prolitcam vous conseille sur les poussins, l\'aliment et le matériel, à Bafoussam et à distance.','Bonjour Prolitcam, je prépare un élevage de poulets de chair et je souhaite un conseil.'))
t=lire(7995)
t=av(t,'<h2>La poule pondeuse : un revenu régulier</h2>','''Cet élevage demande surtout de la rigueur pendant les deux premières semaines. Il convient à une personne présente sur place, qui a déjà repéré ses acheteurs et peut financer l'aliment jusqu'à la vente.''')
t=av(t,'<h2>Le porc : une forte valeur, un risque à maîtriser</h2>',fig('blog-oeufs','Œufs frais dans un panier','Avec les pondeuses, la vente des œufs apporte des rentrées d\'argent régulières.')+'''
Pensez aussi à la suite : la ponte baisse avec l'âge, et les poules sont ensuite vendues pour la viande. Prévoyez dès le départ leur remplacement pour ne pas perdre vos clients. Les œufs sont fragiles : des <a href="https://prolitcam.com/products/alveole/">alvéoles adaptées</a> limitent la casse pendant le transport.

Vendez les œufs le plus frais possible, et rangez-les à l'ombre, dans un endroit frais et propre.''')
t=av(t,'<h2>Le lapin : un bon début avec peu d\'espace</h2>',fig('blog-porcs','Porcs dans des loges d\'élevage','Des loges propres et séparées facilitent le suivi et limitent les maladies.')+'''
Le porc mange beaucoup, et l'argent reste immobilisé plusieurs mois. Certains éleveurs commencent par acheter des porcelets sevrés pour les engraisser. C'est plus simple que de gérer tout de suite des truies, des mises bas et des porcelets.''')
t=av(t,'<h2>Comment calculer votre rentabilité</h2>',fig('blog-lapin-litiere','Lapin gris sur une litière de paille','Le lapin demande peu d\'espace, mais un logement sec et bien aéré.')+'''
Les fourrages complètent l'aliment et aident à contenir les dépenses, à condition d'être propres et sans moisissure. Séparez les mâles des femelles et notez chaque saillie pour prévoir les naissances.
'''+mini('Vous voulez comparer avec vos propres chiffres ?','Bonjour Prolitcam, je souhaite un conseil pour comparer plusieurs élevages.'))
t=av(t,'<h2>Quel élevage choisir selon votre situation ?</h2>',fig('blog-calcul','Personne qui fait ses comptes avec un carnet et une calculatrice','Un carnet et une calculatrice suffisent pour suivre votre coût de revient.')+'''
<h2>Trois moyens d'améliorer votre marge</h2>
<ul>
<li><strong>Réduire le gaspillage d'aliment :</strong> réglez la hauteur des mangeoires et ne les remplissez pas à ras bord.</li>
<li><strong>Réduire les pertes :</strong> hygiène, vaccination et surveillance quotidienne coûtent moins cher qu'une épidémie.</li>
<li><strong>Vendre mieux :</strong> prenez des commandes à l'avance et variez vos clients, entre ménages, restaurants et revendeurs.</li>
</ul>
Avant de vous décider, visitez aussi deux ou trois élevages de votre région. Demandez ce qui a été difficile la première année, quelles pertes ont été subies et comment les ventes se passent vraiment. Une matinée sur place vous apprendra souvent plus que beaucoup de vidéos.''')
O[7995]=fin(t,appel('Vous hésitez encore ?','Parlez-nous de votre budget, de votre terrain et de votre ville : nous vous aiderons à choisir votre élevage et vos produits.','Bonjour Prolitcam, je souhaite un conseil pour choisir mon élevage.'))
t=lire(7991)
t=av(t,'<h2>2. Étudier le marché près de chez vous</h2>','''Écrivez ensuite votre objectif en une phrase, avec un nombre et une date. Par exemple : «&nbsp;Vendre ma première bande de 100 poulets avant la fin du trimestre.&nbsp;» Un objectif précis vous aide à décider ce qui est utile et ce qui peut attendre.
'''+fig('blog-carnet','Main qui écrit dans un carnet','Mettre son projet par écrit aide à repérer ce qui manque avant d\'investir.'))
t=av(t,'<h2>3. Choisir le bon terrain</h2>','''Posez toujours les mêmes questions à chaque acheteur :
<ul>
<li>Quelle quantité achetez-vous, et à quelle fréquence ?</li>
<li>Quel poids ou quelle taille préférez-vous ?</li>
<li>Préférez-vous l'animal vivant ou préparé ?</li>
<li>Payez-vous à la livraison ou plus tard ?</li>
</ul>
Ces réponses vous diront combien d'animaux élever, et à quel moment les vendre.''')
t=av(t,'<h2>4. Se renseigner sur les démarches</h2>','''Visitez le site pendant la saison des pluies si possible : vous verrez tout de suite si l'eau stagne ou si la route devient impraticable. Gardez aussi de la place pour agrandir plus tard.''')
t=av(t,'<h2>6. Installer le bâtiment et le matériel</h2>',fig('blog-budget','Carnet, crayon et calculatrice sur un bureau','Séparez l\'investissement de départ et l\'argent nécessaire à chaque cycle.')+'''
Demandez au moins deux devis pour les postes importants, et relevez vous-même les prix de l'aliment et des animaux. Faites ensuite le calcul avec un scénario prudent : moins d'animaux vendus, et un prix de vente un peu plus bas que prévu. Si le projet tient encore, vous partez sur une base solide.
'''+mini('Besoin d\'un devis pour votre matériel ?','Bonjour Prolitcam, je souhaite un devis pour du matériel d\'élevage.'))
t=av(t,'<h2>7. Sécuriser l\'aliment et la santé</h2>',duo(('blog-grillage','Rouleaux de grillage pour poulailler et clôture'),('blog-caisse','Caisse de transport pour volailles'),'Grillage et caisses de transport : deux achats à prévoir dès le départ.')+'''
Prévoyez aussi un magasin fermé et sec pour l'aliment, un point d'eau proche et un accès facile pour les livraisons. Séparez l'entrée des animaux et la sortie du fumier : ce simple circuit limite les contaminations.''')
t=av(t,'<h2>8. Démarrer petit et tout noter</h2>','''Quelques règles protègent toute la ferme : limitez les visites, changez de chaussures avant d'entrer, nettoyez le matériel et ne mélangez pas des animaux d'âges différents. Au moindre signe anormal, isolez l'animal et appelez le vétérinaire.''')
t=av(t,'<h2>Conclusion</h2>',fig('blog-nourrir-poules','Une main donne des grains à une poule','Un petit effectif permet d\'apprendre à observer ses animaux chaque jour.')+'''
Attendez au moins deux cycles réussis avant d'augmenter l'effectif. Agrandir trop vite est une cause fréquente d'échec : les dépenses montent tout de suite, alors que l'expérience et les clients viennent plus lentement.
<h2>La liste à vérifier avant de démarrer</h2>
<ul>
<li>Des acheteurs identifiés</li>
<li>Un terrain sec, avec de l'eau et un accord écrit</li>
<li>Des démarches vérifiées auprès du MINEPIA</li>
<li>L'argent de l'aliment mis de côté jusqu'à la vente</li>
<li>Un fournisseur et un vétérinaire choisis</li>
<li>Un cahier de suivi prêt</li>
</ul>
S'il manque un seul de ces points, prenez le temps de le régler. Quelques semaines de retard coûtent moins cher qu'une première bande perdue.''')
O[7991]=fin(t,appel('Vous avez un projet d\'élevage ?','Prolitcam vous accompagne pour l\'étude, l\'installation, l\'aliment, le matériel et le suivi.','Bonjour Prolitcam, j\'ai un projet d\'élevage et je souhaite un conseil.'))
sys.path.insert(0,A+'../elementor');from article import corrige
t=corrige(json.load(open(sys.argv[1]+'/artv.json'))['c'])
t=av(t,'<h2>3. Donner une alimentation équilibrée</h2>',fig('blog-lapin-cage','Lapin blanc dans une cage','Une cage propre, sèche et bien aérée protège la santé des lapins.'))
t=av(t,'<h2>4. Maîtriser la reproduction</h2>',fig('blog-lapins-fourrage','Lapins qui mangent du fourrage vert','Les fourrages doivent être propres et introduits progressivement.')+'\n'+mini('Besoin d\'un aliment pour vos lapins ?','Bonjour Prolitcam, je cherche un aliment pour lapins.'))
t=av(t,'<h2>Conclusion</h2>','''<h2>8. Préparer la vente avant d'agrandir</h2>
La viande de lapin n'est pas consommée partout. Avant d'augmenter le nombre de femelles, cherchez vos clients : ménages, restaurants, hôtels, revendeurs et autres éleveurs à la recherche de reproducteurs. Proposez une première livraison, demandez leur avis, puis prenez des commandes régulières. Vous saurez ainsi combien de lapins produire, et à quel moment les vendre.

Calculez aussi votre coût de revient : additionnez l'aliment, les soins, le matériel et le transport, puis divisez par le nombre de lapins vendus. C'est la base pour fixer un prix juste et savoir si l'élevage gagne vraiment de l'argent.''')
O[8001]=fin(t,appel('Besoin d\'un accompagnement pour vos lapins ?','Contactez Prolitcam pour des conseils, des aliments adaptés et du matériel d\'élevage.','Bonjour Prolitcam, je souhaite un conseil pour mon élevage de lapins.'))
os.makedirs(A+'final',exist_ok=True)
for i,c in O.items():open(f'{A}final/{i}.html','w').write(c);print(i,len(re.sub('<[^>]+>',' ',c).split()),'mots',c.count('<img'),'images')
