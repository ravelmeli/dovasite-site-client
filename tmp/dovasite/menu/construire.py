"""Construit le méga menu et la section Services (données Elementor). Usage : python3 construire.py sortie.json"""
import json,sys,os
ici=os.path.dirname(os.path.abspath(__file__))
B='https://dovasite.com';S=B+'/services/';WA='https://wa.me/message/GH64JFKIIMWHK1';T=B+'/tarif-de-creation-de-site-internet/'
n=[0]
def nid(p='dce'):n[0]+=1;return f'{p}{n[0]:04x}'
L=lambda u:{'url':u,'is_external':'on' if ('wa.me' in u or 'prolitcam.com' in u) else '','nofollow':'','custom_attributes':''}
def con(cl,kids,**s):return {'id':nid(),'elType':'container','isInner':True,'settings':{'content_width':'full','css_classes':cl,**s},'elements':kids}
def wid(t,s,cl=''):
    if cl:s['_css_classes']=cl
    return {'id':nid(),'elType':'widget','widgetType':t,'isInner':False,'settings':s,'elements':[]}
def titre(t,tag='h4',cl='dvm-t',**s):return wid('heading',{'title':t,'header_size':tag,**s},cl)
def liste(items,cl):
    r=[]
    for i in items:
        d={'_id':nid('dci')[-7:],'text':i[0],'link':L(i[1])}
        d['selected_icon']={'value':i[2],'library':'fa-solid'} if len(i)>2 else {'value':'','library':''}
        r.append(d)
    return wid('icon-list',{'icon_list':r},cl)
def cta():return con('dvm-cta',[titre('Un projet ?','div','dvm-ct'),wid('text-editor',{'editor':"<p>Décrivez-nous votre activité. Nous vous conseillons l'offre qui vous convient.</p>"}),wid('button',{'text':'Discuter sur WhatsApp','link':L(WA)})])
def avis(t,n,m):return con('dvm-avis',[wid('text-editor',{'editor':f'<p>« {t} »</p>'}),titre(f'{n} <span>{m}</span>','div','dvm-an')])
POP=' <em>Populaire</em>'
P=lambda t,p:f'{t} <b>{p}</b>'
IM=[(2286,'2026/09/Screenshot-2026-09-24-140346.png',"Site d'un cabinet d'avocat",B+'/#projet-avocat'),(2680,'2026/12/projet-prolitcam-elevage-bafoussam.webp','Site de Prolitcam','https://prolitcam.com/'),(2294,'2026/09/Screenshot-2026-09-24-141734.png','Site de restaurant',B+'/#projet-restaurant'),(2298,'2026/09/Screenshot-2026-09-24-142207.png','Site immobilier',B+'/#projet-immobilier'),(2302,'2026/09/Screenshot-2026-09-24-142528.png','Boutique en ligne',B+'/#projet-boutique')]
rail=con('dvm-rail',[wid('image',{'image':{'id':i,'url':f'{B}/wp-content/uploads/{u}','alt':a,'source':'library','size':''},'image_size':'medium_large','link_to':'custom','link':L(l)}) for i,u,a,l in IM])
CATS=[('Création de site',S+'#site-vitrine','fas fa-desktop'),('Refonte et maintenance',S+'#refonte','fas fa-sync-alt'),('SEO et Google',S+'#seo','fas fa-search'),('Réseaux sociaux et publicité',S+'#reseaux','fas fa-bullhorn'),('Logo, design et vidéo',S+'#design','fas fa-palette'),('Tarifs',T,'fas fa-tag')]
def pan(a,b):return con('dvm-pan',[con('dvm-col',a),con('dvm-col',b)])
PANS=[
 pan([titre('Votre site'),liste([(P("Site d'une page",'dès 59 000 FCFA'),T),(P('Site vitrine'+POP,'dès 119 000 FCFA'),S+'#site-vitrine'),(P('Site complet avec blog','dès 219 000 FCFA'),T),(P('Boutique en ligne','dès 349 000 FCFA'),S+'#boutique-en-ligne'),(P('Application web','Sur devis'),S+'#application-web')],'dvm-l'),titre('Selon votre activité','h4','dvm-t dvm-t2'),liste([(P('Portfolio','dès 119 000'),S+'#site-portfolio'),(P('Institution','dès 219 000'),S+'#site-institutionnel'),(P('Page de vente','dès 59 000'),T)],'dvm-tags')],
     [titre('Nos réalisations'),liste([('Avocat',B+'/#projet-avocat'),('Restaurant',B+'/#projet-restaurant'),('Immobilier',B+'/#projet-immobilier'),('Commerce',B+'/#projet-boutique'),('Élevage','https://prolitcam.com/')],'dvm-tags'),con('dvm-def',[rail])]),
 pan([titre('Services'),liste([('Refonte de site',S+'#refonte'),('Maintenance',S+'#maintenance'),('Sécurité',S+'#securite'),('Domaine, hébergement et e-mails',S+'#hebergement')],'dvm-l'),titre('À ajouter à votre site','h4','dvm-t dvm-t2'),liste([('Paiement en ligne',S+'#options'),('Plusieurs langues',S+'#options'),('Avis clients',S+'#options')],'dvm-tags')],[titre('Un client en parle'),avis('Dovasite a vraiment amélioré notre présence en ligne grâce à un site professionnel, moderne et parfaitement adapté à notre activité.','Eric Masofe','Avocat')]),
 pan([titre('Services'),liste([('Référencement SEO',S+'#seo'),('Fiche Google Business',S+'#google-business'),("Rédaction d'articles",S+'#redaction')],'dvm-l')],
     [titre('Conseils'),liste([('Comment apparaître sur Google avec une entreprise locale ?',B+'/comment-apparaitre-sur-google-lorsque-lon-possede-une-entreprise-locale/'),('Comment un blog améliore votre référencement',B+'/blog-ameliorer-referencement-entreprise/'),('Tous les articles',B+'/blog/')],'dvm-l')]),
 pan([titre('Services'),liste([('Gestion des réseaux sociaux',S+'#reseaux'),('Publicité Facebook et Instagram',S+'#publicite-facebook-instagram'),('Publicité payante',S+'#publicite-payante'),('Marketing par e-mail',S+'#marketing-email'),('Automatisations et chatbots',S+'#automatisations')],'dvm-l')],[titre('Parlons-en'),cta()]),
 pan([titre('Services'),liste([('Création de logo',S+'#design'),('Identité visuelle',S+'#identite-visuelle'),('Vidéos animées',S+'#videos-animees')],'dvm-l')],[titre('Un client en parle'),avis('Dovasite a su donner vie à mon projet en comprenant parfaitement l’univers et les besoins de mon entreprise.','Aurelie Bason','Écrivaine')]),
 pan([titre('Nos offres'),liste([(P('Starter','dès 59 000 FCFA'),T),(P('Vitrine'+POP,'dès 119 000 FCFA'),T),(P('Business','dès 219 000 FCFA'),T),(P('E-commerce','dès 349 000 FCFA'),T)],'dvm-l')],[titre("Besoin d'aide ?"),cta()])]
menu=[con('dvm',[con('dvm-in',[liste(CATS,'dvm-cats'),con('dvm-pans',PANS)]),con('dvm-dep',[titre('Par où commencer ?','div','dvm-dt'),liste([("Je n'ai pas de site",S+'#site-vitrine'),('Mon site est vieux',S+'#refonte'),('Je veux plus de clients',S+'#reseaux')],'dvm-dl')])])];menu[0]['isInner']=False
# Section de la page Services
def police(f,s,m=None,c='#FFFFFF',w='600',p='typography',k='title_color'):
    d={f'{p}_typography':'custom',f'{p}_font_family':f,f'{p}_font_size':{'unit':'px','size':s,'sizes':[]},f'{p}_font_weight':w,k:c}
    if m:d[f'{p}_font_size_mobile']={'unit':'px','size':m,'sizes':[]}
    return d
px=lambda t,r,b,l:{'unit':'px','top':str(t),'right':str(r),'bottom':str(b),'left':str(l),'isLinked':False}
G=[('Refonte et maintenance',[('refonte','Refonte de site',"Nous modernisons votre site actuel : nouveau design, textes plus clairs et affichage adapté au téléphone."),('maintenance','Maintenance',"Mises à jour, sauvegardes et petites modifications pour garder votre site en bon état."),('securite','Sécurité',"Certificat SSL, protection de WordPress et sauvegardes pour réduire les risques."),('hebergement','Domaine, hébergement et e-mails',"Nous configurons votre nom de domaine, votre hébergement et vos adresses e-mail professionnelles."),('options','Options pour votre site',"Paiement en ligne, plusieurs langues ou avis clients : nous ajoutons les fonctions utiles à votre activité.")]),
('SEO et Google',[('seo','Référencement SEO',"Nous préparons vos pages pour les recherches de vos clients, avec des titres, des textes et une structure clairs."),('google-business','Fiche Google Business',"Nous créons ou améliorons la fiche qui présente votre entreprise sur Google et sur Google Maps."),('redaction',"Rédaction d'articles","Des articles utiles qui répondent aux questions de vos clients et mènent vers vos services.")]),
('Réseaux sociaux et publicité',[('reseaux','Gestion des réseaux sociaux',"Des visuels, des carrousels et des vidéos créés régulièrement pour faire vivre vos pages."),('publicite-facebook-instagram','Publicité Facebook et Instagram',"Nous préparons vos campagnes, choisissons le public et suivons les résultats. Le budget publicitaire est à part."),('publicite-payante','Publicité payante',"Des annonces en ligne pour toucher plus vite les personnes qui cherchent vos services."),('marketing-email','Marketing par e-mail',"Des e-mails clairs pour garder le contact avec vos clients et présenter vos offres."),('automatisations','Automatisations et chatbots',"Formulaires, chat WhatsApp et réponses automatiques pour gagner du temps chaque jour.")]),
('Logo, design et vidéo',[('design','Création de logo',"Un logo simple et facile à reconnaître, qui correspond à votre activité."),('identite-visuelle','Identité visuelle',"Couleurs, polices et éléments graphiques pour garder la même image partout."),('videos-animees','Vidéos animées',"De courtes vidéos en motion design pour présenter votre entreprise, un produit ou une offre.")])]
PRIX={'hebergement':"Inclus la première année dès l'offre Vitrine",'maintenance':'10 000 FCFA par mois','google-business':'dès 20 000 FCFA','reseaux':'dès 70 000 FCFA par mois','design':'dès 20 000 FCFA','identite-visuelle':'dès 60 000 FCFA','videos-animees':'dès 20 000 FCFA la vidéo de 15 secondes'}
blocs=[titre('Tous nos services','h2','',align='start',**police('Syne',48,35)),wid('text-editor',{'editor':"<p>En plus de la création de sites, nous vous aidons à être visible, à trouver des clients et à soigner votre image.</p>",**police('Poppins',15,None,'#D6D6D6','400','typography','text_color')})]
for t,cs in G:
    blocs.append(titre(t,'h3','',**police('Syne',26,22,'#CEF043'),_margin=px(40,0,10,0)))
    blocs.append(con('dvs-grille',[con('dvs-carte',[titre(a,'h4','',**police('Syne',20,18)),wid('text-editor',{'editor':f'<p>{d}</p>',**police('Poppins',15,None,'#D6D6D6','400','typography','text_color')}),titre(PRIX.get(i,'Sur devis'),'div','dvs-prix',**police('Poppins',15,None,'#CEF043','500'))],_element_id=i) for i,a,d in cs]))
blocs.append(wid('button',{'text':'Demander un devis','link':L(WA),'background_color':'#CEF043','button_text_color':'#111111','border_radius':px(40,40,40,40),'text_padding':px(16,28,16,28),'typography_typography':'custom','typography_font_family':'Poppins','typography_font_weight':'500','typography_font_size':{'unit':'px','size':16,'sizes':[]},'_margin':px(40,0,0,0)}))
section=con('dvs',blocs,_element_id='tous-nos-services',padding=px(40,20,100,20));section['settings'].update({'content_width':'boxed','boxed_width':{'unit':'px','size':1600,'sizes':[]}});section['isInner']=False
json.dump({'menu':menu,'section':section,'mu':open(ici+'/dovasite-menu.php').read()},open(sys.argv[1],'w'),ensure_ascii=False)
print(n[0],'éléments')
