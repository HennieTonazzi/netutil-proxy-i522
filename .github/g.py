#!/usr/bin/env python3
import json, subprocess
urls = json.load(open('urls.json'))['urls']
KW = ['aquila', 'marlim', 'URL_MARLIM']
print('###GREP_START###')
for u in urls:
    r = subprocess.run(['curl', '-sS', '--max-time', '30', '-A',
                        'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/131.0',
                        '-w', '\n__ST__%{http_code}', u], capture_output=True)
    b = r.stdout.decode('utf-8', 'replace')
    st = b.rsplit('__ST__', 1)[-1].strip() if '__ST__' in b else '000'
    low = b.lower()
    cnt = {k: low.count(k.lower()) for k in KW}
    snips = []
    if any(cnt.values()):
        for k in ['aquila', 'url_marlim']:
            i = 0
            while len(snips) < 6:
                i = low.find(k, i)
                if i < 0:
                    break
                snips.append(b[max(0, i - 160):i + 260])
                i += len(k)
        if not snips and 'marlim' in low:
            i = low.find('marlim')
            snips.append(b[max(0, i - 160):i + 260])
    print('@@@G@@@' + json.dumps({'url': u, 'st': st, 'len': len(b), 'cnt': cnt, 'snips': snips}))
print('###GREP_END###')
