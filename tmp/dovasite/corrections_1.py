"""dovasite.com, corrections 1 : prix de l'article, projet Prolitcam, textes et liens.
Usage : python3 corrections_1.py <dossier avec z.json>. Écrit ops.json et apercu.txt. N'envoie rien."""
import json,sys,copy,re
S=sys.argv[1]+'/';z=json.load(open(S+'z.json'));D=copy.deepcopy(z['docs']);O=[]
def walk(l):
    for e in l:
        yield e;yield from walk(e.get('elements') or [])
def el(d,i):
    r=[e for e in walk(D[str(d)]) if e['id']==i];assert len(r)==1,(d,i,len(r));return r[0]
def setv(d,i,path,new,old=None):
    s=el(d,i)['settings']
    for k in path[:-1]:s=s[k]
    cur=s.get(path[-1]) if isinstance(s,dict) else s[path[-1]]
    if old is not None:assert cur is not None and (cur.strip()==old),(d,i,path,cur)
    if cur==new:return
    s[path[-1]]=new;O.append([int(d),i,path,cur,new])
def rep(d,i,k,a,b):
    c=el(d,i)['settings'][k];assert c.count(a)==1,(d,i,k,c.count(a));setv(d,i,[k],c.replace(a,b))
B='https://dovasite.com';WA='https://wa.me/message/I2XFJ4VYTUBCJ1'
L=lambda u,ext=False:{'url':u,'is_external':'on' if ext else '','nofollow':'','custom_attributes':''}
# 1. Prix de l'article 371, alignés sur l'accueil
rep(371,'0ddd383','editor','>59 900 FCFA<','>119 000 FCFA<');rep(371,'0ddd383','editor','>119 900 FCFA<','>349 000 FCFA<')
# 2. Phrase de travail
for d,i in((1845,'26a39c9c'),(7,'15bc5eb')):
    c=el(d,i)['settings']['content_description'];k=c.index('Cette dernière promesse');fin=c[c.index('.',k)+1:]
    n=c[:k].rstrip();n=re.sub(r'<p[^>]*>\s*$','',n);n+= '' if n.endswith('</p>') else fin
    assert 'ton offre' not in n;setv(d,i,['content_description'],n)
# 3. Réalisations : liens morts, libellé honnête
CARTES=[('13800468','ba69b65','55a3bd88'),('19928e19','3df26e04','43f3a60d'),('9e716fb','5e01a830','1979a418'),('2f75fa6f','69eba410','12a56262')]
for a,b,c in CARTES:
    for i,k in((a,'wrapper_link'),(b,'link')):
        assert 'project-single' in el(1845,i)['settings'][k]['url'];setv(1845,i,[k],L(WA,True))
    setv(1845,c,['button_text'],'Créer un site similaire','Voir le projet')
setv(1845,'59935eba',['_element_id'],'realisations')
# 4. Bas de page
P={'28e0e9e':B+'/#realisations','d6892b8':B+'/a-propos/','978cde4':B+'/blog/','7df3085':B+'/faq/','c180efc':B+'/contact/','d038cff':B+'/contact/','e078d5e':B+'/services/','0d81e25':B+'/services/','17df411':B+'/services/','31fca76':B+'/services/','ad02ce1':B+'/services/'}
for i,u in P.items():setv(390,i,['link'],L(u))
setv(390,'ad02ce1',['title'],'Google Business','Google my Business')
# 5. Menu rond de l'accueil
for n,(t,u) in enumerate([('Accueil',B+'/'),('À propos',B+'/a-propos/'),('Services',B+'/services/'),('Contact',B+'/contact/'),('Blog',B+'/blog/')]):
    c=el(1845,'69d8c2a1')['settings']['cm_items'][n];setv(1845,'69d8c2a1',['cm_items',n,'cm_title'],t);setv(1845,'69d8c2a1',['cm_items',n,'cm_link'],{**c['cm_link'],'url':u})
# le dernier bouton menait au site du fournisseur du modèle : il ouvre le blog
setv(1845,'69d8c2a1',['cm_items',4,'cm_icon'],{'value':'fas fa-newspaper','library':'fa-solid'})
# 6. Petits textes
setv(1845,'7ae6dbb4',['title'],'Équipe','Team');setv(1845,'4819dce1',['title'],'Dovasite en chiffres','Dovasite en chiffre')
setv(7,'5ff62fe',['title'],'À propos','A Propos');setv(13,'4f986d8',['icon_box_title'],'Adresse','Address')
setv(13,'e59b149',['success_message'],'Merci, votre message a bien été envoyé.','Submission successful')
setv(13,'e59b149',['error_message'],"L'envoi a échoué. Écrivez-nous sur WhatsApp ou à contact@dovasite.com.",'Please edit this form and setup your Email')
setv(179,'6729fc22',['error_message'],"L'envoi a échoué. Écrivez-nous sur WhatsApp ou à contact@dovasite.com.")
setv(179,'6729fc22',['form_fields',0,'placeholder'],'Saisissez votre nom complet','Enter Saisissez votre nom completfull name')
setv(447,'62e5cb5',['title'],"Oups, cette page n'existe pas…",'Oops, page was not found...');setv(447,'d2cdc1b',['button_text'],"Retour à l'accueil",'Back to the Home Page')
for d in (362,426,2025):
    for e in walk(D[str(d)]):
        s=e.get('settings') or {}
        if e.get('widgetType')=='wpr-promo-box' and s.get('content_title')=='Navigating Success Together':
            setv(d,e['id'],['content_title'],'Un projet de site internet ?');setv(d,e['id'],['content_description'],'Parlons-en ensemble');setv(d,e['id'],['content_btn_text'],'Nous contacter');setv(d,e['id'],['content_link_type'],'btn');setv(d,e['id'],['content_link'],L(B+'/contact/'))
        if e.get('widgetType')=='heading' and s.get('title') in('Trending Posts','Blog Tags','Blog Categories','Categories'):setv(d,e['id'],['title'],{'Trending Posts':'Articles tendance','Blog Tags':'Étiquettes','Blog Categories':'Catégories','Categories':'Catégories'}[s['title']])
# 7. Textes des grilles et de la navigation des articles
W={'Read More':'Lire la suite','Load More':'Voir plus','End of Content.':'Fin de la liste.','All Posts':'Tous les articles','First Page':'Première page','Last Page':'Dernière page','Next Page':'Page suivante','Previous Page':'Page précédente','Newer Posts':'Articles récents','Older Posts':'Articles précédents','No Comments':'Aucun commentaire','Comment':'commentaire','Comments':'commentaires','Next Post':'Article suivant','Previous Post':'Article précédent','Tag:':'Étiquette :','by':'par'}
KW=re.compile(r'(read_more_text|comments_text_\d|extra_text|pagination_\w+_text|filters_all_text|post_nav_\w+_text)$')
def rec(d,i,v,path):
    if isinstance(v,(dict,list)):
        for k,x in list(v.items() if isinstance(v,dict) else enumerate(v)):rec(d,i,x,path+[k])
    elif isinstance(v,str) and isinstance(path[-1],str) and KW.search(path[-1]) and v.strip() in W:setv(d,i,path,W[v.strip()])
for d in(1845,7,362,426,2025):
    for e in walk(D[str(d)]):rec(d,e['id'],e.get('settings') or {},[])
for d in D:
    for e in walk(D[d]):
        s=e.get('settings') or {}
        if 'mon site mon site' in json.dumps(s,ensure_ascii=False):
            for k,v in s.items():
                if isinstance(v,str) and 'mon site mon site' in v:setv(int(d),e['id'],[k],v.replace('mon site mon site','mon site'))
        for n,x in enumerate(s.get('icon_list') or []) if int(d) in(1845,2658) else []:
            t=x.get('text','')
            if re.fullmatch(r'\s*3 adresse email professionnelle\s*',t):setv(int(d),e['id'],['icon_list',n,'text'],'3 adresses e-mail professionnelles')
# 8. Carte Prolitcam, copie de la première carte, sur toute la largeur
c=copy.deepcopy([e for e in walk(z['docs']['1845']) if e['id']=='233e62f2'][0])
ids=iter(['d0a5e101','d0a5e102','d0a5e103','d0a5e104','d0a5e105'])
for e in walk([c]):e['id']=next(ids)
im,ti,tx,bt=c['elements']
c['settings']['custom_css']='selector{grid-column:1/-1}'
im['settings'].update(image={'url':'@IMG','id':'@ID','size':'','alt':'Site de Prolitcam SARL, aliments et matériel d\'élevage à Bafoussam','source':'library'},height={'unit':'px','size':600,'sizes':[]},height_mobile={'unit':'px','size':190,'sizes':[]},wrapper_link=L('https://prolitcam.com/',True))
im['settings']['height_tablet']={'unit':'px','size':420,'sizes':[]}
ti['settings'].update(title='Prolitcam',link=L('https://prolitcam.com/',True));tx['settings']['editor']="<p>Site catalogue, boutique et blog pour un spécialiste de l'élevage à Bafoussam</p>"
bt['settings']['button_text']='Voir le site';assert bt['settings']['button_url']['url']==WA;bt['settings']['button_url']=L('https://prolitcam.com/',True)
import base64
json.dump({'ops':O,'carte':c,'img':base64.b64encode(open(S+'img/projet-prolitcam-elevage-bafoussam.webp','rb').read()).decode()},open(S+'ops.json','w'),ensure_ascii=False)
with open(S+'apercu.txt','w') as f:
    for o in O:f.write(f"{o[0]} {o[1]} {'.'.join(map(str,o[2]))} : {json.dumps(o[3],ensure_ascii=False)[:160]}  =>  {json.dumps(o[4],ensure_ascii=False)[:160]}\n")
print(len(O),'changements',{d:sum(o[0]==d for o in O) for d in sorted({o[0] for o in O})})
