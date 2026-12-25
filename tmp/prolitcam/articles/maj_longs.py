"""Met à jour les quatre articles avec la version longue : python3 maj_longs.py <dossier de travail>"""
import json,os,sys,re
A=os.path.dirname(os.path.abspath(__file__))+'/';sys.path.insert(0,A+'../elementor');from article import corrige
S=sys.argv[1];old={i:open(f'{A}{i}.html').read().strip() for i in (7985,7991,7995)}
old[8001]=corrige(json.load(open(S+'/artv.json'))['c']).replace('237696257953','237691464874')
new={i:open(f'{A}final/{i}.html').read().strip() for i in old}
alts={}
for t in new.values():
    for u,a in re.findall(r'<img src="[^"]*/([\w-]+)\.webp" alt="([^"]*)"',t):alts[u]=a
d=json.dumps({'old':old,'new':new,'alts':alts,'css':open(A+'../elementor/blog.css').read()},ensure_ascii=False);assert 'PLJSON' not in d
code="$in = json_decode(<<<'PLJSON'\n"+d+"\nPLJSON, true);\n"+r'''if (!is_array($in)) { return 'JSON illisible'; } require_once ABSPATH . 'wp-admin/includes/image.php'; $u = wp_get_upload_dir(); $o = [];
foreach ($in['old'] as $id => $c) { if (get_post_field('post_content', $id) !== $c) { return 'Article ' . $id . ' modifie entre-temps, rien modifie'; } }
add_filter('wp_editor_set_quality', function () { return 68; });
foreach ($in['alts'] as $n => $alt) { $f = $u['basedir'] . '/2026/12/' . $n . '.webp'; $url = $u['baseurl'] . '/2026/12/' . $n . '.webp'; if (!is_file($f)) { return 'Image absente ' . $n; } $id = attachment_url_to_postid($url); if (!$id) { $id = wp_insert_attachment(['post_mime_type' => 'image/webp', 'post_title' => $n, 'post_status' => 'inherit', 'guid' => $url], $f, 0, true); wp_update_attachment_metadata($id, wp_generate_attachment_metadata($id, $f)); } update_post_meta($id, '_wp_attachment_image_alt', $alt); $ids[$n] = $id; }
foreach ([8572, 8574, 8576] as $id) { wp_update_attachment_metadata($id, wp_generate_attachment_metadata($id, get_attached_file($id))); }
foreach ($in['new'] as $id => $c) { foreach ($ids as $n => $a) { $c = str_replace($n . '.webp"', $n . '.webp" class="wp-image-' . $a . '"', $c); } $r = wp_update_post(['ID' => $id, 'post_content' => wp_slash($c), 'ping_status' => 'closed'], true); $o[$id] = [is_wp_error($r) ? $r->get_error_message() : 'ok', get_post_field('post_content', $id) === $c]; }
$k = get_comment(1); if ($k && $k->comment_type === 'pingback' && (int) $k->comment_post_ID === 7995 && strpos($k->comment_author_url, 'https://prolitcam.com/') === 0) { $o['ping'] = wp_delete_comment(1); }
$kit = \Elementor\Plugin::$instance->kits_manager->get_active_kit(); $c = (string) $kit->get_settings('custom_css'); $n = strpos($c, '/* Blog et articles */'); if ($n !== false) { $kit->update_settings(['custom_css' => substr($c, 0, $n) . $in['css']]); \Elementor\Plugin::$instance->files_manager->clear_cache(); $o['css'] = 'ok'; } $o['img'] = count($ids); return $o;'''
json.dump({'code':code,'novamira_review':{'attention':6,'summary':'Updates the four blog articles with longer text, photos and a contact block, as the site owner asked, and removes one automatic pingback between two of them.','request_id':'art5'}},open(S+'/longs.json','w'))
