"""Ajoute à la maquette v2 les états du storyboard. Usage : storyboard-etats.py <v2.html> <sortie.html>"""
import sys,re
s=open(sys.argv[1],encoding='utf-8').read()
a1=re.search(r'\.hero\{[^}]*?url\((data:[^)]+)\)',s)[1]
prod=dict(re.findall(r'\["(data:[^"]+)","([^"]+)"',s)); by={v:k for k,v in prod.items()}
a0=re.search(r'\.pano\{[^}]*?url\((data:[^)]+)\)',s)[1]; ferme=re.search(r'\.cta\{[^}]*?url\((data:[^)]+)\)',s)[1]
css='''<style>
.hero{background:var(--navy)!important;overflow:hidden}.hero::before{z-index:1;opacity:var(--ov,1)}.hero>*{z-index:2}.hero>.zoom{position:absolute;inset:0;z-index:0;background:url(A1) right 32%/cover;transform-origin:74% 22%;transform:scale(var(--z,1))}
.choose{display:none}.tiles{z-index:3}.skip{position:absolute!important;right:20px;bottom:22px;background:#070d38cc;color:#fff;border-radius:10px;padding:10px 16px;font-size:14px;font-weight:600}
@media(min-width:1001px){.hero{height:100vh;border-radius:0 0 34px 34px}.hc{padding-block:60px 0}.hc>*{transition:none}.intro .tiles{visibility:hidden;height:0;margin:0}.intro{padding-top:80px}.sun{margin-top:0}
.hero.fin .hc{visibility:hidden}.hero>.choose{position:absolute}.hero.fin .choose{display:block;left:max(20px,calc(50% - 580px));top:27%;width:430px}.hero .opts{grid-template-columns:1fr;gap:14px}.choose h2{color:#fff}.hero.fin .skip{display:none}}
@media(max-width:1000px){.skip{display:none}}
.opts{display:grid;grid-template-columns:repeat(3,1fr);gap:16px;max-width:1000px;margin:22px auto 0}.opts button{font:600 19px Poppins;border:3px solid transparent;border-radius:18px;padding:18px;background:#fff;color:var(--navy);display:flex;gap:14px;align-items:center;cursor:pointer;text-align:left}.opts button[aria-selected=true]{background:var(--sun);border-color:var(--navy)}
#choix .box{display:grid;grid-template-columns:1fr 1.25fr;gap:28px;background:var(--cream);border-radius:28px;padding:22px;margin-top:24px}#choix .ph{border-radius:20px;min-height:400px;background:center/cover;color:#fff;display:flex;align-items:end;position:relative;overflow:hidden}#choix .ph::before{content:"";position:absolute;inset:0;background:linear-gradient(#0000 40%,#070d38ee)}#choix .ph div{position:relative;padding:24px}#choix .ph h3{font-size:25px}
#choix .opts{max-width:none;margin:28px 0 0}#choix .opts button{background:#fff;border-color:#dfe2ef}#choix .opts button[aria-selected=true]{background:var(--sun);border-color:var(--navy)}
.tri{display:grid;grid-template-columns:repeat(3,1fr);gap:14px}.tri .p{background:#fff}#choix .r{display:flex;flex-direction:column;justify-content:space-between;gap:18px}.step{display:flex;gap:16px;background:#fff;border-radius:16px;padding:18px;align-items:center}
.age{border:3px solid transparent;cursor:pointer}.age.on{background:var(--sun);border-color:var(--navy)}.age.on p{color:var(--deep)}.res.on~*{}.ages:has(.res.on) .pano .btn{display:none}.res{position:relative;z-index:1;display:none;grid-template-columns:1fr 1fr 1.7fr auto;gap:16px;align-items:end;background:#fff;border-radius:22px;padding:22px;margin-top:18px;box-shadow:0 14px 34px #0a145226}.res.on{display:grid}.res output{background:#e4f7d8;border-radius:14px;padding:12px 16px;font-size:14px;line-height:1.45}.res input,.res select{background:#fff;border-color:#8a91b0}
@media(max-width:680px){.hero>.zoom{background-size:auto 440px;background-position:84% 34px;background-repeat:no-repeat}#choix .ph::before{background:linear-gradient(#070d3833,#070d38f2 75%)}.top-vue .wa{display:none}#choix .box,.res{grid-template-columns:minmax(0,1fr)}#choix .opts{gap:8px}#choix .opts button{flex-direction:column;font-size:14px;padding:12px 4px;text-align:center;gap:8px}#choix .ph{min-height:170px}#choix .tri{grid-template-columns:repeat(2,minmax(0,1fr))}#choix .tri .p:nth-child(3){display:none}#choix .box{padding:12px;gap:14px}.three{gap:8px;grid-template-columns:repeat(3,minmax(0,1fr))!important}.age{padding:14px 8px;text-align:center}.age b{font-size:22px}.age p{display:none}.age h3{font-size:13px;font-weight:500}.res .btn{width:100%}}
</style></head>'''.replace('A1',a1)
s=s.replace('</head>',css,1)
O=[('nourrir','sac','Nourrir'),('equiper','outil','Équiper'),('demarrer','plan','Démarrer')]
btn=lambda:'<div class="opts" role="tablist">'+''.join(f'<button role="tab" data-c="{k}" aria-selected="false"><span class="ic"><svg><use href="#{i}"/></svg></span>{t}</button>' for k,i,t in O)+'</div>'
s=s.replace('id="accueil">','id="accueil"><div class="zoom"></div>',1)
s=s.replace('<div class="w intro">','@@',1); i=s.index('@@'); j=s.rindex('</div>',0,i)
s=s[:j]+f'<div class="choose"><h2>Que voulez-vous faire ?</h2>{btn()}</div><a class="skip" href="#choix">Passer l\'animation</a>'+s[j:]
s=s.replace('@@','<div class="w intro">',1)
s=s.replace('<section class="s" id="produits">',f'<section class="s" id="choix" style="padding-bottom:0"><div class="w"><p class="sc">Votre besoin</p><h2>Que voulez-vous faire ?</h2>{btn()}<div class="box" id="box"></div></div></section><section class="s" id="produits">',1)
s=s.replace('Précisez la quantité et la date souhaitées : nous confirmons','Choisissez un âge et une quantité : nous confirmons')
s=s.replace('<div class="age">','<div class="age" data-a>')
k=s.index('<div class="pano"'); m=s.rindex('</div>',0,k)
s=s[:m]+'''<div class="res" id="res"><label>Type<select id="ty"><option>Chair</option><option>Pondeuses</option></select></label><label>Quantité<input id="qt" type="number" inputmode="numeric" min="1"></label><output id="ms"></output><a class="btn n" id="go2">Envoyer sur WhatsApp</a></div>'''+s[m:]
card=lambda n:f'<article class="p"><img src="{by[n]}" alt="{n}"><div><h3>{n}</h3><b>Prix sur demande</b><span class="btn">Commander</span></div></article>'
st=lambda i,t:f'<div class="step"><span class="ic"><svg><use href="#{i}"/></svg></span><h3>{t}</h3></div>'
P={'nourrir':(a0,'Nourrir mes animaux','Matières premières et additifs','<div class="tri">'+''.join(map(card,["Farine de poisson FUTURIS","Tourteau de palmiste","L-Lysine HCL 98 % CAFCO"]))+'</div>','Voir les matières premières'),
'equiper':(by['Mangeoire à trémie'],'Équiper mon élevage','Mangeoires, abreuvoirs, caisses, grillage','<div class="tri">'+''.join(map(card,["Mangeoire à trémie","Caisse de transport","Œufs frais"][:2]))+'</div>','Voir tout le matériel'),
'demarrer':(ferme,'Démarrer mon projet','Volailles, porcs ou lapins',st('plan','Étude et montage du projet')+st('outil','Installation du matériel')+st('conseil','Conseils et suivi'),'Parler de mon projet')}
ab=re.search(r'\.gal a|background-image:url\((data:[^)]+)\)',s[s.index('class="gal"'):])[1]
P['equiper']=(*P['equiper'][:3],P['equiper'][3].replace('</div></article></div>',f'</div></article><article class="p"><img src="{ab}" alt="Abreuvoir automatique"><div><h3>Abreuvoir automatique</h3><b>Prix sur demande</b><span class="btn">Commander</span></div></article></div>'),P['equiper'][4])
tpl=''.join(f'<template id="t-{k}"><div class="ph" style="background-image:url({v[0]})"><div><h3>{v[1]}</h3>{v[2]}</div></div><div class="r">{v[3]}<span class="btn n">{v[4]}</span></div></template>' for k,v in P.items())
js='''<script>{const q=x=>document.querySelector(x),qa=x=>document.querySelectorAll(x);
window.zoom=p=>{const h=q('.hero');h.style.setProperty('--z',1+.22*p);h.style.setProperty('--ov',1-.2*p);q('.hc').style.opacity=Math.max(0,1-p/.6);h.classList.toggle('fin',p>=1)};
window.pick=c=>{q('#box').innerHTML=q('#t-'+c).innerHTML;qa('[data-c]').forEach(b=>b.setAttribute('aria-selected',!b.closest('.hero')&&b.dataset.c===c))};pick('nourrir');
let age='';window.setAge=i=>{const e=qa('.age')[i];qa('.age').forEach(x=>x.classList.toggle('on',x===e));age=e.querySelector('b').textContent;q('#res').classList.add('on');msg()};
const msg=()=>{const t='Bonjour Prolitcam, je souhaite réserver des poussins. Type : '+q('#ty').value+'. Âge : '+age+'. Quantité : '+(q('#qt').value||'…')+'.';q('#ms').textContent=t;q('#go2').href='https://wa.me/237691464874?text='+encodeURIComponent(t)};q('#res').oninput=msg;
qa('[data-c]').forEach(b=>b.onclick=()=>pick(b.dataset.c));qa('.age').forEach((a,i)=>a.onclick=()=>setAge(i))}</script></body>'''
s=s.replace('</body>',tpl+js,1); open(sys.argv[2],'w',encoding='utf-8').write(s)
