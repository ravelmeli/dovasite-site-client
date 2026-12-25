"""Pages légales de Prolitcam en français. Remplir infos.json, puis relancer : python3 pages.py <dossier>.
Bases : loi n° 2010/021 du 21/12/2010 (commerce électronique, art. 5 à 7, 11, 12, 15, 20 à 22, 25) ; loi n° 2024/017 du 23/12/2024 (données personnelles)."""
import json,sys,re
I=json.load(open('infos.json'))
N={'RAISON':'raison sociale','CAPITAL':'capital social','SIEGE':'adresse complète du siège','RCCM':'numéro RCCM','NIU':'NIU','RESPONSABLE':'nom du responsable','HEBERGEUR':"adresse de l'hébergeur",'VALIDITE':'durée de validité des prix','PAIEMENT':'moyens de paiement acceptés','ACOMPTE':'acompte demandé ou non','ZONES':'villes ou régions livrées','FRAIS':'frais de livraison ou mode de calcul','DELAI':'délai habituel de livraison','GARANTIE':'garantie du matériel'}
TEL='<a href="tel:+237691464874">+237 691 46 48 74</a>';WA='<a href="https://wa.me/237691464874">WhatsApp au 691 46 48 74</a>';ML='<a href="mailto:contact@prolitcam.com">contact@prolitcam.com</a>'
L=lambda s,t:f'<a href="https://prolitcam.com/{s}/">{t}</a>'
CONF=L('politique-de-confidentialite','politique de confidentialité');CGV=L('conditions-generales-de-vente','conditions générales de vente');RET=L('politique-de-retour','politique de retour');EXP=L('politique-dexpedition','politique de livraison');PAY=L('conditions-generales-de-facturation','conditions de paiement et de facturation')
P={}
P['mentions-legales']=('Mentions légales',None,f"""
Cette page indique qui édite et héberge le site prolitcam.com.
# Éditeur du site
- Raison sociale : {{RAISON}}
- Capital social : {{CAPITAL}}
- Siège : {{SIEGE}}
- RCCM : {{RCCM}}
- NIU : {{NIU}}
- Responsable de la publication : {{RESPONSABLE}}
- Téléphone et WhatsApp : {TEL}
- E-mail : {ML}
# Point de vente
Carrefour Printemps, Marché B, Bafoussam, Cameroun. Ouvert du lundi au samedi, de 8 h à 18 h.
# Hébergement
Le site est hébergé par o2switch, en France. Adresse : {{HEBERGEUR}}
# Création du site
Site créé par RAVKEN LLC.
# Contenus du site
Les textes, le logo et les photos du site ne peuvent pas être repris sans notre accord écrit. Certaines photos proviennent de banques d'images libres de droits. Les marques citées appartiennent à leurs propriétaires.
Les conseils publiés sur le blog sont donnés à titre d'information. Ils ne remplacent pas l'avis d'un vétérinaire.
# Données personnelles
L'utilisation de vos données est expliquée dans notre {CONF}.
# Nous signaler une erreur
Si une information du site vous semble inexacte, écrivez-nous à {ML}. Nous la vérifierons.""")
P['conditions-generales-de-vente']=('Conditions générales de vente',7247,f"""
Ces conditions s'appliquent aux ventes de {{RAISON}} conclues à partir du site prolitcam.com ou sur WhatsApp. Elles sont proposées en français.
# 1. Le vendeur
{{RAISON}}, siège : {{SIEGE}}, RCCM : {{RCCM}}, NIU : {{NIU}}. Téléphone et WhatsApp : {TEL}. E-mail : {ML}.
# 2. Les produits
Nous vendons des matières premières pour l'alimentation animale, du matériel d'élevage, des poussins et d'autres produits pour les éleveurs. Les caractéristiques principales figurent sur chaque fiche. Les photos aident à reconnaître le produit, mais l'emballage peut varier.
Les produits sont proposés dans la limite des stocks. Nous confirmons la disponibilité avant toute commande.
# 3. Les prix
Les prix sont donnés sur demande, en francs CFA. Avant votre accord, nous vous indiquons par écrit le prix des produits, les taxes éventuelles, les frais de livraison et le total à payer.
Durée de validité du prix annoncé : {{VALIDITE}}
# 4. La commande, étape par étape
- Vous choisissez un produit sur le site et vous nous écrivez sur WhatsApp.
- Vous précisez la quantité, votre ville et le mode de réception souhaité.
- Nous vous envoyons un récapitulatif : produits, quantités, prix total, frais et délai de livraison.
- Vous vérifiez ce récapitulatif et vous nous demandez de le corriger si besoin.
- Vous confirmez votre accord par écrit. La vente est alors conclue et nous accusons réception de votre commande.
Envoyer un premier message ou demander un prix ne vous engage pas à acheter. Vous pouvez conserver nos échanges et ces conditions. Sur demande, nous vous remettons un document reprenant les informations de la vente dans les dix jours.
# 5. Le paiement
Les moyens de paiement et les règles de facturation sont détaillés dans nos {PAY}.
# 6. La livraison ou le retrait
Vous pouvez retirer votre commande sur place ou demander une livraison selon votre localisation. Les détails figurent dans notre {EXP}. Si nous ne respectons pas nos engagements, hors cas de force majeure, le contrat est résilié et les sommes payées vous sont remboursées, sans préjudice de dommages et intérêts.
# 7. Changer d'avis et retourner un produit
Le consommateur dispose de quinze jours pour se rétracter, à compter du lendemain de la réception des marchandises. Les exceptions, notamment pour les animaux vivants et les produits périssables, sont expliquées dans notre {RET}.
# 8. Garantie et service après-vente
Garantie commerciale du matériel : {{GARANTIE}}
Cette garantie s'ajoute aux droits que la loi vous donne en cas de défaut ou de produit non conforme. Pour toute question après la vente, contactez-nous sur {WA}.
# 9. Utilisation des produits
Respectez les doses, les conditions de stockage et les consignes du fabricant. Les résultats d'un élevage dépendent aussi de l'hygiène, du climat, de la conduite de l'élevage et de la santé des animaux. Nous ne pouvons donc pas garantir un rendement précis.
# 10. Données personnelles
Vos données sont utilisées selon notre {CONF}.
# 11. Réclamations et litiges
Écrivez-nous d'abord : nous chercherons une solution amiable. À défaut d'accord, le litige relève du droit camerounais et des tribunaux compétents.
# 12. Modification de ces conditions
Nous pouvons mettre ces conditions à jour. La version applicable à votre achat est celle en ligne au moment de votre commande.""")
P['politique-de-confidentialite']=('Politique de confidentialité',3,f"""
Cette page explique quelles données {{RAISON}} utilise lorsque vous visitez prolitcam.com ou nous contactez, et comment exercer vos droits.
# Qui est responsable de vos données ?
{{RAISON}}, siège : {{SIEGE}}. Pour toute question : {ML} ou {TEL}.
# Quelles données utilisons-nous ?
- **Vos messages WhatsApp :** votre numéro, votre nom WhatsApp et ce que vous nous écrivez.
- **Le formulaire de contact :** votre nom, votre ville et votre besoin servent à préparer un message WhatsApp. Le site ne les enregistre pas.
- **Votre commande :** nom, téléphone, produits, adresse de livraison et suivi du paiement.
- **Votre compte client, si vous en créez un :** votre e-mail, votre mot de passe sous forme chiffrée et les informations que vous ajoutez.
- **Vos commentaires et avis :** le nom et l'e-mail indiqués, votre texte et votre adresse IP.
- **La sécurité du site :** adresse IP, navigateur, pages visitées et tentatives de connexion.
# Pourquoi les utilisons-nous ?
Nous les utilisons pour répondre à vos demandes, préparer et livrer vos commandes, tenir notre comptabilité, publier les avis et protéger le site. Nous ne vendons pas vos données.
Nous ne vous envoyons de publicité par message ou par e-mail que si vous l'avez accepté. Vous pouvez arrêter ces envois à tout moment en nous écrivant.
# Qui peut y avoir accès ?
- Les personnes de notre équipe qui traitent votre demande.
- Le transporteur, pour les seules informations utiles à la livraison.
- L'hébergeur o2switch et le prestataire qui entretient le site.
- WhatsApp, lorsque vous choisissez d'écrire par cette application.
- Google, pour la carte et les polices de caractères, et Gravatar, pour l'image associée aux commentaires.
- Les autorités, lorsque la loi l'exige.
Certains de ces services traitent des données hors du Cameroun. Le site est notamment hébergé en France.
# Combien de temps les gardons-nous ?
Nous gardons vos échanges le temps de traiter votre demande et d'assurer le suivi. Les documents de vente sont conservés pendant la durée exigée par la loi. Les comptes, commentaires et avis restent enregistrés jusqu'à leur suppression.
# Les cookies
Le site utilise des cookies nécessaires au panier, à la connexion et à la sécurité. Si vous laissez un commentaire, un cookie peut retenir votre nom et votre e-mail, si vous l'acceptez. La carte Google peut aussi déposer ses propres cookies. Nous n'utilisons pas d'outil de publicité ciblée.
Vous pouvez supprimer ou bloquer les cookies dans les réglages de votre navigateur. Le panier et le compte peuvent alors mal fonctionner.
# Vos droits
Vous pouvez nous demander de consulter, corriger ou supprimer vos données, ou vous opposer à leur utilisation, dans les conditions prévues par la loi n° 2024/017 du 23 décembre 2024. Écrivez-nous à {ML}. Nous pourrons vous demander de confirmer votre identité. Vous pouvez aussi vous adresser à l'autorité camerounaise chargée de la protection des données.
# Modification de cette page
Nous mettrons cette page à jour si nos pratiques changent.""")
P['politique-dexpedition']=('Politique de livraison',7240,f"""
Vous pouvez retirer vos produits à Bafoussam ou demander une livraison. Nous confirmons toujours le délai et les frais avant votre accord.
# Retrait sur place
Le retrait se fait au Carrefour Printemps, Marché B, à Bafoussam, du lundi au samedi, de 8 h à 18 h. Attendez notre confirmation avant de vous déplacer.
# Zones de livraison
Zones livrées : {{ZONES}}
Pour une autre ville, demandez-nous sur {WA} : nous vous dirons si une expédition est possible.
# Frais de livraison
{{FRAIS}}
Ils dépendent notamment du poids, du volume et de la distance. Vous connaissez le montant avant de confirmer la commande.
# Délais
Délai habituel : {{DELAI}}
Le délai précis figure dans le récapitulatif de votre commande. Nous vous prévenons au moins 24 heures avant la livraison prévue.
# À la réception
- Vérifiez le nombre de colis, l'état des emballages et les quantités.
- Pour les poussins, comptez-les et observez leur état en présence du livreur.
- En cas de problème, prenez des photos et écrivez-nous aussitôt sur {WA}.
# Retard ou absence de livraison
Contactez-nous dès que le délai annoncé est dépassé. Si nous ne respectons pas nos engagements, hors cas de force majeure, vous êtes remboursé des sommes payées, sans préjudice de dommages et intérêts.
# Retour
Les règles de retour et de remboursement sont dans notre {RET}.""")
P['politique-de-retour']=('Politique de retour et de remboursement',13,f"""
Vous avez changé d'avis, ou le produit reçu ne convient pas ? Voici comment faire.
# Vous changez d'avis
Si vous achetez en tant que consommateur, vous avez **quinze jours** pour vous rétracter, à compter du lendemain de la réception. Prévenez-nous par écrit avant la fin de ce délai.
Le produit ne doit pas avoir été altéré. Les frais de retour sont à votre charge.
# Produits qui ne peuvent pas être repris
La loi exclut notamment les produits qui ne peuvent pas être réexpédiés, ceux qui peuvent se détériorer ou se périmer, et ceux préparés selon votre demande. Cela concerne en particulier :
- les poussins et autres animaux vivants ;
- les œufs et autres produits frais ;
- les aliments et mélanges préparés spécialement pour vous.
Pour un sac d'aliment ou d'additif resté fermé, contactez-nous : nous vérifierons sa date et son état.
Ces exceptions ne s'appliquent pas si le produit présente un défaut.
# Produit abîmé, défectueux ou différent de votre commande
Écrivez-nous dès que possible, et au plus tard dans les quinze jours suivant la livraison, avec des photos. Vous pouvez rendre le produit s'il n'est pas conforme à la commande ou si le délai de livraison prévu n'a pas été respecté. Si vous le préférez, nous pouvons vous proposer un échange.
Pour les poussins, prévenez-nous le jour même : leur état peut changer très vite.
# Comment demander un retour
- Écrivez-nous sur {WA} ou à {ML}.
- Indiquez votre nom, la date de l'achat, le produit et la raison du retour.
- Attendez nos instructions avant de renvoyer ou de rapporter le produit.
# Remboursement
Nous vous remboursons les sommes dues dans les quinze jours suivant le retour du produit. Le moyen de remboursement est convenu avec vous.""")
P['conditions-generales-de-facturation']=('Conditions de paiement et de facturation',7244,f"""
Le site ne prend pas de paiement par carte bancaire. Votre commande est confirmée avec vous sur WhatsApp avant tout paiement.
# Moyens de paiement
{{PAIEMENT}}
# Quand payer ?
Acompte ou paiement complet à la commande : {{ACOMPTE}}
Le montant total et le moment du paiement sont indiqués dans le récapitulatif, avant votre accord.
# Évitez les fraudes
Payez uniquement après avoir reçu notre récapitulatif depuis le **691 46 48 74**. Vérifiez le nom du bénéficiaire avant de valider un transfert. Nous ne vous demanderons jamais votre code secret. Au moindre doute, appelez-nous au {TEL}.
# Facture
Une facture ou un reçu vous est remis pour votre achat. Si vous achetez pour une entreprise, envoyez-nous sa raison sociale, son adresse et son NIU avant l'établissement de la facture.
# Erreur de montant
Signalez-nous toute erreur dès que vous la constatez. Après vérification, nous corrigeons la facture ou nous vous remboursons le trop-perçu.
# Remboursement
Les conditions et les délais figurent dans notre {RET}.""")
def rend(t):
    o=[];ul=[]
    def fin():
        if ul:o.append('<!-- wp:list --><ul class="wp-block-list">'+''.join(f'<!-- wp:list-item --><li>{x}</li><!-- /wp:list-item -->' for x in ul)+'</ul><!-- /wp:list -->');ul.clear()
    t=re.sub(r'\*\*(.+?)\*\*',r'<strong>\1</strong>',t);t=re.sub(r'\{(\w+)\}',lambda m:I[m[1]] or f'<mark class="pl-manque">[À compléter : {N[m[1]]}]</mark>',t)
    for l in t.strip().split('\n'):
        if l.startswith('- '):ul.append(l[2:]);continue
        fin();o.append(f'<!-- wp:heading --><h2 class="wp-block-heading">{l[2:]}</h2><!-- /wp:heading -->' if l.startswith('# ') else f'<!-- wp:paragraph --><p>{l}</p><!-- /wp:paragraph -->')
    fin();return '<!-- wp:group {"className":"pl-legal"} --><div class="wp-block-group pl-legal">'+'\n'.join(o)+'</div><!-- /wp:group -->'
R=[{'slug':s,'titre':t,'vers':v,'html':rend(x)} for s,(t,v,x) in P.items()]
if __name__=='__main__':
    json.dump(R,open(sys.argv[1]+'/legal.json','w'),ensure_ascii=False)
    for r in R:print(r['titre'],len(re.sub('<[^>]+>',' ',r['html']).split()),'mots,',r['html'].count('pl-manque'),'manques')
