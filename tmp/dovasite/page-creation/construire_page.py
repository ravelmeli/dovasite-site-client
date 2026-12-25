"""Page « Création de site » en éléments Elementor. Usage : python3 construire_page.py sortie.json  (textes dans maquette.py)"""
import json,sys,re,os
ici=os.path.dirname(os.path.abspath(__file__));src=open(ici+'/maquette.py').read();exec(src[:src.index("j=''.join")])
n=[0]
def nid():n[0]+=1;return f'dcf{n[0]:04x}'
def L(u):return {'url':u,'is_external':'on' if 'wa.me' in u or 'prolitcam.com' in u else '','nofollow':'','custom_attributes':''}
def con(cl,kids,**s):return {'id':nid(),'elType':'container','isInner':True,'settings':{'content_width':'full','css_classes':cl,**s},'elements':kids}
def sec(cl,kids,**s):c=con('cs '+cl,kids,**s);c['isInner']=False;return c
def wid(t,s,cl='',kids=()):
    if cl:s['_css_classes']=cl
    return {'id':nid(),'elType':'widget','widgetType':t,'isInner':False,'settings':s,'elements':list(kids)}
H=lambda t,tag='h2',cl='':wid('heading',{'title':t,'header_size':tag},cl)
T=lambda t,cl='':wid('text-editor',{'editor':t if t.startswith('<') else f'<p>{t}</p>'},cl)
B=lambda t,u,cl='':wid('button',{'text':t,'link':L(u)},'cs-b '+cl)
ID={'140346':2286,'prolitcam':2680,'141734':2294,'142207':2298,'142528':2302}
def I(f,alt,cl='',l=''):
    i=next(v for k,v in ID.items() if k in f);plein=re.sub(r'-\d+x\d+(\.\w+)$',r'\1',f)
    s={'image':{'id':i,'url':U+plein,'alt':alt,'source':'library','size':''},'image_size':'large'}
    if l:s|={'link_to':'custom','link':L(l)}
    return wid('image',s,cl)
tel=wid('image',{'image':{'id':'TEL','url':'TEL_URL','alt':'Site de Prolitcam sur téléphone','source':'library','size':''},'image_size':'full'},'cs-tel')
types=[(a,b,c,u) for a,b,c,u in types]
P=[
sec('cs-hero',[con('cs-hc',[T(f'<p><a href="https://dovasite.com/">Accueil</a> / <a href="{S}">Services</a> / <span>Création de site</span></p>','cs-fil'),H('Création de site internet au Cameroun','h1'),T('Un site clair, rapide et facile à lire sur téléphone, pour que vos clients vous trouvent et vous contactent.','cs-in'),con('cs-bt',[B('Discuter sur WhatsApp',WA),B('Voir les offres','#offres','cs-b2')]),con('cs-f',[T(f'<p>{a}<br><strong>{b}</strong></p>') for a,b in [('Prix','dès 59 000 FCFA'),('Délai','dès 7 jours'),('Devis','sans engagement')]])]),con('cs-vis',[I(projets[1][2],'Site de Prolitcam sur ordinateur','cs-gd'),tel])]),
sec('cs-s',[H('Quel site vous faut-il ?'),T('Choisissez la ligne qui ressemble à votre besoin. En cas de doute, écrivez-nous, nous vous conseillons.','cs-c'),con('cs-ty',[con('cs-tl',[H(a,'h3'),T(b),H(c,'div','cs-px')],html_tag='a',link=L(u)) for a,b,c,u in types])]),
sec('cs-s',[H('Nos offres de création de site'),con('cs-of',[con('cs-o on' if p else 'cs-o',[H(m+(' <em>Populaire</em>' if p else ''),'h3'),T('À partir de','cs-ap'),H(f'{x} <span>FCFA</span>','div','cs-pr'),T(t,'cs-ta'),wid('icon-list',{'icon_list':[{'_id':nid()[-7:],'text':i,'selected_icon':{'value':'fas fa-check','library':'fa-solid'},'link':{'url':''}} for i in l]}),B('Demander un devis',WA,'' if p else 'cs-b2')]) for m,x,t,l,p in offres]),T('<p><strong>Dans toutes les offres :</strong> affichage adapté au téléphone, bouton WhatsApp, certificat SSL, bases du référencement Google et support après la livraison. <a href="https://dovasite.com/tarif-de-creation-de-site-internet/">Voir le détail des tarifs</a></p>','cs-no')],_element_id='offres'),
sec('cs-s',[H('Exemples de sites'),con('cs-pj',[con('cs-p',[I(i,a,'',l),H(a,'h3'),T(b+(f' · <a href="{l}" target="_blank" rel="noopener">Voir le site</a>' if l else ''))]) for a,b,i,l in projets])]),
sec('cs-s cs-et',[con('cs-g',[H('Comment ça se passe'),T('Quatre étapes, du premier message à la mise en ligne.','cs-c')]),con('cs-ol',[con('cs-li',[H(a,'h3'),T(b)]) for a,b in etapes])]),
sec('cs-s cs-av',[con('cs-q',[T(a),T(f'<p><strong>{b}</strong> {c}</p>','cs-an')]) for a,b,c in [('« Dovasite a vraiment amélioré notre présence en ligne grâce à un site professionnel, moderne et parfaitement adapté à notre activité. »','Eric Masofe','Avocat'),('« Ils ont parfaitement compris les besoins de mon restaurant et ont créé un site moderne, professionnel et fidèle à ce que j’imaginais. »','Martin Ngah','Cuisinier')]]),
sec('cs-s cs-et',[con('cs-g',[H('Questions fréquentes'),T(f'<p>Une autre question ? <a href="{WA}" target="_blank" rel="noopener">Écrivez-nous sur WhatsApp.</a></p>','cs-c')]),con('cs-fq',[wid('nested-accordion',{'items':[{'_id':nid()[-7:],'item_title':a} for a,b in faq],'title_tag':'h3','faq_schema':'yes','default_state':'expanded','accordion_item_title_icon':{'value':'fas fa-plus','library':'fa-solid'},'accordion_item_title_icon_active':{'value':'fas fa-minus','library':'fa-solid'}},'',[con('cs-r',[T(b)],_title=a) for a,b in faq])])]),
sec('cs-s cs-der',[con('cs-fin',[con('cs-ft',[H('Parlons de votre site'),T("Dites-nous ce que vous faites. Nous vous indiquons l'offre qui convient et son prix.")]),B('Discuter sur WhatsApp',WA)]),T(f'<p>Pour aller plus loin : <a href="{S}#seo">Référencement SEO</a> <a href="{S}#design">Création de logo</a> <a href="{S}#reseaux">Réseaux sociaux</a> <a href="{S}#maintenance">Maintenance</a></p>','cs-lk')])]
css=open(ici+'/page.css').read()
json.dump({'page':P,'css':css},open(sys.argv[1],'w'),ensure_ascii=False);print(n[0],'éléments')
