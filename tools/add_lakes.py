#!/usr/bin/env python3
"""Sky Clock: carve the big lakes out of the land, so the Great Lakes (and the world's other large lakes) show as water.

Natural Earth's land outlines (the coast/ tiles and the 0.25-degree land mask in skyclock-src.html) treat lakes as land.
This adds Natural Earth 1:10m lakes (public domain, ne_10m_lakes.geojson) as extra rings in each coast tile's "l" list
(the picker fills them 'evenodd', so a ring inside land is a hole; an island ring inside a lake is land again), and
clears the same lakes from the built-in land mask (GEO_LAND_B64).

Usage: python3 tools/add_lakes.py path/to/ne_10m_lakes.geojson     (run once; running it again adds nothing new:
       tiles that already hold the lake rings are skipped, the mask is simply cleared again)
Detailed tiles (coast/a, coast/b): every lake of 300 km2 or more. The land mask: lakes of 4,000 km2 or more.
Dry salt lakes (Australia's) and the Aral Sea are left as land. """
import base64, json, math, re, sys, zlib
from PIL import Image, ImageDraw

SRC = sys.argv[1]
HTML = 'skyclock-src.html'
TILE_MIN, MASK_MIN = 300, 4000          # km2
SKIP_NAMES = {'South Aral Sea', 'North Aral Sea'}
MARK = 'lakes'                          # tiles written by this script carry "k": 1 so a second run does not add them twice

def ring_area(r): return sum(x1*y2 - x2*y1 for (x1, y1), (x2, y2) in zip(r, r[1:] + r[:1]))/2
def poly_km2(poly):
    tot = 0
    for k, r in enumerate(poly):
        lat = sum(p[1] for p in r)/len(r); a = abs(ring_area(r))*111.2**2*math.cos(math.radians(lat)); tot += a if k == 0 else -a
    return tot

def dp(pts, tol):                       # Douglas-Peucker on a closed ring (first point repeated at the end)
    if len(pts) < 4: return pts
    def d(p, a, b):
        dx, dy = b[0] - a[0], b[1] - a[1]; L = dx*dx + dy*dy
        if L == 0: return math.hypot(p[0] - a[0], p[1] - a[1])
        t = max(0, min(1, ((p[0] - a[0])*dx + (p[1] - a[1])*dy)/L)); return math.hypot(p[0] - a[0] - t*dx, p[1] - a[1] - t*dy)
    keep = [False]*len(pts); keep[0] = keep[-1] = True; st = [(0, len(pts) - 1)]
    while st:
        i, j = st.pop(); m, k = -1, -1
        for q in range(i + 1, j):
            v = d(pts[q], pts[i], pts[j])
            if v > m: m, k = v, q
        if m > tol: keep[k] = True; st += [(i, k), (k, j)]
    return [p for p, kp in zip(pts, keep) if kp]

def clip(poly, x0, y0, x1, y1):         # Sutherland-Hodgman against a rectangle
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

feats = json.load(open(SRC))['features']
tile_rings, mask_polys = {}, []
for f in feats:
    p = f['properties']; g = f['geometry']
    if p.get('name') in SKIP_NAMES or p.get('admin') == 'Australia': continue
    polys = [g['coordinates']] if g['type'] == 'Polygon' else g['coordinates']
    for poly in polys:
        a = poly_km2(poly)
        if a >= MASK_MIN: mask_polys.append(poly)
        if a < TILE_MIN: continue
        for lvl, tol in (('b', 0.0), ('a', 0.03)):
            for r in poly:
                pts = [tuple(c[:2]) for c in r]
                if tol: pts = dp(pts, tol)
                ring = pts[:-1] if pts[0] == pts[-1] else pts
                if len(ring) < 3: continue
                lons = [c[0] for c in ring]; lats = [c[1] for c in ring]
                for i in range(int(math.floor((min(lats) + 90)/10)) - 0, int(math.floor((max(lats) + 90)/10)) + 1):
                    for j in range(int(math.floor((min(lons) + 180)/10)) - 0, int(math.floor((max(lons) + 180)/10)) + 1):
                        tile_rings.setdefault((lvl, i, j), []).append(ring)

def enc(ring, ox, oy):
    out, px, py = [], 0, 0
    for x, y in ring:
        X, Y = round((x - ox)*1000), round((y - oy)*1000); out += [X - px, Y - py]; px, py = X, Y
    return out

added = 0
for (lvl, i, j), rings in sorted(tile_rings.items()):
    path = f'coast/{lvl}/t{i}_{j}.json'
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
print('lake rings added to tiles:', added)

# the built-in 0.25-degree land mask: 1-bit, 1440 x 720, row 0 at 90 N, bit 7 first
s = open(HTML, encoding='utf-8').read()
m = re.search(r"const GEO_LAND_B64 = '([^']+)'", s)
raw = zlib.decompress(base64.b64decode(m.group(1)), -15)
img = Image.new('L', (1440, 720), 0)
bits = Image.frombytes('1', (1440, 720), bytes(raw)).convert('L')   # 255 = land
img.paste(bits)
dr = ImageDraw.Draw(img)
for poly in mask_polys:
    for k, r in enumerate(poly):
        xy = [((x + 180)*4, (90 - y)*4) for x, y in [c[:2] for c in r]]
        dr.polygon(xy, fill=0 if k == 0 else 255)           # the lake is water; an island in it is land again
packed = Image.eval(img, lambda v: 255 if v >= 128 else 0).convert('1').tobytes()
co = zlib.compressobj(9, zlib.DEFLATED, -15); comp = co.compress(packed) + co.flush()
s = s[:m.start(1)] + base64.b64encode(comp).decode() + s[m.end(1):]
open(HTML, 'w', encoding='utf-8').write(s)
print('mask lakes:', len(mask_polys), '| land cells', sum(bin(b).count('1') for b in raw), '->', sum(bin(b).count('1') for b in packed))
