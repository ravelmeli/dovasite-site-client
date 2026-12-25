"""Construit l'accueil, l'en-tête et le pied de page : python3 build.py <media.json> <dossier_sortie>"""
import sys,json,hashlib,os
from urllib.parse import quote
D=os.path.dirname(os.path.abspath(__file__));N=json.load(open(sys.argv[1]));U='https://prolitcam.com/wp-content/uploads/'
M={'hero':(8130,U+'2026/08/Prolicam-1.png'),'mission':(8126,U+'2026/08/Prolicam.png'),'oeufs':(8346,U+'2022/06/Untitled-design.jpg'),'mat':(8391,U+'2026/09/Materiel-delevage.jpg'),'ferme':(8374,U+'2026/09/prolitcam.jpg'),'palmiste':(8347,U+'2022/06/Palmiste.jpg'),'caisse':(8409,U+'2026/09/Caisse-de-Transport-pour-Volaille-Haute-Qualite-1.jpg'),'mangeoire':(8410,U+'2026/09/Mangeoire-a-Tremie-en-Plastique-pour-Poules-et-Volailles-1.jpg'),'abreuvoir':(8417,U+'2026/09/Abrevoir-automatique-1.jpg'),'lunettes':(8422,U+'2026/09/Lunettes-anti-picage-pour-poules-2.jpg'),'grillage':(8412,U+'2026/09/Grillage-Souple-et-Resistant-pour-Poulailler-Jardin-et-Cloture.jpg'),'lapin':(8433,U+'2026/08/Comment-reussir-lelevage-des-lapins-au-Cameroun.jpg'),
'csac':N['prolitcam-sac-detoure'],'cpoule':N['prolitcam-poule-detouree'],'cabreuvoir':N['prolitcam-abreuvoir-detoure'],'cveto':N['prolitcam-veterinaire-poussin'],'logo':N['prolitcam-logo-recadre']}
n=0
def nid():
    global n;n+=1;return hashlib.md5(f'pl{n}'.encode()).hexdigest()[:7]
def media(k):return {'id':M[k][0],'url':M[k][1]}
def lk(u,ext=False):return {'url':u,'is_external':'on' if ext else '','nofollow':''}
def wa(t):return lk('https://wa.me/237691464874?text='+quote(t),True)
def C(cls,*k,bg=None,tag='',id='',link=None,name='',**s):
    st={'content_width':'full','css_classes':cls,**s}
    if bg:st.update(background_background='classic',background_image=media(bg))
    if tag:st['html_tag']=tag
    if id:st['_element_id']=id
    if link:st['link']=link
    if name:st['_title']=name
    return {'id':nid(),'elType':'container','settings':st,'elements':list(k),'isInner':True}
def W(t,cls='',els=(),**s):
    if cls:s['_css_classes']=cls
    return {'id':nid(),'elType':'widget','widgetType':t,'settings':s,'elements':list(els)}
H=lambda t,tag='h2',cls='',**s:W('heading',cls,title=t,header_size=tag,**s)
T=lambda t,cls='':W('text-editor',cls,editor=t if t.startswith('<') else f'<p>{t}</p>')
I=lambda k,cls='',size='full',**s:W('image',cls,image=media(k),image_size=size,**s)
def Bt(t,l,cls='pl-btn'):return W('button',cls,text=t,link=l)
ul=lambda *x:'<ul>'+''.join(f'<li>{i}</li>' for i in x)+'</ul>'
tag=lambda t:H(t,'span','pl-tag pl-rv')
rep=lambda i:{'_id':nid(),**i}
HT=lambda h,cls='':W('html',cls,html=h)
ART='https://prolitcam.com/comment-reussir-elevage-lapins-cameroun/'
rd=lambda f:open(D+'/'+f).read()
js=rd('page.js');HOME='https://prolitcam.com/'
P=[]
TOP=[C('pl-top',C('pl-w',C('pl-bar',I('logo','pl-logo',link_to='custom',link=lk(HOME)),
 W('icon-list','pl-nav',view='inline',icon_list=[rep({'text':t,'link':lk(u),'selected_icon':{'value':'','library':''}}) for t,u in [('Services',HOME+'#services'),('Produits',HOME+'#produits'),('Boutique',HOME+'shop-grocery-store-v1/'),('Poussins',HOME+'#poussins'),('Pourquoi nous',HOME+'#pourquoi'),('Contact',HOME+'#contact')]]),
 Bt('691 46 48 74',wa('Bonjour Prolitcam, je souhaite un renseignement.')),HT('<details><summary>Menu</summary><div></div></details>\n<script>\n/* PROLITCAM : menu. Ne pas supprimer. */\n'+rd('header.js')+'</script>','pl-menu'))),tag='header',name='En-tête')]
P.append(C('pl-hero',C('pl-im',bg='hero',name='Photo de la bannière'),C('pl-w',
 H(f'<span class="pl-ln"><span>Votre élevage</span></span> <span class="pl-ln"><span>grandit <img class="pl-pill" src="{M["oeufs"][1]}" alt=""> ici</span></span>','h1',typography_typography='custom',typography_font_family='Rethink Sans'),
 C('pl-hs',T('Aliments, poussins, matériel et conseils pour vos volailles, porcs et lapins.','pl-lead'),Bt('Commander sur WhatsApp',wa('Bonjour Prolitcam, je souhaite passer une commande.'),'pl-btn pl-cta')),
 C('pl-hf',T('Carrefour Printemps, Marché B, Bafoussam'),T('contact@prolitcam.com'),T('Lundi au samedi, 8 h à 18 h'))),tag='section',id='accueil',name='Bannière'))
card=lambda t,d,k,u,c:C('pl-card pl-rv '+c,H(t,'h3'),T(d),I(k),tag='a',link=lk(u),name='Carte '+t)
P.append(C('pl-w pl-cat',card('Aliments','Matières premières et additifs','csac','#produits',''),card('Poussins','1, 21 et 45 jours','cpoule','#poussins','pl-d1'),card('Matériel','Abreuvoirs, mangeoires, caisses','cabreuvoir','#produits','pl-d2'),name='Trois cartes'))
P.append(C('pl-s',C('pl-w pl-ab',C('pl-l',tag('Prolitcam SARL'),H('Des solutions concrètes pour les éleveurs',cls='pl-rv'),C('pl-ph pl-cl',C('pl-px',bg='mat',name='Photo 1'))),
 C('pl-rr',C('pl-ph pl-cl',C('pl-px',bg='ferme',name='Photo 2')),T('Nous réunissons au même endroit de quoi nourrir vos animaux, équiper votre élevage et préparer votre projet. Notre mission : vous aider à réussir durablement.','pl-rv'),Bt('Parler de mon projet',lk('#contact'),'pl-btn pl-rv'))),tag='section',name='Présentation'))
row=lambda t,d,k:C('pl-row pl-rv',H(t,'h3'),T(d),I(k,size='medium_large'),name=t)
hd=lambda a,b,*x:C('pl-hd',C('',tag(a),H(b,cls='pl-rv')),*x)
P.append(C('pl-s pl-pale',C('pl-w',hd('Nos services',"Un accompagnement avant et après l'achat"),C('pl-sv',row('Étude et montage','Nous étudions avec vous votre projet de volailles, porcs ou lapins.','ferme'),row('Installation','Aménagement et équipement avec le matériel adapté.','mat'),row('Conseils et suivi','Alimentation, installation et conduite de votre élevage.','lapin'),row('Service de mélange','Préparation de vos mélanges à partir de nos matières premières.','palmiste'),row('Livraison et gros','Organisées selon votre localisation. Demandez un devis.','caisse'))),tag='section',id='services',name='Services'))
P.append(C('pl-s',C('pl-w',hd('Nos produits',"L'essentiel pour votre élevage",Bt('Voir tout le matériel',lk('https://prolitcam.com/collections/materiel-delevage/'),'pl-btn pl-rv')),
 W('woocommerce-products','pl-prod',columns=4,columns_tablet=2,columns_mobile=2,rows=2,query_post_type='by_id',query_posts_ids=['8407','249','8405','251','242','223','252','8416'],query_orderby='menu_order')),tag='section',id='produits',name='Produits'))
TB=[('Nourrir','Nourrir mes animaux','De quoi composer une ration adaptée à chaque espèce et à chaque étape.',['Farine de poisson et tourteau de palmiste','L-Lysine et phosphate bicalcique','Service de mélange'],'palmiste','Demander un prix','Bonjour Prolitcam, je cherche des aliments ou matières premières pour : …'),
('Équiper','Équiper mon élevage',"Le matériel pratique pour l'eau, l'alimentation, la protection et le transport.",['Abreuvoirs et mangeoires','Caisses de transport','Grillage et lunettes anti-picage'],'mangeoire','Demander un prix',"Bonjour Prolitcam, je cherche du matériel d'élevage : …"),
('Démarrer','Démarrer mon projet',"Nous étudions votre projet avec vous, de l'idée à la conduite de l'élevage.",['Étude et montage','Installation du matériel','Conseils et suivi'],'lapin','Parler de mon projet',"Bonjour Prolitcam, je souhaite démarrer un projet d'élevage de : …")]
P.append(C('pl-s pl-pale',C('pl-w',hd('Votre besoin','Que voulez-vous faire ?'),W('nested-tabs','pl-tabs',[C('',I(k),C('',H(h,'h3'),T(f'<p>{p}</p>'+ul(*l)),Bt(b,wa(m),'pl-btn pl-o')),name=t) for t,h,p,l,k,b,m in TB],tabs=[rep({'tab_title':x[0]}) for x in TB],breakpoint_selector='none')),tag='section',name='Votre besoin (onglets)'))
bd=[]
for t,k in [('Volailles','mangeoire'),('Poussins','oeufs'),('Porcs','palmiste'),('Lapins','lapin'),('Matériel','caisse'),('Conseils','mat')]:bd+=[H(t,'span'),I(k,size='medium')]
P.append(C('pl-bd',C('pl-tr',*bd),name='Bandeau défilant'))
P.append(C('pl-mq',H('Volailles, porcs et lapins.','div'),H('Nourrir, équiper, réussir.','div'),name='Textes géants'))
pan=lambda t,big,x,pic:C('pl-pan',C('pl-w',H(t),C('pl-g',C('',H(big,'p','pl-big'),*x),pic)),tag='section',name=t)
P.append(C('pl-st',pan('Pourquoi nous','Un seul interlocuteur pour les aliments, les poussins, le matériel et les conseils.',[T(ul('Une adresse au Marché B, à Bafoussam','Une réponse directe sur WhatsApp','Retrait sur place ou livraison selon votre localisation'))],C('pl-pic',bg='abreuvoir')),
 pan('Notre mission','Aider chaque éleveur à réussir durablement, quelle que soit la taille de son projet.',[T(ul('Des produits fiables','Des conseils pratiques','Un service de proximité'))],C('pl-pic',bg='mission',background_position='center right')),
 pan('Nos conseils',"Comment réussir l'élevage des lapins au Cameroun ?",[T('Choix des races, alimentation, logement, reproduction et hygiène : les bonnes pratiques pour débuter.'),Bt("Lire l'article",lk(ART))],C('pl-pic pl-lire',bg='lapin',tag='a',link={**lk(ART),'custom_attributes':"aria-label|Lire l'article sur l'élevage des lapins"})),id='pourquoi',name='Panneaux empilés'))
P.append(C('pl-s',C('pl-w pl-ag',C('pl-v pl-cl',I('cveto')),C('',tag('Chair et pondeuses'),H('Des poussins au bon âge pour votre projet',cls='pl-rv'),
 HT('''<div class="pl-a3"><button type="button" aria-pressed="true"><b>1 jour</b>À démarrer chez vous</button><button type="button" aria-pressed="false"><b>21 jours</b>Déjà démarrés</button><button type="button" aria-pressed="false"><b>45 jours</b>Jeunes poules</button></div>
<div class="pl-fm"><label>Type<select id="pl-ty"><option>Chair</option><option>Pondeuses</option></select></label><label>Quantité<input id="pl-qt" type="number" min="1" inputmode="numeric"></label></div>
<output class="pl-ms" id="pl-ms">Choisissez l'âge, le type et la quantité.</output>'''),Bt('Envoyer sur WhatsApp',wa('Bonjour Prolitcam, je souhaite réserver des poussins.'),'pl-btn pl-rs'))),tag='section',id='poussins',name='Poussins'))
P.append(C('',H('Bien nourrir,<br>bien élever','p','pl-fill',_background_background='classic',_background_image=media('lapin')),name='Texte avec photo'))
P.append(C('pl-s',C('pl-w',hd("Images d'illustration",'Au cœur des élevages',HT('<div class="pl-ar"><button type="button" id="pl-pv" aria-label="Images précédentes">←</button><button type="button" id="pl-nx" aria-label="Images suivantes">→</button></div>'))),
 C('pl-sl',*[I(k,caption_source='custom',caption=c) for k,c in [('lunettes','Protection contre le picage'),('lapin','Élevage de lapins'),('oeufs','Œufs frais'),('grillage','Grillage pour poulailler'),('ferme','Élevage en plein air')]]),tag='section',name='Galerie'))
FQ=[('Comment passer commande ?',"Cliquez sur « Commander » à côté d'un produit : WhatsApp s'ouvre avec un message déjà rédigé. Ajoutez la quantité et votre ville, puis envoyez-le."),('Comment connaître les prix ?','Les prix sont donnés sur demande. Écrivez-nous sur WhatsApp au 691 46 48 74 en précisant le produit et la quantité.'),('Quels poussins proposez-vous ?','Des poussins de chair et des pondeuses, à 1 jour, 21 jours ou 45 jours. La disponibilité est à confirmer avant chaque commande.'),('Livrez-vous ?',"La livraison s'organise selon votre localisation. Indiquez votre ville dans votre message. Vous pouvez aussi retirer vos produits sur place."),('Où vous trouver ?','Au Carrefour Printemps, Marché B, à Bafoussam, du lundi au samedi, de 8 h à 18 h.')]
nb=lambda s:s.replace('« ','«\u00a0').replace(' »','\u00a0»').replace(' ?','\u00a0?').replace(' :','\u00a0:')
P.append(C('pl-s',C('pl-w pl-fq',C('',tag('Questions fréquentes'),H('Avant de commander',cls='pl-rv'),Bt('Poser une question',wa("Bonjour Prolitcam, j'ai une question : …"),'pl-btn pl-rv')),
 W('nested-accordion','pl-acc pl-rv',[C('',T(nb(a)),name=q) for q,a in FQ],items=[rep({'item_title':nb(q)}) for q,_ in FQ],title_tag='h3',default_state='expanded',max_items_expended='one')),tag='section',id='questions',name='Questions',padding={'unit':'px','top':'0','right':'0','bottom':'100','left':'0','isLinked':False}))
fld=lambda i,t,l,w='100',**k:rep({'custom_id':i,'field_type':t,'field_label':l,'required':'true','width':w,**k})
P.append(C('pl-s pl-ct',C('pl-w',C('',tag('Contact'),H('Parlons de votre élevage',cls='pl-rv'),T(ul('<span>Adresse</span><b>Carrefour Printemps, Marché B, Bafoussam</b>','<span>Horaires</span><b>Lundi au samedi, 8 h à 18 h</b>','<span>Téléphone</span><b><a href="tel:+237691464874">+237 691 46 48 74</a></b>','<span>E-mail</span><b><a href="mailto:contact@prolitcam.com">contact@prolitcam.com</a></b>'),'pl-dl')),
 W('form','pl-form',form_name='Contact accueil (vers WhatsApp)',form_fields=[fld('nom','text','Nom','50'),fld('ville','text','Ville','50'),fld('besoin','select','Besoin',field_options="Aliments et matières premières\nPoussins\nMatériel d'élevage\nProjet d'élevage\nCommande en gros"),fld('message','textarea','Message',rows=4,placeholder='Quantité, date souhaitée, questions')],button_text='Continuer sur WhatsApp',submit_actions=['save-to-database'],show_labels='true')),tag='section',id='contact',name='Contact'))
FOOT=[C('pl-foot',C('pl-w',C('pl-ft',C('',I('logo'),T('Ensemble pour un élevage rentable et durable.')),
 C('',H('Produits','h3'),T(ul('<a href="https://prolitcam.com/collections/matiere-premiere/">Matières premières</a>','<a href="https://prolitcam.com/collections/materiel-delevage/">Matériel d\'élevage</a>','<a href="https://prolitcam.com/#poussins">Poussins</a>'))),
 C('',H('Prolitcam','h3'),T(ul('<a href="https://prolitcam.com/a-propos-de-nous/">À propos</a>','<a href="https://prolitcam.com/#services">Services</a>','<a href="https://prolitcam.com/blog/">Blog</a>','<a href="https://prolitcam.com/contact/">Contact</a>'))),
 C('pl-lg',H('Informations légales','h3'),T(ul('<a href="https://prolitcam.com/mentions-legales/">Mentions légales</a>','<a href="https://prolitcam.com/conditions-generales-de-vente/">Conditions de vente</a>','<a href="https://prolitcam.com/politique-de-confidentialite/">Confidentialité</a>','<a href="https://prolitcam.com/politique-dexpedition/">Livraison</a>','<a href="https://prolitcam.com/politique-de-retour/">Retours</a>','<a href="https://prolitcam.com/conditions-generales-de-facturation/">Paiement</a>'))),
 C('',H('Nous joindre','h3'),T(ul('<a href="'+wa("Bonjour Prolitcam, j'ai une question.")['url']+'" target="_blank" rel="noopener">WhatsApp : 691 46 48 74</a>','<a href="mailto:contact@prolitcam.com">contact@prolitcam.com</a>','Marché B, Bafoussam')))),
 C('pl-end',T('© 2026 Prolitcam SARL. Site créé par RAVKEN LLC.'))),H('Prolitcam','div','pl-nm'),tag='footer',name='Pied de page')]
P.append(C('',Bt('Commander sur WhatsApp',wa('Bonjour Prolitcam, je souhaite passer une commande.'),'pl-btn pl-wa'),HT('<a class="pl-up" href="#accueil" aria-label="Retour en haut"><span>↑</span></a><div class="pl-cu" aria-hidden="true"></div>\n<script>\n/* PROLITCAM : animations et messages WhatsApp. Ne pas supprimer ce bloc. */\n'+js+'</script>'),name='Animations (ne pas supprimer)'))
IDS={'apropos':815,'contact':816,'panier':996}
import re
def trim(css,els,pid):
    """Garde seulement les styles des classes utilisées dans la page."""
    used=set(re.findall(r'pl-[a-z0-9]+',json.dumps(els)+js))
    if 'pl-form' in used:used.add('pl-fm')
    def ok(sel):
        c=re.findall(r'\.(pl-[a-z0-9]+)',sel);return all(x in used for x in c)
    def run(t):
        o='';k=0
        while k<len(t):
            j=t.find('{',k)
            if j<0:o+=t[k:];break
            d=1;e=j+1
            while d:d+={'{':1,'}':-1}.get(t[e],0);e+=1
            h,body=t[k:j],t[j+1:e-1];bare=re.sub(r'/\*.*?\*/','',h,flags=re.S).strip()
            if bare.startswith('@media'):
                x=run(body);o+=h+'{'+x+'}' if x.strip() else ''
            elif bare.startswith('@') or ok(bare) or any(ok(y) for y in re.split(r',(?![^(]*\))',bare)):o+=t[k:e]
            k=e
        return o
    return re.sub(r'\n\s*\n+','\n',run(css)).replace('8524',str(pid))
hero=lambda k,tg,h,p,b:C('pl-hero pl-mini',C('pl-im',bg=k,name='Photo de la bannière'),C('pl-w',H(h,'h1'),C('pl-hs',T(p,'pl-lead'),b)),tag='section',id='accueil',name='Bannière')
cta=lambda t,m:Bt(t,wa(m),'pl-btn pl-cta')
ending=next(x for x in P if x['settings'].get('_title','').startswith('Animations'))
contact=next(x for x in P if x['settings'].get('_element_id')=='contact')
CO=[hero('lapin','Contact','Parlons de votre élevage','Aliments, poussins, matériel ou projet : dites-nous ce dont vous avez besoin.',cta('Écrire sur WhatsApp',"Bonjour Prolitcam, j'ai une question.")),
 json.loads(json.dumps(contact,ensure_ascii=False).replace('Parlons de votre élevage','Nos coordonnées').replace('Contact accueil','Page Contact')),
 C('pl-s',C('pl-w',hd('Nous trouver','Au Marché B, à Bafoussam',Bt("Ouvrir l'itinéraire",lk('https://www.google.com/maps/search/?api=1&query='+quote('Marché B, Bafoussam, Cameroun'),True),'pl-btn pl-rv')),W('google_maps','pl-map',address='Marché B, Bafoussam, Cameroun',zoom={'unit':'px','size':15,'sizes':[]},title='Carte du Marché B à Bafoussam')),tag='section',name='Carte'),ending]
AP=[hero('mission','À propos','Aux côtés des éleveurs','Prolitcam SARL fournit aliments, poussins, matériel et conseils à Bafoussam.',cta('Nous écrire sur WhatsApp','Bonjour Prolitcam, je souhaite un renseignement.')),
 C('pl-s',C('pl-w pl-ab',C('pl-l',tag('Qui sommes-nous'),H('Tout pour votre élevage, au même endroit',cls='pl-rv'),C('pl-ph pl-cl',C('pl-px',bg='mat',name='Photo 1'))),
  C('pl-rr',C('pl-ph pl-cl',C('pl-px',bg='ferme',name='Photo 2')),T("<p>Prolitcam SARL est installée au Carrefour Printemps, Marché B, à Bafoussam. Nous accompagnons les éleveurs de volailles, de porcs et de lapins.</p><p style=\"margin-top:14px\">Matières premières, poussins, matériel, conseils : vous avez un seul interlocuteur, avant et après l'achat.</p>",'pl-rv'),Bt('Voir la boutique',lk('https://prolitcam.com/shop-grocery-store-v1/'),'pl-btn pl-rv'))),tag='section',name='Qui sommes-nous'),
 C('pl-s pl-pale',C('pl-w',hd('Notre métier','Ce que nous faisons pour vous'),C('pl-sv',row('Aliments','Matières premières, additifs et service de mélange.','palmiste'),row('Poussins','Chair et pondeuses, à 1, 21 ou 45 jours.','oeufs'),row('Matériel','Abreuvoirs, mangeoires, caisses de transport et grillage.','mangeoire'),row('Accompagnement','Étude, installation, conseils et suivi de votre projet.','lapin'))),tag='section',name='Notre métier'),
 C('pl-s pl-ct',C('pl-w',C('',tag('Notre mission'),H('Aider chaque éleveur à réussir durablement',cls='pl-rv'),T(ul('Des produits fiables','Des conseils pratiques','Un service de proximité'),'pl-li')),C('pl-pic pl-cl',bg='abreuvoir',name='Photo mission')),tag='section',name='Notre mission'),
 C('pl-s',C('pl-w pl-end2',tag('Votre projet'),H('Parlons de votre élevage',cls='pl-rv'),C('pl-two',Bt('Écrire sur WhatsApp',wa("Bonjour Prolitcam, je souhaite parler de mon projet d'élevage."),'pl-btn'),Bt('Page contact',lk('https://prolitcam.com/contact/'),'pl-btn pl-o'))),tag='section',name='Appel final'),ending]
cw=json.load(open(D+'/panier-module.json'))  # réglages d'origine du module panier Royal Addons
cw.update(update_cart_button_text='Mettre à jour le panier',totals_title='Total du panier',checkout_button_text='Valider la commande',update_shipping_button_text='Mettre à jour',apply_coupon_button_text='Appliquer le code promo')
et=lambda n,t,d:C('pl-et pl-rv',H(n,'span','pl-nb'),H(t,'h3'),T(d),name='Étape '+n)
PA=[C('pl-s pl-pnr',C('pl-w',tag('Panier'),H('Votre panier','h1'),T('Retrouvez ici les produits ajoutés à votre panier. Pour le moment, les commandes se font directement sur WhatsApp.'),W('wpr-page-cart','pl-cart',**cw)),tag='section',name='Panier'),
 C('pl-s pl-pale',C('pl-w',hd('Commander','Commander en trois étapes'),C('pl-etp',et('1','Choisissez',"Parcourez la boutique et repérez les produits dont vous avez besoin."),et('2','Écrivez-nous',"Envoyez le nom des produits et les quantités au 691 46 48 74."),et('3','Recevez',"Nous confirmons le prix et la disponibilité, puis le retrait ou la livraison.")),
  Bt('Commander sur WhatsApp',wa('Bonjour Prolitcam, je souhaite commander : '),'pl-btn pl-pwa')),tag='section',name='Commander'),
 C('pl-s',C('pl-w',hd('Nos produits','À découvrir dans la boutique',Bt('Voir la boutique',lk(HOME+'shop-grocery-store-v1/'),'pl-btn pl-rv')),
  W('woocommerce-products','pl-prod',columns=4,columns_tablet=2,columns_mobile=2,rows=1,query_post_type='by_id',query_posts_ids=['8407','8416','251','252'],query_orderby='menu_order')),tag='section',name='Produits'),ending]
def cnt(e):return 1+sum(map(cnt,e['elements']))
for nm,X in (('page',P),('header',TOP),('footer',FOOT),('apropos',AP),('contact',CO),('panier',PA)):
    for p in X:p['isInner']=False
    f=f'{sys.argv[2]}/{nm}.json';json.dump({'elements':X,'settings':{'template':'elementor_canvas','custom_css':trim(rd('page.css')+rd('pages.css').replace('selector','.elementor-8524'),X,IDS[nm]) if nm in IDS else rd(nm+'.css')}},open(f,'w'),ensure_ascii=False);print(nm,sum(map(cnt,X)),'éléments',os.path.getsize(f)//1024,'KB')
