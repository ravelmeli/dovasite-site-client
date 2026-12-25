"""Envoie les .webp d'un dossier dans la médiathèque (fichiers seulement, sans les inscrire dans WordPress). N'écrase rien.
Usage : python3 envoyer_images.py <dossier> [--vers wp-content/uploads/2026/12/] [--essai]"""
import argparse, glob, json, os, subprocess
p = argparse.ArgumentParser(); p.add_argument('dossier'); p.add_argument('--vers', default='wp-content/uploads/2026/12/'); p.add_argument('--essai', action='store_true')
a = p.parse_args()
for f in sorted(glob.glob(os.path.join(a.dossier, '*.webp'))):
    n, o = os.path.basename(f), os.path.getsize(f)
    if o > 400000: print(n, 'refusé :', o // 1000, 'Ko, à réduire'); continue
    if a.essai: print(n, o // 1000, 'Ko ->', a.vers + n); continue
    i = {'path': a.vers + n, 'expires_in': 300, 'max_bytes': 400000, 'overwrite': False, 'novamira_review': {'attention': 2, 'summary': f'Uploads the image {n}; overwrites nothing.', 'request_id': 'img'}}
    r = subprocess.run(['novamira', '--site', 'prolitcam.com', '--yes', 'run', 'novamira/create-upload-link', '--json', '--input', json.dumps(i)], capture_output=True, text=True)
    try: d = json.loads(r.stdout).get('data', {})
    except ValueError: d = {}
    if 'upload_url' not in d: print(n, 'pas de lien :', json.dumps(d)[:300] or r.stderr[:300]); continue
    c = subprocess.run(['curl', '-sS', '-m', '40', '-o', os.devnull, '-X', 'PUT', '-H', f"{d['token_header']}: {d['upload_token']}", '-H', 'Content-Type: application/octet-stream', '--data-binary', '@' + f, '-w', '%{http_code}', d['upload_url']], capture_output=True, text=True)
    print(n, c.stdout)
