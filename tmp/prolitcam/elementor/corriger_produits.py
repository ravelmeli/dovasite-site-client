"""Corrige les textes des fiches produits et retire les mesures du modèle de démonstration (originaux : produits-avant.json)."""
import json,re,sys
P={p['id']:p for p in json.load(open('produits-avant.json'))}
R={252:[('R产量 accru','Rendement accru')],8416:[('gaspillag','gaspillage'),('se raccord directement','se raccorde directement')],8423:[('absorbeur','absorber')],8420:[('concolores','congénères')],8411:[('Protegez','Protégez'),('un balustrade','une balustrade')],8405:[(" (selon le modèle exact d'après l'image, cela ressemble à un couvercle encastré amovible)",'')],251:[('$\\ge$','≥'),('$\\le$','≤')],248:[('$\\ge$','≥'),('$\\le$','≤')],242:[('Fermière Superior','Fermière Supérieure')],223:[('cet sous-produit','ce sous-produit'),('disponiblité','disponibilité'),('Énergétique Économique pour','Ingrédient énergétique et économique pour')]}
out={};
for i,p in P.items():
    c,l=p['court'],p['long']
    for a,b in R.get(i,[]):
        n=0
        for t in (a,a.replace("'",'’')):
            pat=re.escape(t)+(r'(?!e)' if t=='gaspillag' else '');n+=len(re.findall(pat,c+'\0'+l));c=re.sub(pat,lambda m:b,c);l=re.sub(pat,lambda m:b,l)
            if t==a and "'" not in a:break
        print(i,a[:40],'x',n)
    demo=(p['poids']=='0.13' and p['dim']['length']=='28') or i in(252,219)
    if (c,l)!=(p['court'],p['long']) or demo or 'size' in p['attr']:out[i]={'mod':p['mod'],'c':c,'l':l,'mes':demo,'size':'size' in p['attr']}
print(len(out),'fiches',[i for i in out if out[i]['mes']])
d=json.dumps(out,ensure_ascii=False);assert 'PLJSON' not in d
code="$in = json_decode(<<<'PLJSON'\n"+d+"\nPLJSON, true);\n"+r'''if (!is_array($in)) { return 'JSON illisible'; } $o = [];
foreach ($in as $i => $x) { if (get_post_field('post_modified', $i) !== $x['mod']) { return 'Fiche ' . $i . ' modifiee entre-temps, rien modifie'; } }
foreach ($in as $i => $x) { $p = wc_get_product($i); $p->set_short_description($x['c']); $p->set_description($x['l']); if ($x['mes']) { $p->set_weight(''); $p->set_length(''); $p->set_width(''); $p->set_height(''); } if ($x['size']) { $a = $p->get_attributes(); unset($a['size']); $p->set_attributes($a); } $p->save(); $q = wc_get_product($i); $o[$i] = [$q->get_status(), $q->get_description() === $x['l'], $q->get_short_description() === $x['c'], $q->get_weight(), count($q->get_attributes())]; }
$o['ppp'] = get_option('wpr_woo_shop_ppp', 'absent'); update_option('wpr_woo_shop_ppp', 12); return $o;'''
json.dump({'code':code,'novamira_review':{'attention':5,'summary':'Corrects typos and removes demo weights and sizes on the product sheets, and shows 12 products per shop page, as the site owner asked.','request_id':'pr2'}},open(sys.argv[1]+'/cp.json','w'))
