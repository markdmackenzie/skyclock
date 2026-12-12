#!/usr/bin/env python3
"""Rewrite grs.json — the Great Red Spot's latest observed System II longitude and its recent drift rate —
from Project Pluto's table of GRS longitudes (https://www.projectpluto.com/grs_lon.txt, rows newest first:
'YYYY MM DD lon  source'). Run monthly by .github/workflows/grs.yml. Leaves grs.json alone if the table
can't be read or looks wrong. Usage: grs_update.py [table-file]  (reads the URL when no file is given)."""
import json, sys, datetime, urllib.request, os

SRC = 'https://www.projectpluto.com/grs_lon.txt'
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'grs.json')

def rows(text):
    today = datetime.date.today()
    for line in text.splitlines():
        if line.strip() == 'End': break
        p = line.split()
        if len(p) < 4 or not all(x.lstrip('-').isdigit() for x in p[:4]): continue
        try: d = datetime.date(int(p[0]), int(p[1]), int(p[2]))
        except ValueError: continue
        if d > today: continue                       # the table's long-range extrapolation row, not an observation
        yield d, float(p[3])

def main():
    text = open(sys.argv[1]).read() if len(sys.argv) > 1 else urllib.request.urlopen(SRC, timeout=30).read().decode('utf-8', 'replace')
    pts = sorted(rows(text))
    if len(pts) < 3: sys.exit('too few observations; grs.json left as it is')
    d1, l1 = pts[-1]
    # drift: least-squares slope over the two years before the newest point
    rec = [(d, l) for d, l in pts if (d1 - d).days <= 731]
    if len(rec) < 2: rec = pts[-2:]
    xs = [(d - d1).days for d, _ in rec]; ys = [l for _, l in rec]
    mx, my = sum(xs)/len(xs), sum(ys)/len(ys)
    den = sum((x - mx)**2 for x in xs)
    rate = sum((x - mx)*(y - my) for x, y in zip(xs, ys))/den if den else 0.0
    if not -0.2 < rate < 0.2: sys.exit(f'odd drift rate {rate}; grs.json left as it is')
    out = {'l2': round(l1 % 360, 1), 'date': d1.isoformat(), 'rate': round(rate, 5),
           'note': 'Great Red Spot System II longitude (deg) on date; rate in deg/day', 'source': SRC,
           'checked': datetime.date.today().isoformat()}
    old = {}
    try: old = json.load(open(OUT))
    except Exception: pass
    if {k: old.get(k) for k in ('l2', 'date', 'rate')} == {k: out[k] for k in ('l2', 'date', 'rate')}:
        print('no new observation'); return
    json.dump(out, open(OUT, 'w'), indent=1); open(OUT, 'a').write('\n')
    print('grs.json:', out)

main()
