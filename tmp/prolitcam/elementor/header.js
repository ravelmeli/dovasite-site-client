(()=>{
if(document.body.classList.contains('elementor-editor-active'))return;const top=document.querySelector('.pl-top');if(!top||top.dataset.ok)return;top.dataset.ok=1;
const links=[...top.querySelectorAll('.pl-nav a')],box=top.querySelector('.pl-menu details>div'),ul=top.querySelector('.pl-nav .elementor-icon-list-items');
if(box){const det=box.parentElement;for(const a of links){const c=document.createElement('a');c.href=a.getAttribute('href');c.textContent=a.textContent.trim();c.onclick=()=>det.open=false;box.append(c)}addEventListener('keydown',e=>{if(e.key==='Escape')det.open=false})}
if(ul&&matchMedia('(hover:hover) and (pointer:fine)').matches){const b=document.createElement('li');b.className='pl-nb';b.setAttribute('aria-hidden','true');ul.append(b);for(const a of links){const go=()=>{const l=a.closest('li');b.style.width=l.offsetWidth+'px';b.style.transform=`translateX(${l.offsetLeft}px)`;b.style.opacity=1};a.addEventListener('pointerenter',go);a.addEventListener('focus',go)}ul.addEventListener('pointerleave',()=>b.style.opacity=0)}
let last=scrollY,q=0;addEventListener('scroll',()=>{if(!q)q=requestAnimationFrame(()=>{q=0;const y=scrollY,o=box&&box.parentElement.open;top.classList.toggle('up',y>last&&y>500&&!o);last=y})},{passive:true});
})();
