"""Ajoute aux liens WhatsApp des produits un message avec le nom du produit. Ancien lien, le même partout : https://api.whatsapp.com/send/?phone=237691464874"""
import json,sys
code=r'''$o = []; $ps = wc_get_products(['limit' => -1, 'status' => 'publish', 'type' => 'external']); $base = 'https://api.whatsapp.com/send/?phone=237691464874';
foreach ($ps as $p) { $u = $p->get_product_url(); if (strpos($u, 'phone=237691464874') === false) { $o['ignores'][$p->get_id()] = $u; continue; } $n = html_entity_decode($p->get_name(), ENT_QUOTES, 'UTF-8'); $p->set_product_url($base . '&text=' . rawurlencode('Bonjour, je souhaite commander : ' . $n)); $p->save(); parse_str((string) wp_parse_url(wc_get_product($p->get_id())->get_product_url(), PHP_URL_QUERY), $q); $o['ok'][$p->get_id()] = [$u, $q['phone'], $q['text']]; }
$o['total'] = count($ps); return $o;'''
json.dump({'code':code,'novamira_review':{'attention':4,'summary':'Adds a prefilled message with the product name to the WhatsApp links of the products, as the site owner asked.','request_id':'wa1'}},open(sys.argv[1]+'/wa.json','w'))
