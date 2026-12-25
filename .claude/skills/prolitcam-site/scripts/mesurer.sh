#!/bin/bash
# Mesure Lighthouse. Usage : mesurer.sh <nom> <adresse> [desktop]   Résultats dans $PL_TMP (défaut : /tmp/prolitcam-lh)
set -u; D=${PL_TMP:-/tmp/prolitcam-lh}; mkdir -p "$D"; cd "$D" || exit 1
[ -x node_modules/.bin/lighthouse ] || { npm init -y >/dev/null && npm i lighthouse --no-audit --no-fund >/dev/null || exit 1; }
[ -x /opt/pw-browsers/chromium ] && export CHROME_PATH=/opt/pw-browsers/chromium
P=(); [ "${3:-}" = desktop ] && P=(--preset=desktop)
F="--headless --no-sandbox"; [ -n "${HTTPS_PROXY:-}" ] && F="$F --proxy-server=$HTTPS_PROXY"
rm -f "$1.json"; timeout 85 node_modules/.bin/lighthouse "$2" "${P[@]}" --quiet --output=json --output-path="$1.json" --chrome-flags="$F" 2>"$1.err" || { tail -3 "$1.err"; exit 1; }
python3 - "$1.json" <<'P'
import json,sys
d=json.load(open(sys.argv[1]));a=d['audits']
print({k:round((v['score'] or 0)*100) for k,v in d['categories'].items()})
for k in('first-contentful-paint','largest-contentful-paint','total-blocking-time','cumulative-layout-shift','speed-index'):print(' ',k,a[k].get('displayValue'))
r=a['network-requests']['details']['items'];b=[x['url'] for x in r if x.get('statusCode',200)>=400]
print(' ',len(r),'fichiers,',sum(x.get('transferSize',0) for x in r)//1024,'Ko')
if b:print('  ATTENTION, fichiers refusés (429 ?), mesure non fiable :',len(b),b[:3])
print('  à améliorer :',[k+' '+str(v.get('displayValue','')) for k,v in a.items() if v['score'] is not None and v['score']<.9 and v['scoreDisplayMode'] not in('informative','manual')])
P
