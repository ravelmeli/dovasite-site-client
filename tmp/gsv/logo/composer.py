import json
P=json.load(open('traces.json'))
DEF='''<defs><linearGradient id="b" gradientUnits="userSpaceOnUse" x1="250" y1="60" x2="80" y2="600"><stop offset="0" stop-color="#012F86"/><stop offset="1" stop-color="#0050BE"/></linearGradient><linearGradient id="b2" gradientUnits="userSpaceOnUse" x1="350" y1="880" x2="800" y2="690"><stop offset="0" stop-color="#022A7E"/><stop offset="1" stop-color="#0060DC"/></linearGradient><linearGradient id="v" gradientUnits="userSpaceOnUse" x1="0" y1="430" x2="0" y2="610"><stop offset="0" stop-color="#48B510"/><stop offset="1" stop-color="#0A9A25"/></linearGradient><linearGradient id="j" gradientUnits="userSpaceOnUse" x1="0" y1="430" x2="0" y2="610"><stop offset="0" stop-color="#FFC805"/><stop offset="1" stop-color="#FEB904"/></linearGradient></defs>'''
def p(k,c,o=''): return f'<path fill="{c}" fill-rule="evenodd" d="{P[k]}"{o}/>'
def anneau(): return p('anneau_bleu','url(#b)')+p('anneau_vert','#46B411')+p('anneau_jaune','#FFC505')
def avion(n=False): return p('avion_fond','#0B2A63' if n else '#fff')+p('avion','#fff' if n else '#022369')+p('avion_clair','#B9CBF0' if n else '#0A4BAE')
def lettres(n=False): return p('G','#fff' if n else '#01318F')+p('S','url(#v)')+p('V','url(#j)')
def bas(n=False,slogan=True):
    c='#fff' if n else '#0E3182'; return p('texte',c)+((p('trait','#2BA02B')+p('slogan',c)+p('etoiles','#2A9320')) if slogan else '')
def svg(vb,c,t): w,h=vb[2],vb[3]; return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb[0]} {vb[1]} {w} {h}" role="img" aria-label="{t}">{DEF}{c}</svg>'
disque='<circle cx="455" cy="458" r="424" fill="#fff"/>'
T='GSV Business Solutions'; S={}
# 1 : fidèle
S['1-complet']=svg((45,20,820,876),anneau()+p('globe','#0E2F7C')+avion()+lettres()+bas(),T)
S['1-complet-sombre']=svg((17,20,876,876),'<circle cx="455" cy="458" r="436" fill="#fff"/>'+anneau()+p('globe','#0E2F7C')+avion()+lettres()+bas(),T)
# emblème : anneau + globe + avion agrandis au centre
def embl(simple=False): 
    g='' if simple else p('globe','#0E2F7C')
    k=1.42 if simple else 1.3; cx,cy=(433,220) if simple else (453,260)
    return anneau()+f'<g transform="translate(455 458) scale({k}) translate({-cx} {-cy})">{g}{avion()}</g>'
def horiz(n):
    d='<circle cx="455" cy="458" r="436" fill="#fff"/>' if n else ''
    return svg((17,20,2258,876),d+embl()+f'<g transform="translate(960 458) scale(2) translate(-143 -551)">{lettres(n)}{bas(n,False)}</g>',T)
S['2-horizontal']=horiz(0); S['2-horizontal-sombre']=horiz(1)
# 3 : lettres et avion, sans anneau
def compact(n): return svg((135,105,665,575),(p('globe','#9DB4E4' if n else '#0E2F7C'))+avion(n)+lettres(n)+bas(n,False),T)
S['3-compact']=compact(0); S['3-compact-sombre']=compact(1)
S['4-icone']=svg((45,20,820,876),embl(True),T); S['4-icone-sombre']=svg((17,20,876,876),'<circle cx="455" cy="458" r="436" fill="#fff"/>'+embl(True),T)
for k,v in S.items(): open(k+'.svg','w').write(v); print(k,len(v)//1024,'Ko')
# favicons
nuit='<rect width="512" height="512" rx="112" fill="#0B2A63"/>'
def av(cx,cy,k,f): return f'<g transform="translate({cx} {cy}) scale({k}) translate(-433 -220)">{f}</g>'
F={}
F['favicon-A']=svg((23,26,864,864),'<circle cx="455" cy="458" r="432" fill="#fff"/>'+anneau()+av(455,458,1.5,avion()),T)
F['favicon-B']=svg((0,0,512,512),nuit+av(256,196,.93,p('avion_fond','#fff'))+'<path d="M62 398Q270 420 452 262Q300 470 62 398Z" fill="#46B411"/><path d="M120 442Q300 458 432 336Q318 500 120 442Z" fill="#FFC505"/>',T)
F['favicon-C']=svg((0,0,512,512),nuit+'<g transform="translate(256 226) scale(1.75) translate(-249 -520)">'+p('G','#fff')+'</g><rect x="72" y="416" width="176" height="34" rx="17" fill="#46B411"/><rect x="264" y="416" width="176" height="34" rx="17" fill="#FFC505"/>',T)
for k,v in F.items(): open(k+'.svg','w').write(v)
