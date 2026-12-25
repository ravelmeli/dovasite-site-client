"""Page « Création de site » refaite avec les blocs existants de dovasite.com (accueil 1845 et Services 1612).
Usage : python3 refaire_page.py blocs_en_ligne.json sortie.json"""
import json,sys,copy,re
V=json.load(open(sys.argv[1]));WA='https://wa.me/message/GH64JFKIIMWHK1';TA='https://dovasite.com/tarif-de-creation-de-site-internet/'
def walk(l):
    for e in l:
        yield e;yield from walk(e.get('elements') or [])
E={e['id']:e for d in V['d'].values() for e in walk(d)}
SECTIONS=['d77ada4','81c5dd5','0672b10','1705876e','d11b29f','dbfee2e','59935eba','1d1c153d','7984f037','1a64aab','6d0a8e6b']
TEXTES={
'adafcba':'Création de site internet<br>au Cameroun',
'27cc608':'Un site clair, rapide et facile à lire sur téléphone',
'8fd4ec1':'<p>Vos clients vous trouvent, comprennent ce que vous faites et vous contactent. Nous créons un site adapté à votre activité, et vous connaissez le prix avant de commencer.</p>',
'b2c16f5':'Quel site vous faut-il ?',
'16f7abb':'<p><strong>Site vitrine</strong> ou portfolio dès 119 000 FCFA, <strong>boutique en ligne</strong> dès 349 000 FCFA, site institutionnel dès 219 000 FCFA, application web sur devis. Choisissez un onglet pour voir ce qui vous correspond.</p>',
'e9dc3d2':'Nos offres<br>de création de site',
'14eba98':f'<p>Dans toutes les offres : affichage adapté au téléphone, bouton WhatsApp, certificat SSL, bases du référencement Google et support après la livraison.</p><p><a href="{TA}" style="color:#CEF043">Voir le détail des tarifs</a></p>',
'763f8235':'Exemples de sites',
'37671846':"<p>Chaque activité a ses besoins. Voici des exemples pour un cabinet d'avocat, un élevage, un restaurant, une agence immobilière et une boutique en ligne.</p>",
'785ec1b7':'De votre idée à votre site internet',
'1ee96bc':'<p>Prix, délai, nom de domaine, modifications : voici les réponses aux questions que nos clients posent avant de commencer.</p>'}
ICONES={'47a451f':('Dès 59 000 FCFA',"Le prix d'un site d'une page. Le devis est clair et sans engagement."),'9dd3e29':('Dès 7 jours',"Le délai pour un site simple, une fois vos textes et vos photos reçus."),'b70b316':("Domaine et hébergement inclus","Ils sont compris la première année, dès l'offre Vitrine.")}
STARTER=["Site d'une page","Jusqu'à 6 sections",'Bouton WhatsApp','1 adresse e-mail professionnelle','15 jours de support']
VITRINE=["Jusqu'à 5 pages",'Domaine et hébergement la première année','Rédaction des textes des principales pages','3 adresses e-mail professionnelles','1 mois de maintenance et support']
LISTES={'3cb07b6':VITRINE,'7b6339b':STARTER,'e51c929':["Jusqu'à 10 pages",'Domaine et hébergement la première année','Blog et demande de devis','Fiche Google Business','2 mois de maintenance et support'],'5657fa4':["Jusqu'à 30 produits au lancement",'Domaine et hébergement la première année','Panier, commandes et livraison','Gestion des stocks et des promotions','3 mois de maintenance et support']}
PRIX={'d540002':'PACK VITRINE','8c868d6':'119.000','ce4bea8':'PACK STARTER','e0a591e':'59.000','d0ab886':'<strong>Populaire</strong> · À partir de'}
FAQ=[('01. Combien coûte la création d’un site internet ?',"Nos offres commencent à 59 000 FCFA pour un site d'une page et à 119 000 FCFA pour un site vitrine. Le prix final dépend du nombre de pages et des fonctions dont vous avez besoin."),
('02. Combien de temps faut-il pour créer mon site ?',"Un site simple peut être prêt dès 7 jours. Le délai dépend du projet et de la rapidité avec laquelle nous recevons vos textes et vos photos."),
('03. Dois-je déjà avoir un nom de domaine et un hébergement ?',"Non. Ils sont inclus la première année dès l'offre Vitrine, et nous nous occupons de la configuration."),
('04. Puis-je modifier mon site après sa création ?',"Oui. Vous pourrez modifier vos textes, vos images et vos produits depuis votre espace d'administration. Nous pouvons aussi le faire pour vous."),
('05. Est-ce que mon site pourra apparaître sur Google ?',"Nous mettons en place les bases techniques qui aident Google à trouver votre site. Pour les recherches où il y a beaucoup de concurrence, nous proposons un travail de référencement en plus.")]
PACKS='\nselector{width:calc(100% - 40px)!important;max-width:1560px;margin:0 auto!important;justify-items:stretch!important}selector>.e-con{width:100%!important;max-width:100%!important}selector .elementor-widget-icon-list{padding:0 18px!important}@media(max-width:767px){selector{grid-template-columns:minmax(0,1fr)!important}}'
ANIM={'27cc608':'fadeInLeft','8fd4ec1':'fadeInRight','22f132d':'fadeInLeft','47a451f':'fadeInRight','9dd3e29':'fadeInRight','b70b316':'fadeInRight','adafcba':'fadeInUp'}
def page():
    S=[copy.deepcopy(E[i]) for i in SECTIONS];X={e['id']:e for e in walk(S)};fait=set()
    for i,t in {**TEXTES,**PRIX}.items():
        s=X[i]['settings'];k='editor' if X[i]['widgetType']=='text-editor' else 'title';s[k]=t;fait.add(i)
    X['adafcba']['settings'].update({'header_size':'h1','typography_font_size':{'unit':'px','size':72,'sizes':[]},'typography_font_size_mobile':{'unit':'px','size':42,'sizes':[]},'typography_line_height':{'unit':'em','size':1.1,'sizes':[]}})
    for i,(a,b) in ICONES.items():X[i]['settings'].update({'title_text':a,'description_text':b})
    for i,l in LISTES.items():
        m=X[i]['settings']['icon_list'];assert len(m)>=len(l);X[i]['settings']['icon_list']=[{**m[k],'text':t} for k,t in enumerate(l)]
    m=X['227afeb']['settings']['advanced_accordion'];X['227afeb']['settings']['advanced_accordion']=[{**m[k],'accordion_title':a,'accordion_content':f'<p>{b}</p>'} for k,(a,b) in enumerate(FAQ)]
    for k,(i,a) in enumerate(ANIM.items()):X[i]['settings'].update({'_animation':a,'_animation_delay':{'9dd3e29':150,'b70b316':300}.get(i,0)})
    b=copy.deepcopy(E['7e87e32c']);X['fb2bcc4']['elements'].append(b);b['settings'].pop('hover_parallax',None);b['settings']['flex_justify_content']='flex-start'
    g=X['dbfee2e']['elements'];g[0],g[1]=g[1],g[0]
    X['d11b29f']['settings']['_element_id']='offres'
    X['dbfee2e']['settings']['custom_css']+=PACKS
    for e in walk(S):
        if str(e['settings'].get('_element_id','') if isinstance(e['settings'],dict) else '').startswith('projet-'):e['settings']['_element_id']=''
    n=0
    for e in walk(S):n+=1;e['id']=f'dce5{n:03x}'
    return S,n
if __name__=='__main__':
    S,n=page();json.dump({'page':S},open(sys.argv[2],'w'),ensure_ascii=False);print(n,'éléments',len(json.dumps(S)))
