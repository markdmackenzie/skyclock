#!/usr/bin/env python3
"""Run once (8.98): give each embedded subset font its own internal name (OFL Reserved Font Names; GUST asks derived
works to be renamed). Copyright and license records are kept. Needs fonttools and brotli."""
import re, io, base64
from fontTools.ttLib import TTFont
P = 'skyclock-src.html'
s = open(P, encoding='utf-8').read()
i = s.index('const FONTS = {'); j = s.index('\n', i); line = s[i:j]
def one(m):
    key, b = m.group(1), m.group(2)
    f = TTFont(io.BytesIO(base64.b64decode(b)), recalcTimestamp=False)
    fam, ps = 'Sky Clock ' + key[2:], 'SkyClock' + key[2:]
    name = f['name']
    was = name.getDebugName(4)
    for r in [r for r in name.names if r.nameID in (1, 2, 3, 4, 6, 16, 17, 18, 20, 21, 22, 25)]: name.names.remove(r)
    for nid, v in ((1, fam), (2, 'Regular'), (3, ps + ';subset'), (4, fam), (6, ps), (10, 'Subset of ' + was + ', renamed for Sky Clock.')):
        name.setName(v, nid, 3, 1, 0x409)
    if 'CFF ' in f:
        cff = f['CFF '].cff; cff.fontNames = [ps]; top = cff.topDictIndex[0]
        for k, v in (('FullName', fam), ('FamilyName', fam)):
            if hasattr(top, k): setattr(top, k, v)
        for fd in getattr(top, 'FDArray', []):
            if hasattr(fd, 'FontName'): fd.FontName = ps
    f.flavor = 'woff2'; out = io.BytesIO(); f.save(out)
    return f'"{key}": "{base64.b64encode(out.getvalue()).decode()}"'
line, n = re.subn(r'"(SC[A-Za-z]+)": *"(d09[A-Za-z0-9+/=]+)"', one, line)
assert n == 9, n
open(P, 'w', encoding='utf-8').write(s[:i] + line + s[j:])
print('renamed', n)
