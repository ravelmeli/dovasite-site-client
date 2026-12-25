"""Neuf articles programmés : python3 serie3.py <dossier de travail>. Écrit html/<n>.html et programmer.json"""
import json,os,re,sys,glob
from urllib.parse import quote
A=os.path.dirname(os.path.abspath(__file__))+'/';B='https://prolitcam.com';U=B+'/wp-content/uploads/2026/12/'
# n: titre, slug, vignette, texte alternatif, extrait, titre SEO, description SEO, mot-clé, date UTC (07:00 = 8 h au Cameroun)
J={1:("Combien coûte un élevage de 100 poulets de chair ?","cout-elevage-100-poulets-de-chair","cout-elevage-100-poulets","Main qui utilise une calculatrice à côté d'un carnet","Quantités, tableau à remplir et exemple de calcul : établissez votre propre budget pour 100 poulets de chair.","Combien coûte un élevage de 100 poulets de chair ?","Quantités, tableau de budget et calcul du coût de revient : la méthode pour estimer le coût d'un élevage de 100 poulets de chair chez vous.","élevage de 100 poulets de chair","2027-01-14"),
2:("Comment débuter un élevage de poules pondeuses au Cameroun ?","debuter-elevage-poules-pondeuses-cameroun","debuter-elevage-poules-pondeuses","Poules rousses sur la paille dans un poulailler","Poulettes, bâtiment, lumière, aliment et vente des œufs : les chiffres utiles pour débuter avec 100 poules.","Élevage de poules pondeuses au Cameroun : débuter","Poulettes ou poussins, surface, nids, lumière, aliment et vente des œufs : comment débuter un élevage de poules pondeuses au Cameroun.","élevage de poules pondeuses","2027-01-16"),
3:("Poussins de 1, 21 ou 45 jours : lesquels acheter ?","poussins-1-21-45-jours-lesquels-acheter","poussins-quel-age-choisir","Deux poussins au milieu d'œufs en cours d'éclosion","Prix, chauffage, risques et surveillance : choisissez l'âge des poussins qui convient à votre expérience.","Acheter des poussins : 1, 21 ou 45 jours ?","Prix, chauffage, pertes et surveillance : comparez les poussins de 1, 21 et 45 jours avant d'acheter et choisissez l'âge adapté à votre élevage.","acheter des poussins","2027-01-18"),
4:("Comment protéger ses poulets de la chaleur ?","proteger-poulets-chaleur","proteger-poulets-chaleur","Poules rousses vues de près dans un poulailler","Signes d'alerte, gestes d'urgence, eau, aération et repas : évitez les pertes pendant les journées très chaudes.","Protéger ses poulets de la chaleur : les bons gestes","Signes d'un coup de chaleur, gestes d'urgence, eau fraîche, aération et densité : comment protéger ses poulets de la chaleur.","protéger ses poulets de la chaleur","2027-01-20"),
5:("Comment vendre ses poulets plus vite et au bon prix ?","vendre-poulets-vite-bon-prix","vendre-poulets-bon-prix","Femme souriante qui tient un poulet dans un village","Clients, prix, commandes, WhatsApp et livraison : préparez la vente de vos poulets avant la fin du cycle.","Vendre ses poulets plus vite et au bon prix","Trouver des clients, fixer un prix, prendre des commandes sur WhatsApp et livrer sans perte : comment vendre ses poulets plus vite.","vendre ses poulets","2027-01-22"),
6:("Comment construire un poulailler simple et bien aéré ?","construire-poulailler-simple-aere","construire-poulailler-simple","Personne qui nourrit des poules devant un poulailler en bois","Emplacement, orientation, dimensions, grillage et toit : les règles d'un poulailler simple et adapté au climat.","Construire un poulailler simple et bien aéré","Emplacement, orientation, dimensions, muret, grillage et toit : les étapes pour construire un poulailler simple, sec et bien aéré au Cameroun.","construire un poulailler","2027-01-24"),
7:("Comment nettoyer et désinfecter un poulailler entre deux bandes ?","nettoyer-desinfecter-poulailler-entre-deux-bandes","nettoyer-desinfecter-poulailler","Brosse en bois à poils clairs","Vider, laver, sécher, désinfecter, attendre : les étapes dans le bon ordre, avec un exemple de calendrier.","Nettoyer et désinfecter un poulailler : les étapes","Retrait de la litière, lavage, séchage, désinfection et vide sanitaire : comment nettoyer et désinfecter un poulailler entre deux bandes.","désinfecter un poulailler","2027-01-26"),
8:("Comment débuter un élevage de poissons au Cameroun ?","debuter-elevage-poissons-cameroun","debuter-elevage-poissons-cameroun","Étang d'élevage de poissons vu du ciel","Tilapia ou silure, étang ou bac, eau, alevins et alimentation : les bases pour lancer votre pisciculture.","Élevage de poissons au Cameroun : comment débuter","Tilapia ou silure, étang ou bac, densité, alimentation et vente : les étapes pour débuter un élevage de poissons au Cameroun.","élevage de poissons au Cameroun","2027-01-28"),
9:("Élevage de poulets en saison des pluies : les précautions à prendre","elevage-poulets-saison-des-pluies","elevage-poulets-saison-des-pluies","Coq et poule devant une clôture en bois","Litière, aération, chaleur, aliment et maladies : préparez votre poulailler avant les premières grosses pluies.","Élevage de poulets en saison des pluies : précautions","Litière sèche, aération, chaleur des poussins, stockage de l'aliment et maladies : réussir son élevage de poulets en saison des pluies.","élevage de poulets en saison des pluies","2027-01-30")}
# Grille en div : le style du blog transforme tout <table> en cartes avec des étiquettes propres à l'article 7995
def table(L):
    R=[[ligne(c) for c in x.split(';')] for x in L];n=len(R[0]);g='1.1fr 1.6fr .8fr' if n==3 else '1.1fr 1fr 1fr 1fr'
    B='padding:10px 8px;border-right:1px solid #d9d8cc;border-bottom:1px solid #d9d8cc;min-width:0';o=''
    for r,x in enumerate(R):
        o+='<div role="row" style="display:contents">'+''.join(f'<div role="{"columnheader" if r==0 else "cell"}" style="{B}{";background:#f4f3ee" if r==0 else ""}">'+(f'<strong>{c}</strong>' if r==0 or j==0 else c)+'</div>' for j,c in enumerate(x))+'</div>'
    return f'<div role="table" style="display:grid;grid-template-columns:{g};margin:0 0 24px;border-top:1px solid #d9d8cc;border-left:1px solid #d9d8cc;font-size:clamp(12px,3.3vw,16px);line-height:1.4">{o}</div>'
wa=lambda m:'https://wa.me/237691464874?text='+quote(m)
G=set()
def img(n,a,w,h):G.add((n,a));return f'<img src="{U}{n}.webp" alt="{a}" width="{w}" height="{h}" loading="lazy" />'
def typo(s):
    s=re.sub(r'« ?',"«\u00a0",s);s=re.sub(r' ?»',"\u00a0»",s);s=re.sub(r' ([?!;:%])',"\u00a0\\1",s)
    return re.sub(r'(\d) (kg|m²|m|g|°C|cm|ml|litres|jours|heures|FCFA|sujets|poulets|poules|œufs|sacs)\b',"\\1\u00a0\\2",s).replace('3 °C',"3\u00a0°C")
def ligne(s):
    s=re.sub(r'\[([^\]]+)\]\((/[^)]+)\)',lambda m:f'<a href="{B}{m[2]}">{m[1]}</a>',s)
    s=re.sub(r'\[([^\]]+)\]\((https[^)]+)\)',r'<a href="\2" target="_blank" rel="noopener">\1</a>',s)
    p=re.split(r'(<[^>]+>)',re.sub(r'\*\*(.+?)\*\*',r'<strong>\1</strong>',s));return ''.join(x if x.startswith('<') else typo(x) for x in p)
def bloc(b):
    if b.startswith('[[sources|'):return '<p class="pl-src">Source : '+ligne(b[10:-2])+'</p>'
    if b.startswith('[['):
        p=b[2:-2].split('|');k=p.pop(0)
        if k=='fig':return f'<figure class="pl-fig">{img(p[0],p[1],1200,628)}<figcaption>{typo(p[2])}</figcaption></figure>'
        if k=='duo':return f'<figure class="pl-fig pl-duo">{img(p[0],p[1],800,600)}{img(p[2],p[3],800,600)}<figcaption>{typo(p[4])}</figcaption></figure>'
        if k=='table':return table(p)
        if k=='mini':return f'<div class="pl-appel pl-petit"><strong>{typo(p[0])}</strong> <a href="{wa(p[1])}">Écrire au 691 46 48 74</a></div>'
        if k=='appel':return f'<div class="pl-appel"><h2>{typo(p[0])}</h2><p>{typo(p[1])}</p><p class="pl-num"><a href="tel:+237691464874">691 46 48 74</a></p><p class="pl-bts"><a href="{wa(p[2])}">Demander un conseil</a> <a href="{wa("Bonjour Prolitcam, je souhaite acheter un produit : ")}">Acheter un produit</a></p></div>'
        raise SystemExit(k)
    if b.startswith('### '):return f'<h3>{typo(b[4:])}</h3>'
    if b.startswith('## '):return f'<h2>{typo(b[3:])}</h2>'
    if b.startswith('- '):
        L=[x[2:] for x in b.split('\n')];ol=all(re.match(r'(\*\*)?\d\. ?',x) for x in L)
        if ol:L=[re.sub(r'^(\*\*)?\d\. ?',lambda m:m[1] or '',x) for x in L];L=[re.sub(r'^\*\*\*\* ?','',x) for x in L]
        t='ol' if ol else 'ul';return f'<{t}>\n'+'\n'.join(f'<li>{ligne(x)}</li>' for x in L)+f'\n</{t}>'
    return ligne(b)
if __name__=='__main__':
    os.makedirs(A+'html',exist_ok=True);pub={'/reussir-demarrage-poussins-7-premiers-jours/','/materiel-debuter-100-poulets/','/fabriquer-aliment-equilibre-poulets-de-chair/','/debuter-elevage-porcs-cameroun/','/pourquoi-poules-pondent-moins/','/mycotoxines-proteger-aliments-moisissure/','/picage-poules-causes-solutions/','/tourteau-palmiste-porcs-volailles/','/conserver-transporter-oeufs-sans-casse/','/comment-reussir-elevage-poulets-de-chair-cameroun/','/comment-monter-projet-elevage-cameroun/','/quel-elevage-plus-rentable-cameroun/'};out=[]
    for n,(t,s,v,al,ex,st,sd,k,d) in J.items():
        x='\n\n'.join(bloc(b.strip()) for b in re.sub(r'^(#{2,3} .+)\n(?!\n)',r'\1\n\n',open(glob.glob(f'{A}{n}-*.md')[0]).read().strip(),flags=re.M).split('\n\n'))
        for l in re.findall(re.escape(B)+r'(/[^"]+)"',x):
            if not l.startswith(('/products/','/wp-content/')):assert l in pub,(n,l)
        assert '**' not in x and '[[' not in x and '](' not in x,n
        G.add((v,al));pub.add(f'/{s}/');open(f'{A}html/{n}.html','w').write(x)
        if len(st)>60 or len(sd)>160:print('long',n,len(st),len(sd))
        out.append(dict(t=typo(t),s=s,img=v,alt=al,e=typo(ex),st=st,sd=sd,k=k,d=d+' 07:00:00',c=x))
    imgs=dict(G);d=json.dumps({'a':out,'i':imgs},ensure_ascii=False);assert 'PLJSON' not in d
    code="$in = json_decode(<<<'PLJSON'\n"+d+"\nPLJSON, true);\n"+r'''if (!is_array($in)) { return 'JSON illisible'; } require_once ABSPATH . 'wp-admin/includes/image.php'; $u = wp_get_upload_dir(); $o = [];
foreach ($in['a'] as $x) { if (get_page_by_path($x['s'], OBJECT, 'post')) { return 'Article deja present : ' . $x['s'] . ', rien modifie'; } if (strtotime($x['d'] . ' UTC') < time()) { return 'Date passee'; } }
foreach ($in['i'] as $n => $alt) { if (!is_file($u['basedir'] . '/2026/12/' . $n . '.webp')) { return 'Image absente ' . $n; } }
add_filter('wp_editor_set_quality', function () { return 68; });
foreach ($in['i'] as $n => $alt) { $f = $u['basedir'] . '/2026/12/' . $n . '.webp'; $url = $u['baseurl'] . '/2026/12/' . $n . '.webp'; $id = attachment_url_to_postid($url); if (!$id) { $id = wp_insert_attachment(['post_mime_type' => 'image/webp', 'post_title' => $n, 'post_status' => 'inherit', 'guid' => $url], $f, 0, true); if (is_wp_error($id)) { return $id->get_error_message(); } wp_update_attachment_metadata($id, wp_generate_attachment_metadata($id, $f)); update_post_meta($id, '_wp_attachment_image_alt', $alt); } $ids[$n] = $id; }
foreach ($in['a'] as $x) { $c = $x['c']; foreach ($ids as $n => $a) { $c = str_replace('/' . $n . '.webp"', '/' . $n . '.webp" class="wp-image-' . $a . '"', $c); } $id = wp_insert_post(['post_type' => 'post', 'post_title' => wp_slash($x['t']), 'post_name' => $x['s'], 'post_content' => wp_slash($c), 'post_excerpt' => wp_slash($x['e']), 'post_status' => 'future', 'post_author' => 1, 'post_category' => [1], 'post_date' => get_date_from_gmt($x['d']), 'post_date_gmt' => $x['d'], 'comment_status' => 'open', 'ping_status' => 'closed'], true); if (is_wp_error($id)) { $o[] = $id->get_error_message(); continue; }
set_post_thumbnail($id, $ids[$x['img']]); update_post_meta($id, 'rank_math_title', $x['st']); update_post_meta($id, 'rank_math_description', $x['sd']); update_post_meta($id, 'rank_math_focus_keyword', $x['k']); $o[] = [$id, get_post_status($id), get_post_field('post_date_gmt', $id), get_post_field('post_name', $id), get_post_field('post_content', $id) === $c, (bool) wp_next_scheduled('publish_future_post', [$id])]; } $o['images'] = count($ids); return $o;'''
    json.dump({'code':code,'novamira_review':{'attention':6,'summary':'Schedules nine new blog articles, one every two days from 14 to 30 January 2027, as the site owner asked. Existing articles are not changed.','request_id':'st1'}},open(sys.argv[1]+'/prog3.json','w'))
    print(len(out),'articles',len(imgs),'images',len(d)//1000,'ko')
