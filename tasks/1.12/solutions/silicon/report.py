"""Render the existing evidence, no pixel input and no predictions."""
import csv
import json
from pathlib import Path
from statistics import median

base = Path(__file__).resolve().parent
panels = ['Albert','Bob','Diana']
methods = ['gradient','difference','guarded']
reports = {}
for path in sorted((base/'results').glob('*.json')):
    r = json.loads(path.read_text())
    reports[r['series'],r['method']] = r

summary = {}
with (base/'native.csv').open('w',newline='') as stream:
    writer = csv.writer(stream, lineterminator="\n")
    writer.writerow(['series','index','sha256','score','flags','disagreement_nm','line_nm',
                     'column_peak_nm','detail_nm','fine_nm','band_ratio'])
    for s in panels:
        rows = reports[s,'guarded']['rows']
        pred = [row['predictions'] for row in rows]
        for row in rows:
            p = row['predictions']['native0']
            writer.writerow([s,row['index'],row['sha256'],p['score'],' '.join(p['flags']),
                             p['disagreement_nm'],p['line_nm'],p['column_peak_nm'],
                             p['detail_nm'],p['fine_nm'],p['band_ratio']])
        for method in methods:
            assert [v['sha256'] for v in rows]==[v['sha256'] for v in reports[s,method]['rows']]
        repeat = reports[s,'repeat']['rows']
        summary[s] = dict(scans=len(rows),primary_steps=12*len(rows),
            primary_misses={m:reports[s,m]['primary_misses'] for m in methods},
            term_misses={m:reports[s,m]['misses'] for m in methods},
            median_scores={k:median(p[k]['score'] for p in pred) for k in pred[0]},
            any_flags={k:sum(bool(p[k]['flags']) for p in pred) for k in pred[0]},
            adjacent_pairs=len(repeat),bottom_correlation_above_half=sum(v['test']>.5 for v in repeat),
            ms_per_pair={m:1000*reports[s,m]['compute_seconds']/(17*len(rows)) for m in methods})
(base/'summary.json').write_text(json.dumps(summary,indent=2))

# SVG with a fixed axis across groups. No scan pixels.
svg = ['<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="640" viewBox="0 0 1000 640">',
       '<rect width="1000" height="640" fill="#fafaf8"/>',
       '<g font-family="Arial,sans-serif" fill="#192d3d">']
def label(x,y,t,size=15,weight=400,color='#192d3d',anchor='start'):
    svg.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-weight="{weight}" font-size="{size}" fill="{color}">{t}</text>')
def line(x,y,x1,y1,color='#d4dedf',width=1):
    svg.append(f'<path d="M{x} {y} L{x1} {y1}" stroke="{color}" stroke-width="{width}"/>')
label(42,44,'Silicon scan quality',28,700)
label(42,74,'Diana   /   Eight scans after the scoring rule was frozen',17)
label(42,120,'Median quality score',18,700)
for i,(t,c) in enumerate(zip(['Native','Mild','Strong'],['#596572','#008274','#953353'])):
    x=624+i*108
    svg.append(f'<circle cx="{x}" cy="115" r="6" fill="{c}"/>')
    label(x+12,120,t)
def X(v):
    return 222+1420*v
for t in range(6):
    x=X(.1*t)
    line(x,154,x,409)
    label(x,148,f'{.1*t:.1f}',13,anchor='middle')
diag = summary['Diana']['median_scores']
for i,(key,title) in enumerate(zip(['noise','line','common_line','glitch','offset','pickup','blur','texture'],
    ['Pixel noise','Single-pass rows','Shared rows','Spikes','Pass shift','Shared pickup','Shared blur','Coherent detail'])):
    y=172+32*i
    label(42,y+5,title)
    xx=[X(diag[k]) for k in ['native0',key+'1',key+'3']]
    line(min(xx),y,max(xx),y,'#9babb0',2)
    for x,c in zip(xx,['#596572','#008274','#953353']):
        svg.append(f'<circle cx="{x}" cy="{y}" r="5" fill="{c}"/>')
line(42,426,952,426)
label(42,460,'Unmodified scans',18,700)
label(305,460,'Row step size (nm)',15)
label(655,460,'Orange indicates values above 0.05 nm',14,400,'#a54513')
for group,s,lo,hi in [(0,'Albert',1,8),(1,'Bob',1,8),(2,'Bob',19,26),(3,'Diana',1,8)]:
    left=50+group*232
    line(left,554,left+196,554)
    line(left,524,left+196,524,'#dbaf96')
    for row in reports[s,'guarded']['rows']:
        if lo<=row['index']<=hi:
            v=row['predictions']['native0']['line_nm']
            x=left+14+(row['index']-lo)*24
            line(x,554,x,554-600*v,'#bb561f' if v>.05 else '#008274',13)
    label(left+98,577,f'{s} {lo}–{hi}',15,anchor='middle')
label(42,615,'Injected defects test ordering. Native flags have no independent quality or tip-wear labels.',15)
(base/'diagnostic.svg').write_text('\n'.join(svg+['</g></svg>']))
