<?php
/**
 * Plugin Name: Dovasite, méga menu
 * Description: Ouvre le modèle Elementor « Méga menu Services » sous « Services ». Supprimer ce fichier retire le menu. Aperçu avant activation : ?dvmenu=1
 */
if (!defined('ABSPATH')) { exit; }
function dv_menu_actif() {
    if (is_admin() || !get_option('dv_menu_modele')) { return false; }
    if (!get_option('dv_menu_actif') && !isset($_GET['dvmenu'])) { return false; }
    return true;
}
add_action('wp_head', function () {
    if (!get_option('dv_menu_modele')) { return; }
    // Mode caché : rien ne change pour les visiteurs, la partie « Tous nos services » reste masquée.
    if (!dv_menu_actif() && !isset($_GET['elementor-preview'])) { echo '<style>.dvs{display:none!important}</style>'; return; } ?>
<style id="dv-menu-css">
#dvm-w{position:fixed;z-index:9998;left:50%;top:132px;width:min(1240px,calc(100vw - 40px));transform:translate(-50%,10px);opacity:0;visibility:hidden;transition:opacity .2s,transform .2s,visibility .2s}
#dvm-w.ouvert{opacity:1;visibility:visible;transform:translate(-50%,0)}
#dvm-w:before{content:"";position:absolute;left:0;right:0;bottom:100%;height:var(--pont,40px)}
.dvm.e-con{--v:#CEF043;--c:#232a23;display:block;background:#171c17;border:1px solid #344036;border-radius:30px;padding:28px;box-shadow:0 30px 80px #000a;color:#fff;font-family:Poppins,sans-serif;max-height:calc(100vh - 150px);overflow:auto;scrollbar-width:thin;scrollbar-color:#465247 transparent}
.dvm .e-con{padding:0;margin:0;min-height:0;width:100%;--width:100%}
.dvm .elementor-widget{margin:0;width:100%;max-width:100%}
.dvm .dvm-in.e-con{display:grid;grid-template-columns:330px minmax(0,1fr);gap:28px;min-height:412px;align-items:stretch}
.dvm ul.elementor-icon-list-items{list-style:none;margin:0;padding:0;display:grid;gap:8px}
.dvm .elementor-icon-list-items .elementor-icon-list-item{margin:0;padding:0;display:block;width:100%}
.dvm .elementor-icon-list-item:before,.dvm .elementor-icon-list-item:after{display:none}
.dvm .elementor-icon-list-item>a{display:flex;align-items:center;gap:12px;text-decoration:none;border-radius:14px;background:var(--c);color:#fff;transition:background .2s,color .2s;width:100%;box-sizing:border-box}
.dvm .elementor-icon-list-item>a>.elementor-icon-list-text{color:inherit!important;font:inherit!important;padding:0;flex:1;display:flex;align-items:center;justify-content:space-between;gap:12px}
.dvm .dvm-cats{padding-right:28px;border-right:1px dashed #465247}
.dvm .dvm-cats .elementor-icon-list-item>a{min-height:62px;padding:10px 18px;border-radius:16px;font:600 16px/1.25 Syne,sans-serif}
.dvm .dvm-cats .elementor-icon-list-icon{width:24px;flex:none;display:flex;justify-content:center;padding:0;margin:0}
.dvm .dvm-cats .elementor-icon-list-icon i{color:var(--v);font-size:18px;width:auto}.dvm .dvm-cats .elementor-icon-list-icon svg{fill:var(--v);width:19px;height:19px}
.dvm .dvm-cats .elementor-icon-list-text:after{content:"→";opacity:0;transform:translateX(-6px);transition:.2s}
.dvm .dvm-cats .on>a{background:var(--v);color:#111}.dvm .dvm-cats .on>a i{color:#111}.dvm .dvm-cats .on>a svg{fill:#111}.dvm .dvm-cats .on .elementor-icon-list-text:after{opacity:1;transform:none}
.dvm .dvm-pans.e-con{display:block}
.dvm .dvm-pan.e-con{display:none;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:24px;align-items:start}
.dvm .dvm-pan.on.e-con{display:grid;animation:dvmIn .3s ease}
@keyframes dvmIn{from{opacity:0;transform:translateY(8px)}}
.dvm .dvm-col.e-con{display:block}
.dvm .elementor-widget.dvm-t{margin-bottom:12px}.dvm .dvm-t .elementor-heading-title{font:700 13px/1.1 Syne,sans-serif;color:var(--v);margin:0}
.dvm .elementor-widget.dvm-t2{margin-top:16px}.dvm .dvm-col .dvm-tags:last-child{margin-bottom:0}
[id^=projet-],#realisations{scroll-margin-top:150px}
.dvm .dvm-l .elementor-icon-list-icon,.dvm .dvm-tags .elementor-icon-list-icon{display:none}
.dvm .dvm-l .elementor-icon-list-item>a{min-height:46px;padding:8px 18px;font:400 15px/1.4 Poppins,sans-serif}
.dvm .elementor-icon-list-item>a:hover{background:#324034}.dvm .dvm-cats .on>a:hover{background:var(--v)}
.dvm .dvm-l b{flex:none;background:#CEF04322;color:var(--v);font-weight:500;font-size:12.5px;padding:4px 9px;border-radius:8px;white-space:nowrap}
.dvm .elementor-widget.dvm-tags{margin-bottom:12px}.dvm .dvm-tags ul.elementor-icon-list-items{display:flex;flex-wrap:wrap}
.dvm .dvm-tags .elementor-icon-list-items .elementor-icon-list-item{width:auto}.dvm .dvm-tags .elementor-icon-list-item>a{background:none;border:1px solid #56655a;border-radius:10px;padding:7px 12px;font:400 13.5px/1.3 Poppins,sans-serif}
.dvm .dvm-tags b{color:var(--v);font-weight:500;margin-left:5px;white-space:nowrap}
.dvm .dvm-tags .elementor-icon-list-item>a:hover{border-color:var(--v);color:var(--v);background:none}
.dvm .dvm-def.e-con{display:block;height:296px;overflow:hidden;border-radius:16px}
.dvm .dvm-rail.e-con{display:block;animation:dvmRail 28s linear infinite}.dvm .dvm-def:hover .dvm-rail{animation-play-state:paused}
.dvm .dvm-rail .elementor-widget-image{padding-bottom:12px}.dvm .dvm-rail a{display:block}.dvm .dvm-rail img{width:100%;aspect-ratio:16/10;height:auto;object-fit:cover;object-position:top;border-radius:16px;display:block}
@keyframes dvmRail{to{transform:translateY(-50%)}}
.dvm .dvm-cta.e-con{display:block;background:var(--v);border-radius:18px;padding:22px}
.dvm .dvm-ct .elementor-heading-title{font:700 20px/1.25 Syne,sans-serif;color:#111;margin:0 0 8px}.dvm .dvm-cta p{margin:0 0 16px;font:400 14.5px/1.55 Poppins,sans-serif;color:#111}
.dvm .dvm-cta .elementor-button{background:#111;color:#fff;border-radius:40px;padding:13px 20px;font:500 14.5px/1.2 Poppins,sans-serif}.dvm .dvm-cta .elementor-button:hover{background:#2b332b}
#dvm-w a:focus-visible,.dvm-mb button:focus-visible{outline:2px solid #fff;outline-offset:2px}
.wpr-nav-menu .menu-item-1616>a>span:first-child:after{content:"";display:inline-block;width:7px;height:7px;margin-left:9px;border:solid currentColor;border-width:0 2px 2px 0;transform:translateY(-3px) rotate(45deg);transition:transform .2s}
.wpr-nav-menu .menu-item-1616.dv-ouvert>a{color:#CEF043}.wpr-nav-menu .menu-item-1616.dv-ouvert>a>span:first-child:after{transform:translateY(1px) rotate(225deg)}
.elementor-editor-active .dvm .dvm-pan.e-con{display:grid;margin-bottom:28px}.elementor-editor-active .dvm.e-con{max-height:none}.elementor-editor-active .dvm .dvm-rail.e-con{animation:none}
.dvs .dvs-grille.e-con{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,290px),1fr));gap:16px;padding:0}
.dvs h2.elementor-heading-title{margin-bottom:14px;line-height:1.15}.dvs h4.elementor-heading-title{line-height:1.25}
@media(min-width:1000px){.dvs .dvs-grille.e-con:has(>:nth-child(5)){grid-template-columns:repeat(6,minmax(0,1fr))}.dvs .dvs-grille:has(>:nth-child(5))>*{grid-column:span 2}.dvs .dvs-grille:has(>:nth-child(5))>:nth-child(n+4){grid-column:span 3}}
.dvs .dvs-carte.e-con{display:flex;flex-direction:column;gap:0;background:#272727;border:1px solid #343434;border-radius:20px;padding:26px;transition:border-color .2s;scroll-margin-top:170px}.dvs .dvs-carte.e-con:hover,.dvs .dvs-carte.e-con:target{border-color:#CEF043}
.dvs .dvs-carte .elementor-widget{margin-bottom:10px}.dvs .dvs-carte p{margin:0}.dvs .dvs-carte .elementor-widget{width:100%}.dvs .dvs-prix .elementor-heading-title{line-height:1.4}.dvs .dvs-carte .elementor-widget.dvs-prix{margin:auto 0 0;padding-top:8px}
.dvm .dvm-l em{font:500 12px/1 Poppins,sans-serif;background:var(--v);color:#111;padding:5px 8px;border-radius:7px;margin-right:auto}
.dvm .dvm-avis.e-con{display:block;background:var(--c);border-radius:18px;padding:24px}.dvm .dvm-avis p{margin:0 0 16px;font:400 16px/1.6 Poppins,sans-serif;color:#fff}
.dvm .dvm-an .elementor-heading-title{font:600 15px/1.3 Syne,sans-serif;color:var(--v);margin:0}.dvm .dvm-an span{display:block;font:400 13.5px/1.5 Poppins,sans-serif;color:#c3ccc4}
.dvm .dvm-dep.e-con{display:flex;flex-direction:row;align-items:center;gap:20px;margin-top:20px;padding-top:20px;border-top:1px dashed #465247}
.dvm .elementor-widget.dvm-dt,.dvm .elementor-widget.dvm-dl{width:auto;flex:none}.dvm .dvm-dt .elementor-heading-title{font:700 17px/1.2 Syne,sans-serif;color:#fff;margin:0}
.dvm .dvm-dl .elementor-icon-list-icon{display:none}.dvm .dvm-dl ul.elementor-icon-list-items{display:flex;flex-wrap:wrap;gap:10px}.dvm .dvm-dl .elementor-icon-list-items .elementor-icon-list-item{width:auto}
.dvm .dvm-dl .elementor-icon-list-item>a{background:none;border:1px solid var(--v);border-radius:40px;padding:10px 18px;font:500 14.5px/1.3 Poppins,sans-serif}.dvm .dvm-dl .elementor-icon-list-item>a:hover{background:var(--v);color:#111}
.dvm-mb p{margin:4px 0 8px;font:700 15px/1.3 Syne,sans-serif;color:#CEF043}.dvm-mb .dvm-md{display:grid;gap:8px;margin:0 0 14px}.dvm-mb .dvm-md a{margin:0;background:none!important;border:1px solid #CEF043}.dvm-mb div em{font:500 11px/1 Poppins,sans-serif;background:#CEF043;color:#111;padding:4px 6px;border-radius:6px;margin-right:auto}
@media(max-width:1180px){.dvm .dvm-in.e-con{grid-template-columns:270px minmax(0,1fr);gap:20px}.dvm .dvm-cats{padding-right:20px}.dvm .dvm-pan.on.e-con{grid-template-columns:1fr}.dvm .dvm-pan .dvm-col+.dvm-col:has(.dvm-def){display:none}}
@media(max-width:767px){#dvm-w{display:none}}
@media(prefers-reduced-motion:reduce){.dvm .dvm-rail.e-con,.dvm .dvm-pan.on.e-con{animation:none}#dvm-w{transition:none}}
.dv-li{position:relative}.dv-plus{position:absolute!important;right:4px;top:4px;width:44px;height:40px;background:none!important;border:0!important;color:#fff!important;font-size:24px!important;line-height:1!important;padding:0!important;cursor:pointer}
.wpr-mobile-mega-menu-wrap:has(.dvm-mb){overflow-x:hidden!important;overflow-y:auto!important;max-height:100dvh;padding-bottom:120px!important;overscroll-behavior:contain;-webkit-overflow-scrolling:touch}.wpr-active-menu-item~.dv-plus{color:#111!important}
.dvm-mb{padding:6px 0 10px}.dvm-mb[hidden],.dvm-mb div[hidden]{display:none}
.dvm-mb button{display:flex;justify-content:space-between;align-items:center;gap:10px;width:100%;min-height:52px;margin:0 0 8px;padding:10px 16px;border:0;border-radius:14px;background:#333b33;color:#fff;font:600 15px/1.25 Syne,sans-serif;text-align:left;cursor:pointer}
.dvm-mb button:after{content:"+";font-size:20px;line-height:1}.dvm-mb button[aria-expanded=true]{background:#CEF043;color:#111}.dvm-mb button[aria-expanded=true]:after{content:"−"}
.dvm-mb div a,.dvm-mb nav a{display:flex!important;justify-content:space-between;align-items:center;gap:10px;min-height:46px;margin:0 0 6px 10px;padding:9px 14px!important;border-radius:12px;background:#2c322c!important;color:#fff!important;font:400 14.5px/1.35 Poppins,sans-serif!important;text-decoration:none}
.dvm-mb div b{flex:none;color:#CEF043;font-weight:500;font-size:12px;white-space:nowrap}
.dvm .dvm-cats .elementor-icon-list-item>a{min-height:54px;padding:8px 18px}
.dvm .dvm-cats small{display:block;font:400 13px/1.35 Poppins,sans-serif;opacity:.75;margin-top:1px}.dvm .dvm-cats .elementor-icon-list-text:has(small){display:grid;grid-template-columns:1fr auto;align-items:center}.dvm .dvm-cats .elementor-icon-list-text:has(small):after{grid-area:1/2/3/3}
.dvm .dvm-chat p{width:fit-content;max-width:86%;margin:0 0 10px;padding:11px 15px;border-radius:16px 16px 16px 4px;font:400 14.5px/1.45 Poppins,sans-serif;color:#fff;background:#333b33}.dvm .dvm-chat .r{margin-left:auto;background:var(--v);color:#111;border-radius:16px 16px 4px 16px}
.dvm .dvm-pan.on .dvm-chat p{animation:dvmIn .35s both}.dvm .dvm-pan.on .dvm-chat p:nth-child(2){animation-delay:.5s}.dvm .dvm-pan.on .dvm-chat p:nth-child(3){animation-delay:1.1s}.dvm .dvm-pan.on .dvm-chat p:nth-child(4){animation-delay:1.6s}
.dvm .dvm-note p{margin:4px 0 0;font:400 13px/1.4 Poppins,sans-serif;color:#aeb8af}
.dvm-mb button small{display:block;font:400 12.5px/1.3 Poppins,sans-serif;opacity:.8}
@media(min-width:1000px){.dvs .dvs-grille:has(>:nth-child(6))>:nth-child(n+4){grid-column:span 2}}
@media(prefers-reduced-motion:reduce){.dvm .dvm-pan.on .dvm-chat p{animation:none}}
</style>
<?php }, 99);
add_action('wp_footer', function () {
    if (!dv_menu_actif() || !class_exists('\Elementor\Plugin')) { return; }
    $e = \Elementor\Plugin::$instance;
    if ($e->preview->is_preview_mode()) { return; }
    $h = $e->frontend->get_builder_content_for_display((int) get_option('dv_menu_modele'), true);
    if (!$h) { return; }
    echo '<div id="dvm-w" role="region" aria-label="Services">' . $h . '</div>'; ?>
<script id="dv-menu-js">
(function(){var w=document.getElementById('dvm-w');if(!w)return;var cats=[].slice.call(w.querySelectorAll('.dvm-cats .elementor-icon-list-item')),pans=[].slice.call(w.querySelectorAll('.dvm-pan')),t,actif=null,li=null;
w.inert=true;var rail=w.querySelector('.dvm-rail');if(rail){[].slice.call(rail.children).forEach(function(c){var k=c.cloneNode(true);k.setAttribute('aria-hidden','true');[].forEach.call(k.querySelectorAll('a'),function(a){a.tabIndex=-1});rail.appendChild(k)})}
function choix(i){if(actif===i)return;actif=i;cats.forEach(function(c,n){c.classList.toggle('on',n===i)});pans.forEach(function(p,n){p.classList.toggle('on',n===i)})}choix(0);
cats.forEach(function(c,i){var a=c.querySelector('a'),d;c.addEventListener('mouseenter',function(){clearTimeout(d);d=setTimeout(function(){choix(i)},70)});c.addEventListener('mouseleave',function(){clearTimeout(d)});if(a){a.addEventListener('focus',function(){choix(i)});a.addEventListener('keydown',function(e){if(e.key==='ArrowRight'){var f=pans[i]&&pans[i].querySelector('a');if(f){e.preventDefault();f.focus()}}if(e.key==='ArrowDown'||e.key==='ArrowUp'){var n=cats[i+(e.key==='ArrowDown'?1:-1)];if(n){e.preventDefault();n.querySelector('a').focus()}}});var tc=false;a.addEventListener('touchstart',function(){tc=actif!==i},{passive:true});a.addEventListener('click',function(e){if(tc){e.preventDefault();tc=false;choix(i)}})}});
function ouvre(l){clearTimeout(t);if(li&&li!==l)li.classList.remove('dv-ouvert');li=l;var a=l.querySelector('a'),r=a.getBoundingClientRect(),b=r.bottom,p=l;while((p=p.parentElement)&&p!==document.body){var s=getComputedStyle(p);if(parseFloat(s.borderTopLeftRadius)>=40){b=p.getBoundingClientRect().bottom;break}}w.style.top=(b+6)+'px';w.style.setProperty('--pont',Math.max(8,b+6-r.bottom)+'px');w.firstElementChild&&(w.querySelector('.dvm').style.maxHeight='calc(100vh - '+(b+20)+'px)');w.inert=false;w.classList.add('ouvert');l.classList.add('dv-ouvert');a.setAttribute('aria-expanded','true')}
function ferme(){clearTimeout(t);w.classList.remove('ouvert');w.inert=true;if(li){li.classList.remove('dv-ouvert');li.querySelector('a').setAttribute('aria-expanded','false')}}
function tard(){clearTimeout(t);t=setTimeout(ferme,320)}
[].forEach.call(document.querySelectorAll('.wpr-nav-menu .menu-item-1616'),function(l){var a=l.querySelector('a');if(!a)return;a.setAttribute('aria-haspopup','true');a.setAttribute('aria-expanded','false');a.setAttribute('aria-controls','dvm-w');l.addEventListener('mouseenter',function(){clearTimeout(t);t=setTimeout(function(){ouvre(l)},90)});l.addEventListener('mouseleave',tard);
a.addEventListener('keydown',function(e){if(e.key==='ArrowDown'||e.key===' '){e.preventDefault();ouvre(l);setTimeout(function(){cats[0]&&cats[0].querySelector('a').focus()},60)}});var tc=false;a.addEventListener('touchstart',function(){tc=!w.classList.contains('ouvert')},{passive:true});a.addEventListener('click',function(e){if(tc){e.preventDefault();tc=false;ouvre(l)}})});
w.addEventListener('mouseenter',function(){clearTimeout(t)});w.addEventListener('mouseleave',tard);w.addEventListener('click',function(e){var a=e.target.closest('a');if(a&&!e.defaultPrevented)ferme()});
document.addEventListener('keydown',function(e){if(e.key==='Escape'&&w.classList.contains('ouvert')){var l=li;ferme();l&&l.querySelector('a').focus()}});document.addEventListener('click',function(e){if(w.classList.contains('ouvert')&&!w.contains(e.target)&&!(li&&li.contains(e.target)))ferme()});
var y0=0;window.addEventListener('scroll',function(){if(!w.classList.contains('ouvert')){y0=scrollY;return}if(Math.abs(scrollY-y0)>120)ferme()},{passive:true});
[].forEach.call(document.querySelectorAll('.wpr-mobile-nav-menu .menu-item-1616'),function(l){if(l.querySelector('.dvm-mb'))return;l.classList.add('dv-li');var b=document.createElement('button'),m=document.createElement('div');b.type='button';b.className='dv-plus';b.textContent='+';b.setAttribute('aria-label','Afficher les services');b.setAttribute('aria-expanded','false');m.className='dvm-mb';m.hidden=true;
var dl=w.querySelectorAll('.dvm-dl a');if(dl.length){var dt=document.createElement('p'),dd=document.createElement('nav');dt.textContent=w.querySelector('.dvm-dt').textContent.trim();dd.className='dvm-md';[].forEach.call(dl,function(a){var k=document.createElement('a');k.href=a.href;k.textContent=a.textContent.trim();dd.appendChild(k)});m.appendChild(dt);m.appendChild(dd)}
cats.forEach(function(c,i){var q=document.createElement('button'),d=document.createElement('div');q.type='button';q.innerHTML='<span>'+c.querySelector('.elementor-icon-list-text').innerHTML+'</span>';q.setAttribute('aria-expanded','false');d.hidden=true;[].forEach.call(pans[i]?pans[i].querySelectorAll('.dvm-col:first-child a,.dvm-aud a'):[],function(a){var k=document.createElement('a');k.href=a.href;k.innerHTML=a.querySelector('.elementor-icon-list-text').innerHTML;d.appendChild(k)});q.onclick=function(e){e.stopPropagation();var o=d.hidden;[].forEach.call(m.children,function(x){if(x.tagName==='DIV')x.hidden=true;else x.setAttribute('aria-expanded','false')});d.hidden=!o;q.setAttribute('aria-expanded',o)};m.appendChild(q);m.appendChild(d)});
b.onclick=function(e){e.preventDefault();e.stopPropagation();m.hidden=!m.hidden;b.textContent=m.hidden?'+':'−';b.setAttribute('aria-expanded',!m.hidden)};l.appendChild(b);l.appendChild(m)});
var O={'site-vitrine':1,'boutique-en-ligne':2,'site-portfolio':3,'application-web':4,'site-institutionnel':5};
// L'en-tête se fixe pendant le défilement et raccourcit la page : on recale après l'arrivée, sauf si la personne défile elle-même.
function cale(e){var fini=false,stop=function(){fini=true};['wheel','touchstart','keydown'].forEach(function(t){addEventListener(t,stop,{once:true,passive:true})});[0,900,1700].forEach(function(d){setTimeout(function(){var y=e.getBoundingClientRect().top-150;if(!fini&&Math.abs(y)>8)scrollTo({top:scrollY+y,behavior:'smooth'})},d)})}
function onglet(){var h=location.hash.slice(1),n=O[h];if(n){var q='.elementor-element-ba4b01a ',x=document.querySelector(q+'.wpr-tab[data-tab="'+n+'"]');if(!x)return;setTimeout(function(){x.click();setTimeout(function(){cale(document.querySelector(q+'.wpr-tab-content[data-tab="'+n+'"]')||x)},400)},350)}else{var c=h&&document.getElementById(h);if(c&&(c.closest('.dvs')||/^projet-/.test(h)))setTimeout(function(){cale(c)},350)}}
window.addEventListener('hashchange',onglet);if(document.readyState==='complete')onglet();else window.addEventListener('load',onglet);
if(/[?&]dvmenu=1/.test(location.search))[].forEach.call(document.querySelectorAll('a[href]'),function(a){if(a.hostname===location.hostname&&!/wp-|\.\w{3,4}$/.test(a.pathname)&&!/dvmenu/.test(a.search)){var u=new URL(a.href);u.searchParams.set('dvmenu','1');a.href=u.href}});
})();
</script>
<?php }, 5);
