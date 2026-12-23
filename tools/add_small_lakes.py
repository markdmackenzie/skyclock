#!/usr/bin/env python3
"""Sky Clock (8.42): carve smaller lakes into the full-detail tiles (coast/b, used above 6x zoom in the location picker).

add_lakes.py put every Natural Earth 1:10m lake of 300 km2 or more into the tiles. This adds lakes from SMALL_MIN up to
300 km2, from ne_10m_lakes plus the north_america and europe supplements (public domain; the supplements hold many small
lakes the main file lacks, e.g. Lake Washington). Only coast/b gets them: the simplified tiles (a/, 3.5-6x) don't show lakes
that small anyway. Tiles written by this script carry "k2": 1, so running it again adds nothing twice.

Usage: python3 tools/add_small_lakes.py ne_10m_lakes.geojson ne_10m_lakes_north_america.geojson ne_10m_lakes_europe.geojson
"""
import json, math, sys
sys.argv, files = sys.argv[:1], sys.argv[1:]
SMALL_MIN, TILE_MAX = 20, 300           # km2
SKIP_NAMES = {'South Aral Sea', 'North Aral Sea'}
MARK = 'k2'

def ring_area(r): return sum(x1*y2 - x2*y1 for (x1, y1), (x2, y2) in zip(r, r[1:] + r[:1]))/2
def poly_km2(poly):
    tot = 0
    for k, r in enumerate(poly):
        lat = sum(p[1] for p in r)/len(r); a = abs(ring_area([c[:2] for c in r]))*111.2**2*math.cos(math.radians(lat)); tot += a if k == 0 else -a
    return tot
def clip(poly, x0, y0, x1, y1):
    def run(pts, inside, cross):
        out = []
        for i, p in enumerate(pts):
            q = pts[i - 1]
            if inside(p):
                if not inside(q): out.append(cross(q, p))
                out.append(p)
            elif inside(q): out.append(cross(q, p))
        return out
    def xs(x):  return lambda a, b: (x, a[1] + (b[1] - a[1])*(x - a[0])/(b[0] - a[0]))
    def ys(y):  return lambda a, b: (a[0] + (b[0] - a[0])*(y - a[1])/(b[1] - a[1]), y)
    for inside, cross in [(lambda p: p[0] >= x0, xs(x0)), (lambda p: p[0] <= x1, xs(x1)), (lambda p: p[1] >= y0, ys(y0)), (lambda p: p[1] <= y1, ys(y1))]:
        if not poly: return []
        poly = run(poly, inside, cross)
    return poly
def enc(ring, ox, oy):
    out, px, py = [], 0, 0
    for x, y in ring:
        X, Y = round((x - ox)*1000), round((y - oy)*1000); out += [X - px, Y - py]; px, py = X, Y
    return out

best = {}                                # one lake once: by its rounded centre; the entry with more detail wins
for fn in files:
    for f in json.load(open(fn))['features']:
        p = f['properties']; g = f['geometry']
        if p.get('name') in SKIP_NAMES or p.get('admin') == 'Australia': continue
        for poly in ([g['coordinates']] if g['type'] == 'Polygon' else g['coordinates']):
            a = poly_km2(poly)
            if not (SMALL_MIN <= a < TILE_MAX): continue
            xs = [c[0] for c in poly[0]]; ys = [c[1] for c in poly[0]]
            key = (round(sum(xs)/len(xs), 2), round(sum(ys)/len(ys), 2))
            if key not in best or len(poly[0]) > len(best[key][1][0]): best[key] = (a, poly)
print('lakes', len(best), 'vertices', sum(len(r) for a, poly in best.values() for r in poly))

tile_rings = {}
for a, poly in best.values():
    for r in poly:
        pts = [tuple(c[:2]) for c in r]; ring = pts[:-1] if pts[0] == pts[-1] else pts
        if len(ring) < 3: continue
        lons = [c[0] for c in ring]; lats = [c[1] for c in ring]
        for i in range(int(math.floor((min(lats) + 90)/10)), int(math.floor((max(lats) + 90)/10)) + 1):
            for j in range(int(math.floor((min(lons) + 180)/10)), int(math.floor((max(lons) + 180)/10)) + 1):
                tile_rings.setdefault((i, j), []).append(ring)
added = 0
for (i, j), rings in sorted(tile_rings.items()):
    path = f'coast/b/t{i}_{j}.json'
    try: t = json.load(open(path))
    except FileNotFoundError: print('no tile', path); continue
    if t.get(MARK): continue
    ox, oy = -180 + j*10, -90 + i*10
    mx = min(2, 0.3/math.cos(math.radians(min(89, max(abs(oy), abs(oy + 10))))))
    for r in rings:
        c = clip([(x, y) for x, y in r], ox - mx, oy - 0.3, ox + 10 + mx, oy + 10.3)
        if len(c) >= 3 and abs(ring_area(c)) > 1e-6:
            e = enc(c, ox, oy)
            if e not in t['l']: t['l'].append(e); added += 1
    t[MARK] = 1
    json.dump(t, open(path, 'w'), separators=(',', ':'))
print('small lake rings added to tiles:', added)
