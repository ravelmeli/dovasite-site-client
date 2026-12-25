"""Publie les Mentions légales (8629) avec les seules informations connues et ajoute le lien au pied de page (8540)."""
import json,sys,re
h=next(r['html'] for r in json.load(open(sys.argv[1]+'/legal.json')) if r['slug']=='mentions-legales')
h=re.sub(r'<!-- wp:list-item --><li>(?:(?!</li>).)*pl-manque(?:(?!</li>).)*</li><!-- /wp:list-item -->','',h)
h,n=re.subn(r"<p>L'utilisation de vos données est expliquée dans notre .*?</p>",'<p>Pour toute question sur vos données, ou pour demander leur correction ou leur suppression, écrivez-nous à <a href="mailto:contact@prolitcam.com">contact@prolitcam.com</a>.</p>',h)
assert n==1 and 'pl-manque' not in h and 'politique-de' not in h;print(re.sub(r'\s+',' ',re.sub('<[^>]+>',' ',h)))
code="$in = json_decode(<<<'PLJSON'\n"+json.dumps({'h':h},ensure_ascii=False)+"\nPLJSON, true);\n"+r'''if (!is_array($in) || get_post_status(8629) !== 'draft') { return 'Page deja en ligne ou texte illisible, rien modifie'; }
$d = \Elementor\Plugin::$instance->documents->get(8540, false); $n = 0; $a = 'Site créé par RAVKEN LLC.'; $l = ' <a href="https://prolitcam.com/mentions-legales/" style="text-decoration:underline">Mentions légales</a>';
$w = function ($e) use (&$w, &$n, $a, $l) { foreach ($e as $k => $x) { $t = $x['settings']['editor'] ?? ''; if (is_string($t) && strpos($t, $a) !== false && strpos($t, 'mentions-legales') === false) { $e[$k]['settings']['editor'] = str_replace($a, $a . $l, $t); $n++; } if (!empty($x['elements'])) { $e[$k]['elements'] = $w($x['elements']); } } return $e; };
$e = $w($d->get_elements_data()); if ($n !== 1) { return 'Texte du pied de page introuvable, rien modifie'; }
$r = wp_update_post(['ID' => 8629, 'post_title' => 'Mentions légales', 'post_name' => 'mentions-legales', 'post_content' => wp_slash($in['h']), 'post_status' => 'publish'], true); if (is_wp_error($r)) { return $r->get_error_message(); }
$ok = $d->save(['elements' => $e, 'settings' => array_merge($d->get_settings(), ['post_status' => 'publish'])]); \Elementor\Plugin::$instance->files_manager->clear_cache(); return [get_post_status(8629), get_permalink(8629), $ok, get_post_status(8540)];'''
json.dump({'code':code,'novamira_review':{'attention':5,'summary':'Publishes the legal notice page and adds its link to the footer, as the site owner chose.','request_id':'lg4'}},open(sys.argv[1]+'/l4.json','w'))
