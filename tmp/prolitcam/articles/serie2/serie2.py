"""Neuf articles programmés : python3 serie2.py <dossier de travail>. Écrit html/<n>.html et programmer.json"""
import json,os,re,sys,glob
from urllib.parse import quote
A=os.path.dirname(os.path.abspath(__file__))+'/';B='https://prolitcam.com';U=B+'/wp-content/uploads/2026/12/'
# n: titre, slug, vignette, texte alternatif, extrait, titre SEO, description SEO, mot-clé, date UTC (07:00 = 8 h au Cameroun)
J={1:("Comment réussir le démarrage des poussins pendant les 7 premiers jours ?","reussir-demarrage-poussins-7-premiers-jours","demarrage-poussins-7-premiers-jours","Poussins sous une lampe chauffante, avec des abreuvoirs","Chaleur, eau, aliment, contrôle du jabot : les gestes qui protègent vos poussins pendant leur première semaine.","Démarrage des poussins : réussir les 7 premiers jours","Chauffage, eau, aliment, contrôle du jabot et signes d'alerte : le programme jour par jour pour réussir le démarrage des poussins.","démarrage des poussins","2026-12-27"),
2:("Quel matériel acheter pour débuter avec 100 poulets ?","materiel-debuter-100-poulets","materiel-debuter-100-poulets","Volailles autour d'un seau dans un bâtiment en bois","Mangeoires, abreuvoirs, chauffage, grillage et aliment : la liste simple, avec les quantités à prévoir pour 100 poulets.","Matériel pour 100 poulets : la liste complète","Mangeoires, abreuvoirs, chauffage, grillage, caisses et aliment : les quantités à prévoir pour débuter un élevage de 100 poulets de chair.","matériel pour 100 poulets","2026-12-29"),
3:("Comment fabriquer un aliment équilibré pour poulets de chair ?","fabriquer-aliment-equilibre-poulets-de-chair","fabriquer-aliment-poulets-de-chair","Main qui tient des grains au-dessus d'un sac en toile","Rôle des ingrédients, étapes du mélange et erreurs à éviter pour fabriquer un aliment qui fait vraiment grandir vos poulets.","Fabriquer un aliment pour poulets de chair équilibré","Maïs, soja, farine de poisson, lysine, phosphate : le rôle de chaque ingrédient et les étapes pour fabriquer un aliment pour poulets de chair.","aliment pour poulets de chair","2026-12-31"),
4:("Comment débuter un élevage de porcs au Cameroun ?","debuter-elevage-porcs-cameroun","blog-porcs-bande","Porc au milieu d'un groupe dans un bâtiment d'élevage","Porcherie, porcelets, alimentation, hygiène et vente : les étapes pour débuter avec prudence face à la peste porcine africaine.","Élevage de porcs au Cameroun : comment débuter","Porcherie, choix des porcelets, alimentation, budget et prévention de la peste porcine : les étapes pour débuter un élevage de porcs au Cameroun.","élevage de porcs au Cameroun","2027-01-02"),
5:("Pourquoi mes poules pondent-elles moins ?","pourquoi-poules-pondent-moins","poules-pondent-moins","Poule rousse dans un nid de paille, à côté de deux œufs","Eau, aliment, chaleur, lumière, âge ou maladie : vérifiez les causes d'une baisse de ponte dans le bon ordre.","Baisse de ponte : pourquoi mes poules pondent moins ?","Eau, aliment, calcium, chaleur, lumière, âge, stress ou maladie : trouvez la cause d'une baisse de ponte et les gestes pour y répondre.","baisse de ponte","2027-01-04"),
6:("Mycotoxines : comment protéger vos aliments de la moisissure ?","mycotoxines-proteger-aliments-moisissure","proteger-aliments-moisissure","Sacs empilés les uns sur les autres","Contrôler, sécher, stocker et réagir : comment éviter que des moisissures invisibles affaiblissent votre élevage.","Mycotoxines : protéger l'aliment de vos animaux","Reconnaître un aliment moisi, bien sécher et stocker le maïs, utiliser une antitoxine : comment protéger vos animaux des mycotoxines.","mycotoxines","2027-01-06"),
7:("Picage chez les poules : causes et solutions","picage-poules-causes-solutions","picage-chez-les-poules","Poule blanche au milieu d'un groupe de volailles","Plumes arrachées, blessures, poules agressives : trouvez la cause du picage et ramenez le calme dans le poulailler.","Picage chez les poules : causes et solutions","Manque de place, aliment, lumière, ennui : les causes du picage chez les poules, les gestes d'urgence et l'usage des lunettes anti-picage.","picage chez les poules","2027-01-08"),
8:("Tourteau de palmiste : comment l'utiliser pour les porcs et les volailles ?","tourteau-palmiste-porcs-volailles","tourteau-de-palmiste-porcs-volailles","Sac de tourteau de palmiste ouvert, avec un tas de farine brune","Avantages, limites, doses de départ et contrôle de la qualité : bien utiliser le tourteau de palmiste dans vos rations.","Tourteau de palmiste pour porcs et volailles","Quelle dose de tourteau de palmiste donner aux porcs, poulets et pondeuses ? Avantages, limites, qualité, conservation et calcul du coût.","tourteau de palmiste","2027-01-10"),
9:("Comment conserver et transporter les œufs sans casse ?","conserver-transporter-oeufs-sans-casse","conserver-transporter-oeufs","Œufs roux rangés dans une alvéole bleue","Ramassage, tri, stockage, alvéoles et livraison : les gestes simples pour perdre moins d'œufs et mieux les vendre.","Conserver et transporter les œufs sans casse","Ramassage, tri, nettoyage à sec, stockage au frais, alvéoles et livraison : comment conserver et transporter les œufs sans casse.","conserver et transporter les œufs","2027-01-12")}
wa=lambda m:'https://wa.me/237691464874?text='+quote(m)
G=set()
def img(n,a,w,h):G.add((n,a));return f'<img src="{U}{n}.webp" alt="{a}" width="{w}" height="{h}" loading="lazy" />'
def typo(s):
    s=re.sub(r'« ?',"«\u00a0",s);s=re.sub(r' ?»',"\u00a0»",s);s=re.sub(r' ([?!;:%])',"\u00a0\\1",s)
    return re.sub(r'(\d) (kg|m²|°C|cm|ml|litres|jours|heures|FCFA|sujets|poulets|poules|œufs|sacs)\b',"\\1\u00a0\\2",s).replace('3 °C',"3\u00a0°C")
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
    os.makedirs(A+'html',exist_ok=True);pub={'/comment-reussir-elevage-poulets-de-chair-cameroun/','/comment-monter-projet-elevage-cameroun/','/quel-elevage-plus-rentable-cameroun/'};out=[]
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
    json.dump({'code':code,'novamira_review':{'attention':6,'summary':'Schedules nine new blog articles, one every two days from 27 December 2026 to 12 January 2027, as the site owner asked. Existing articles are not changed.','request_id':'se1'}},open(sys.argv[1]+'/prog.json','w'))
    print(len(out),'articles',len(imgs),'images',len(d)//1000,'ko')
