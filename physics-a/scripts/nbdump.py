import json,sys
nb=json.load(open(sys.argv[1]))
for i,c in enumerate(nb['cells']):
    s=''.join(c['source'])
    print(f"--- [{i}] {c['cell_type']}")
    print(s[:int(sys.argv[2]) if len(sys.argv)>2 else 1500])
