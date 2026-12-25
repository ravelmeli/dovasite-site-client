"""Maquette de la page « Création de site ». Usage : python3 maquette.py sortie.json"""
import json,sys
U='https://dovasite.com/wp-content/uploads/';WA='https://wa.me/message/GH64JFKIIMWHK1';S='https://dovasite.com/services/'
types=[("Site d'une page","Tout l'essentiel sur une seule page. Idéal pour démarrer.","dès 59 000 FCFA",'#offres'),
("Site vitrine","Pour présenter votre entreprise, vos services et être contacté facilement.","dès 119 000 FCFA",'#offres'),
("Site complet avec blog","Pour publier des articles, recevoir des demandes de devis et mieux travailler votre place sur Google.","dès 219 000 FCFA",'#offres'),
("Boutique en ligne","Pour vendre vos produits, recevoir les commandes et gérer les livraisons.","dès 349 000 FCFA",'#offres'),
("Application web","Pour une réservation, un espace client ou un outil de gestion sur mesure.","Sur devis",WA)]
offres=[('Starter','59 000',"Site d'une page",["Jusqu'à 6 sections",'Bouton WhatsApp','1 adresse e-mail professionnelle','15 jours de support'],0),
('Vitrine','119 000',"Jusqu'à 5 pages",['Domaine et hébergement la première année','Rédaction des textes des principales pages','3 adresses e-mail professionnelles','1 mois de maintenance et support'],1),
('Business','219 000',"Jusqu'à 10 pages",['Domaine et hébergement la première année','Blog et demande de devis','Fiche Google Business','2 mois de maintenance et support'],0),
('E-commerce','349 000',"Boutique jusqu'à 30 produits au lancement",['Domaine et hébergement la première année','Panier, commandes et livraison','Gestion des stocks et des promotions','3 mois de maintenance et support'],0)]
projets=[("Cabinet d'avocat",'Site vitrine','2026/09/Screenshot-2026-09-24-140346-1024x656.png',''),
('Prolitcam','Élevage et boutique, Bafoussam','2026/12/projet-prolitcam-elevage-bafoussam-912x1536.webp','https://prolitcam.com/'),
('Restaurant','Site vitrine et réservation','2026/09/Screenshot-2026-09-24-141734-1024x722.png',''),
('Agence immobilière','Catalogue immobilier','2026/09/Screenshot-2026-09-24-142207-1024x739.png',''),
('Boutique en ligne','Vente en ligne','2026/09/Screenshot-2026-09-24-142528-1024x618.png','')]
etapes=[('Vous nous parlez de votre activité','Un échange sur WhatsApp ou par téléphone suffit pour comprendre votre besoin.'),
('Vous recevez un devis clair','Vous savez ce qui est compris, le prix et le calendrier avant de commencer.'),
('Nous créons votre site','Vous suivez le travail et vous demandez vos corrections.'),
('Votre site est mis en ligne',"Nous restons disponibles après la livraison, selon la durée de support de votre offre.")]
faq=[('Combien coûte la création d’un site internet ?',"Nos offres commencent à 59 000 FCFA pour un site d'une page et à 119 000 FCFA pour un site vitrine. Le prix final dépend du nombre de pages et des fonctions dont vous avez besoin."),
('Combien de temps faut-il pour créer mon site ?',"Un site simple peut être prêt dès 7 jours. Le délai dépend du projet et de la rapidité avec laquelle nous recevons vos textes et vos photos."),
('Dois-je déjà avoir un nom de domaine et un hébergement ?',"Non. Ils sont inclus la première année dès l'offre Vitrine, et nous nous occupons de la configuration."),
('Puis-je modifier mon site après sa création ?',"Oui. Vous pourrez modifier vos textes, vos images et vos produits depuis votre espace d'administration. Nous pouvons aussi le faire pour vous."),
('Est-ce que mon site pourra apparaître sur Google ?',"Nous mettons en place les bases techniques qui aident Google à trouver votre site. Pour les recherches où il y a beaucoup de concurrence, nous proposons un travail de référencement en plus.")]
j=''.join
h=f'''<main class="cs">
<section class="cs-hero"><div class="cs-w cs-hg"><div>
<nav class="cs-fil" aria-label="Fil d'Ariane"><a href="https://dovasite.com/">Accueil</a> / <a href="{S}">Services</a> / <span>Création de site</span></nav>
<h1>Création de site internet au Cameroun</h1>
<p class="cs-in">Un site clair, rapide et facile à lire sur téléphone, pour que vos clients vous trouvent et vous contactent.</p>
<div class="cs-bt"><a class="cs-b" href="{WA}">Discuter sur WhatsApp</a><a class="cs-b cs-b2" href="#offres">Voir les offres</a></div>
<dl class="cs-f"><div><dt>Prix</dt><dd>dès 59 000 FCFA</dd></div><div><dt>Délai</dt><dd>dès 7 jours</dd></div><div><dt>Devis</dt><dd>sans engagement</dd></div></dl>
</div><div class="cs-vis"><img class="cs-gd" src="{U}{projets[1][2]}" alt="Site de Prolitcam sur ordinateur"><img class="cs-tel" src="TELEPHONE" alt="Site de Prolitcam sur téléphone"></div></div></section>
<section class="cs-w cs-s"><h2>Quel site vous faut-il ?</h2><p class="cs-c">Choisissez la ligne qui ressemble à votre besoin. En cas de doute, écrivez-nous, nous vous conseillons.</p>
<div class="cs-ty">{j(f'<a href="{l}"><h3>{a}</h3><p>{b}</p><b>{c}</b></a>' for a,b,c,l in types)}</div></section>
<section class="cs-w cs-s" id="offres"><h2>Nos offres de création de site</h2>
<div class="cs-of">{j(f'<article class="{"on" if p else ""}"><h3>{n}{"<em>Populaire</em>" if p else ""}</h3><p class="cs-pr"><small>À partir de</small>{x} <span>FCFA</span></p><p class="cs-ta">{t}</p><ul>{j(f"<li>{i}</li>" for i in l)}</ul><a class="cs-b{"" if p else " cs-b2"}" href="{WA}">Demander un devis</a></article>' for n,x,t,l,p in offres)}</div>
<p class="cs-no"><strong>Dans toutes les offres :</strong> affichage adapté au téléphone, bouton WhatsApp, certificat SSL, bases du référencement Google et support après la livraison. <a href="https://dovasite.com/tarif-de-creation-de-site-internet/">Voir le détail des tarifs</a></p></section>
<section class="cs-w cs-s"><h2>Des sites que nous avons créés</h2>
<div class="cs-pj">{j(f'<figure><div><img src="{U}{i}" alt="{a}"></div><figcaption><h3>{a}</h3><span>{b}</span>{f"<a href={l!r}>Voir le site</a>" if l else ""}</figcaption></figure>' for a,b,i,l in projets)}</div></section>
<section class="cs-w cs-s cs-et"><div><h2>Comment ça se passe</h2><p class="cs-c">Quatre étapes, du premier message à la mise en ligne.</p></div><ol>{j(f'<li><h3>{a}</h3><p>{b}</p></li>' for a,b in etapes)}</ol></section>
<section class="cs-w cs-s cs-av"><blockquote><p>« Dovasite a vraiment amélioré notre présence en ligne grâce à un site professionnel, moderne et parfaitement adapté à notre activité. »</p><footer>Eric Masofe <span>Avocat</span></footer></blockquote><blockquote><p>« Ils ont parfaitement compris les besoins de mon restaurant et ont créé un site moderne, professionnel et fidèle à ce que j’imaginais. »</p><footer>Martin Ngah <span>Cuisinier</span></footer></blockquote></section>
<section class="cs-w cs-s cs-et"><div><h2>Questions fréquentes</h2><p class="cs-c">Une autre question ? <a href="{WA}">Écrivez-nous sur WhatsApp.</a></p></div><div>{j(f'<details{" open" if k==0 else ""}><summary>{a}</summary><p>{b}</p></details>' for k,(a,b) in enumerate(faq))}</div></section>
<section class="cs-w cs-s"><div class="cs-fin"><div><h2>Parlons de votre site</h2><p>Dites-nous ce que vous faites. Nous vous indiquons l'offre qui convient et son prix.</p></div><a class="cs-b" href="{WA}">Discuter sur WhatsApp</a></div>
<p class="cs-li">Pour aller plus loin : <a href="{S}#seo">Référencement SEO</a><a href="{S}#design">Création de logo</a><a href="{S}#reseaux">Réseaux sociaux</a><a href="{S}#maintenance">Maintenance</a></p></section>
</main>'''
css='''.cs{--v:#CEF043;background:#1d1d1d;color:#d6d6d6;font:400 16px/1.65 Poppins,sans-serif;display:block}.cs *{box-sizing:border-box}
.cs-w{max-width:1400px;margin:auto;padding-left:40px;padding-right:40px}.cs-s{padding-top:110px}.cs>section:last-child{padding-bottom:110px}
.cs h1,.cs h2,.cs h3{font-family:Syne,sans-serif;color:#fff;margin:0;font-weight:600;text-wrap:balance}.cs h1{font-size:clamp(38px,4.6vw,66px);line-height:1.08}.cs h2{font-size:clamp(30px,3.4vw,46px);line-height:1.15}.cs h3{font-size:21px;line-height:1.3}
.cs p{margin:0}.cs h1,.cs h2,.cs h3,.cs dd,.cs-pr{font-variant-numeric:lining-nums}.cs a{color:var(--v)}.cs-c{margin-top:14px!important;max-width:56ch}
.cs-hero{background:radial-gradient(ellipse 70% 90% at 85% 20%,#1f4a2a,transparent),#0d120e;padding:80px 0 90px}.cs-hg{display:grid;grid-template-columns:1.05fr 1fr;gap:64px;align-items:center}
.cs-fil{font-size:14px;margin-bottom:22px;color:#b9c2ba}.cs-fil a{color:#b9c2ba;text-decoration:none}.cs-fil span{color:#fff}.cs-in{font-size:19px;margin-top:22px!important;max-width:44ch}
.cs-bt{display:flex;flex-wrap:wrap;gap:12px;margin-top:32px}.cs a.cs-b{display:inline-flex;align-items:center;justify-content:center;min-height:52px;padding:12px 26px;border-radius:40px;background:var(--v);border:1px solid var(--v);color:#111;font-weight:500;text-decoration:none;white-space:nowrap}.cs a.cs-b2{background:none;color:#fff}.cs a.cs-b:hover{background:#fff;border-color:#fff;color:#111}
.cs-f{display:flex;flex-wrap:wrap;gap:16px 40px;margin:40px 0 0}.cs-f dt{font-size:14px;color:#b9c2ba;font-weight:400}.cs-f dd{margin:2px 0 0;color:#fff;font:600 18px/1.3 Syne,sans-serif;font-variant-numeric:lining-nums}
.cs-vis{position:relative;padding:0 0 60px}.cs-vis img{display:block;width:100%;border-radius:18px}.cs-vis .cs-gd{aspect-ratio:16/9.6;object-fit:cover;object-position:top}.cs-vis .cs-tel{position:absolute;right:-6px;bottom:0;width:27%;aspect-ratio:9/16;object-fit:cover;object-position:top;border:6px solid #0d120e;border-radius:24px}
.cs-ty{margin-top:36px;border-top:1px solid #3a3a3a}.cs .cs-ty a{display:grid;grid-template-columns:300px 1fr auto;gap:24px;align-items:center;padding:24px 8px;border-bottom:1px solid #3a3a3a;color:#d6d6d6;text-decoration:none}.cs-ty b{color:var(--v);font-weight:500;white-space:nowrap}.cs-ty a:hover h3{color:var(--v)}
.cs-of{display:grid;grid-template-columns:repeat(4,1fr);gap:16px;margin-top:36px}.cs-of article{display:flex;flex-direction:column;background:#272727;border:1px solid #343434;border-radius:20px;padding:28px 24px}.cs-of .on{background:#16291b;border-color:var(--v)}.cs-of h3{display:flex;justify-content:space-between;align-items:center;gap:8px}.cs em{font:500 12px/1 Poppins,sans-serif;background:var(--v);color:#111;padding:6px 9px;border-radius:7px}
.cs-pr{font:600 34px/1.1 Syne,sans-serif;font-variant-numeric:lining-nums;color:#fff;margin-top:20px!important;white-space:nowrap}.cs-pr small{display:block;font:400 14px/1.6 Poppins,sans-serif;color:#b9c2ba}.cs-pr span{font-size:16px}.cs-ta{color:#fff;margin-top:14px!important;font-weight:500;min-height:3.3em}
.cs-of ul{list-style:none;margin:12px 0 26px;padding:0;font-size:15px;line-height:1.5}.cs-of li{padding:7px 0 7px 26px;position:relative}.cs-of li:before{content:"";position:absolute;left:2px;top:12px;width:12px;height:6px;border:solid var(--v);border-width:0 0 2px 2px;transform:rotate(-45deg)}.cs-of .cs-b{margin-top:auto}.cs-no{margin-top:24px!important}.cs-no strong{color:#fff;font-weight:500}
.cs-pj{display:grid;grid-template-columns:repeat(6,1fr);gap:28px 16px;margin-top:36px}.cs-pj figure{margin:0;grid-column:span 2}.cs-pj figure:nth-child(-n+2){grid-column:span 3}.cs-pj figure div{aspect-ratio:16/10;overflow:hidden;border-radius:18px;background:#272727}.cs-pj img{width:100%;height:100%;object-fit:cover;object-position:top;display:block}.cs .cs-pj figcaption{font-style:normal;color:#b9c2ba;font-size:15px;opacity:1;text-align:left;display:flex;flex-wrap:wrap;gap:2px 14px;align-items:baseline;margin-top:14px}.cs-pj figcaption a{margin-left:auto}
.cs-et{display:grid;grid-template-columns:1fr 1.5fr;gap:64px}.cs-et ol{list-style:none;counter-reset:e;margin:0;padding:0}.cs-et li{counter-increment:e;display:grid;grid-template-columns:52px 1fr;padding-bottom:30px}.cs-et li:before{content:counter(e);grid-row:span 2;font:600 24px/1.2 Syne,sans-serif;color:var(--v)}.cs-et li p{margin-top:6px}
.cs-av{display:grid;grid-template-columns:1fr 1fr;gap:16px}.cs blockquote{margin:0;border:0;background:#16291b;border-radius:20px;padding:40px;display:flex;flex-direction:column;justify-content:space-between;gap:28px}.cs blockquote p{font:500 24px/1.45 Syne,sans-serif;color:#fff}.cs blockquote footer{color:var(--v);font-weight:500}.cs blockquote footer span{color:#b9c2ba;font-weight:400;margin-left:8px}
.cs details{border-bottom:1px solid #3a3a3a;border-radius:0;padding:0}.cs summary{cursor:pointer;list-style:none;display:flex;justify-content:space-between;gap:20px;padding:22px 0;color:#fff;font:600 18px/1.4 Syne,sans-serif}.cs summary::-webkit-details-marker{display:none}.cs summary:after{content:"+";color:var(--v);font:400 26px/1 Poppins}.cs details[open] summary:after{content:"–"}.cs details p{padding:0 40px 24px 0}
.cs-fin{background:var(--v);border-radius:24px;padding:52px;display:flex;justify-content:space-between;align-items:center;gap:32px}.cs-fin h2,.cs-fin p{color:#111}.cs-fin p{margin-top:10px;max-width:52ch}.cs .cs-fin a.cs-b{background:#111;border-color:#111;color:#fff}.cs .cs-li{margin-top:28px;display:flex;flex-wrap:wrap;gap:8px 24px}
.cs a:focus-visible,.cs summary:focus-visible{outline:2px solid var(--v);outline-offset:3px}.cs [id]{scroll-margin-top:60px}
@media(max-width:1180px){.cs-of{grid-template-columns:1fr 1fr}.cs-ta{min-height:0}.cs .cs-ty a{grid-template-columns:220px 1fr auto}}
@media(max-width:860px){.cs-w{padding-left:20px;padding-right:20px}.cs-s{padding-top:76px}.cs-hero{padding:44px 0 60px}.cs-hg,.cs-et,.cs-av{grid-template-columns:1fr;gap:32px}.cs-av{gap:14px}.cs-in{font-size:17px}.cs-f{gap:14px 28px}.cs-bt .cs-b{flex:1 1 100%}
.cs .cs-ty a{grid-template-columns:1fr;gap:6px;padding:20px 0}.cs-of{grid-template-columns:1fr}.cs-pj,.cs-pj figure{display:block}.cs-pj figure+figure{margin-top:28px}.cs-vis{padding-bottom:40px}.cs-vis .cs-tel{right:0;width:30%}.cs blockquote{padding:28px 24px}.cs blockquote p{font-size:20px}.cs-fin{flex-direction:column;align-items:stretch;padding:32px 24px}}'''
json.dump({'html':h,'css':css},open(sys.argv[1],'w'),ensure_ascii=False)
