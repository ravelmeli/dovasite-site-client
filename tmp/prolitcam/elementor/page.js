(()=>{
const B=document.body;if(B.classList.contains('elementor-editor-active')||window.plOK)return;window.plOK=1;
const NUM='237691464874',Q=(s,r=document)=>r.querySelector(s),A=(s,r=document)=>[...r.querySelectorAll(s)],wa=t=>'https://wa.me/'+NUM+'?text='+encodeURIComponent(t);
document.documentElement.classList.add('pljs');
const calm=matchMedia('(prefers-reduced-motion:reduce)').matches,small=matchMedia('(max-width:960px)'),mouse=matchMedia('(hover:hover) and (pointer:fine)').matches;
/* Apparitions */
const io=new IntersectionObserver(es=>{for(const e of es)if(e.isIntersecting){e.target.classList.add('on');io.unobserve(e.target)}},{rootMargin:'0px 0px -8% 0px'});for(const e of A('.pl-rv,.pl-cl'))io.observe(e);
/* Menu du téléphone : reprend les liens du menu principal */
const mb=Q('.pl-menu details>div'),top=Q('.pl-top');
if(mb){for(const a of A('.pl-nav a')){const c=document.createElement('a');c.href=a.getAttribute('href');c.textContent=a.textContent.trim();c.onclick=()=>mb.parentElement.open=false;mb.append(c)}}
/* Produits : bouton Commander et prix sur demande si aucun prix n'est saisi */
for(const li of A('.pl-prod li.product')){const t=Q('.woocommerce-loop-product__title',li),b=Q('a.button',li);if(!t)continue;const n=t.textContent.trim();
if(b){b.textContent='Commander';b.href=wa(`Bonjour Prolitcam, je souhaite commander : ${n}. Quantité : … Ville : …`);b.target='_blank';b.rel='noopener';b.setAttribute('aria-label','Commander : '+n)}
if(!Q('.price',li)){const p=document.createElement('span');p.className='price';p.textContent='Prix sur demande';t.after(p)}}
const place=()=>{for(const li of A('.pl-prod li.product')){const i=Q('img',li),b=Q('a.button',li);if(i&&b)b.style.top=(i.offsetTop+i.offsetHeight-60)+'px'}};place();addEventListener('load',place);addEventListener('resize',place);
/* Bandeau défilant */
const bd=Q('.pl-bd'),tr=Q('.pl-tr');if(bd&&tr&&!calm){for(const c of [...tr.children]){const k=c.cloneNode(true);k.setAttribute('aria-hidden','true');k.removeAttribute('id');tr.append(k)}
const p=document.createElement('button');p.type='button';p.className='pl-bp';p.textContent='❚❚';p.setAttribute('aria-label','Mettre le défilement en pause');p.onclick=()=>{const o=bd.classList.toggle('off');p.textContent=o?'▶':'❚❚';p.setAttribute('aria-label',o?'Relancer le défilement':'Mettre le défilement en pause')};bd.append(p)}
/* Textes géants */
const mq=A('.pl-mq .elementor-widget');for(const e of mq){const h=Q('.elementor-heading-title',e);if(!h)continue;const t=h.textContent.trim();h.textContent='';for(let i=0;i<3;i++){const s=document.createElement('span');s.textContent=t;if(i)s.setAttribute('aria-hidden','true');h.append(s)}}
/* Poussins */
const ages=A('.pl-a3 button'),ty=Q('#pl-ty'),qt=Q('#pl-qt'),ms=Q('#pl-ms'),rs=Q('.pl-rs a');
if(ages.length&&ty&&qt&&ms&&rs){const maj=()=>{const g=Q('b',ages.find(x=>x.getAttribute('aria-pressed')==='true')).textContent,t=`Bonjour Prolitcam, je souhaite réserver des poussins. Type : ${ty.value}. Âge : ${g}. Quantité : ${qt.value||'…'}.`;ms.textContent=t;rs.href=wa(t)};
for(const g of ages)g.onclick=()=>{for(const x of ages)x.setAttribute('aria-pressed',x===g);maj()};ty.oninput=qt.oninput=maj;maj()}
/* Formulaire : ouvre WhatsApp, rien n'est enregistré sur le site */
document.addEventListener('submit',e=>{const f=e.target;if(!f.closest||!f.closest('.pl-form'))return;e.preventDefault();e.stopImmediatePropagation();const v=k=>(Q('#form-field-'+k,f)||{}).value||'';window.open(wa(`Bonjour Prolitcam, je suis ${v('nom')} (${v('ville')}). Besoin : ${v('besoin')}. ${v('message')}`),'_blank','noopener')},true);
/* Galerie */
const sl=Q('.pl-sl');if(sl){sl.tabIndex=0;sl.setAttribute('role','region');sl.setAttribute('aria-label','Galerie');const go=d=>sl.scrollBy({left:d*440,behavior:calm?'auto':'smooth'});const p=Q('#pl-pv'),n=Q('#pl-nx');if(p)p.onclick=()=>go(-1);if(n)n.onclick=()=>go(1);
if(mouse){let dn=null;sl.addEventListener('dragstart',e=>e.preventDefault());sl.onpointerdown=e=>{if(e.pointerType==='mouse'){dn=[e.clientX,sl.scrollLeft];sl.classList.add('drag');sl.setPointerCapture(e.pointerId)}};sl.onpointermove=e=>{if(dn)sl.scrollLeft=dn[1]-(e.clientX-dn[0])};sl.onpointerup=sl.onpointercancel=()=>{dn=null;sl.classList.remove('drag')}}}
/* Défilement */
const px=A('.pl-px'),im=Q('.pl-im'),fill=Q('.pl-fill>.elementor-widget-container'),up=Q('.pl-up'),bar=Q('.pl-wa'),cta=Q('.pl-cta');let last=0,q=0;
const tick=()=>{q=0;const y=scrollY,H=innerHeight,M=Math.max(1,document.documentElement.scrollHeight-H);if(top)top.classList.toggle('up',y>last&&y>500);last=y;if(up){up.style.setProperty('--pg',y/M*100+'%');up.classList.toggle('on',y>H)}if(bar&&cta)bar.classList.toggle('on',cta.getBoundingClientRect().bottom<0);if(calm)return;
if(!small.matches){if(im&&y<H*1.2)im.style.transform=`translateY(${y*.12}px)`;px.forEach((e,i)=>{const r=e.parentElement.getBoundingClientRect();if(r.bottom>0&&r.top<H)e.style.transform=`translateY(${(r.top+r.height/2-H/2)*-(i?.16:.1)}px)`})}
mq.forEach((e,i)=>{const r=e.parentElement.getBoundingClientRect();if(r.bottom>0&&r.top<H){const p=(H-r.top)/(H+r.height);e.style.transform=`translateX(${i?-22+p*22:-p*22}%)`}});
if(fill){const r=fill.getBoundingClientRect();if(r.bottom>0&&r.top<H)fill.style.backgroundPositionY=r.top/H*100+'%'}};
addEventListener('scroll',()=>{if(!q)q=requestAnimationFrame(tick)},{passive:true});tick();
/* Effets de souris, ordinateur seulement */
if(mouse){const ul=Q('.pl-nav .elementor-icon-list-items');if(ul){const b=document.createElement('li');b.className='pl-nb';b.setAttribute('aria-hidden','true');ul.append(b);for(const a of A('a',ul)){const go=()=>{const l=a.closest('li');b.style.width=l.offsetWidth+'px';b.style.transform=`translateX(${l.offsetLeft}px)`;b.style.opacity=1};a.addEventListener('pointerenter',go);a.addEventListener('focus',go)}ul.addEventListener('pointerleave',()=>b.style.opacity=0)}}
if(mouse&&!calm){const cu=Q('.pl-cu'),mv=[[im,-16],...A('.pl-card .elementor-widget-image').map(e=>[e,16]),[Q('.pl-v .elementor-widget-container'),22]].filter(x=>x[0]);let mx=0,my=0,f=0;
addEventListener('pointermove',e=>{mx=e.clientX;my=e.clientY;if(!f)f=requestAnimationFrame(()=>{f=0;const x=mx/innerWidth-.5,y=my/innerHeight-.5;for(const [m,k] of mv)m.style.translate=`${(x*k).toFixed(1)}px ${(y*k).toFixed(1)}px`;if(cu)cu.style.transform=`translate(${mx}px,${my}px)`})},{passive:true});
if(cu){for(const [s,t] of [['.pl-sl','Glisser'],['.pl-lire','Lire']])for(const z of A(s)){z.addEventListener('pointerenter',()=>{cu.textContent=t;cu.classList.add('on')});z.addEventListener('pointerleave',()=>cu.classList.remove('on'))}addEventListener('scroll',()=>cu.classList.remove('on'),{passive:true})}
for(const b of A('.pl-btn:not(.pl-wa),.pl-ar button')){b.addEventListener('pointermove',e=>{const r=b.getBoundingClientRect();b.style.translate=`${((e.clientX-r.left-r.width/2)*.22).toFixed(1)}px ${((e.clientY-r.top-r.height/2)*.3).toFixed(1)}px`});b.addEventListener('pointerleave',()=>b.style.translate='')}}
})();
