import json,sys
nb=json.load(open(sys.argv[1]))
for i,c in enumerate(nb['cells']):
    if c['cell_type']!='code': continue
    for o in c.get('outputs',[]):
        t=''.join(o.get('text',[])) if 'text' in o else ''.join(o.get('data',{}).get('text/plain',[]))
        if 'Warning' in t or 'deprecated' in t: continue
        if t.strip(): print(f'[cell {i}]', t.strip()[:900])
