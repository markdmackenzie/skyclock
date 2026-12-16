#!/usr/bin/env python3
"""Sky Clock publish step: skyclock-src.html (commented source) -> index.html (stripped) + version.json.

The JavaScript loses its comments and indentation through terser (no compression, no renaming, so the code is the
same and error messages keep their names); the CSS and HTML lose their comments and indentation.
Usage: python3 strip.py [source] [out]   (terser: /home/claude/tools/node_modules/.bin/terser, or npx terser)
"""
import json, os, re, subprocess, sys, tempfile

src = sys.argv[1] if len(sys.argv) > 1 else 'skyclock-src.html'
out = sys.argv[2] if len(sys.argv) > 2 else 'index.html'
s = open(src, encoding='utf-8').read()
build = re.search(r"^const BUILD = '([^']+)';", s, re.M).group(1)

TERSER = '/home/claude/tools/node_modules/.bin/terser'
cmd = [TERSER] if os.path.exists(TERSER) else ['npx', '--yes', 'terser']

def js(code):
    with tempfile.NamedTemporaryFile('w', suffix='.js', delete=False, encoding='utf-8') as f: f.write(code); p = f.name
    r = subprocess.run(cmd + [p, '--format', 'comments=false,ascii_only=false'], capture_output=True, text=True, encoding='utf-8')
    os.unlink(p)
    if r.returncode: sys.exit('terser failed:\n' + r.stderr)
    return r.stdout.strip()

def css(code):
    code = re.sub(r'/\*.*?\*/', '', code, flags=re.S)
    return '\n'.join(l.strip() for l in code.split('\n') if l.strip())

s2 = re.sub(r'(<script>)(.*?)(</script>)', lambda m: m.group(1) + js(m.group(2)) + m.group(3), s, flags=re.S)
s2 = re.sub(r'(<style>)(.*?)(</style>)', lambda m: m.group(1) + css(m.group(2)) + m.group(3), s2, flags=re.S)
s2 = re.sub(r'<!--(?!\[).*?-->', '', s2, flags=re.S)                       # HTML comments
# indentation outside <script>/<style> (no <pre>/<textarea> in the page)
parts = re.split(r'(<script>.*?</script>|<style>.*?</style>)', s2, flags=re.S)
s2 = ''.join(p if p.startswith(('<script>', '<style>')) else re.sub(r'\n[ \t]+', '\n', p) for p in parts)
s2 = re.sub(r'\n{2,}', '\n', s2)

# 7.72: What's new travels inside the page: the history (and tools/recent.json, the newest builds' notes) first, then
# RECENT filled in
subprocess.run([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'tools', 'history.py')], check=False)
rec = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'tools', 'recent.json'), encoding='utf-8').read()
n_ = s2.count('const RECENT=[];')
if n_ != 1: sys.exit(f'strip: expected one "const RECENT=[];" in the output, found {n_}')
s2 = s2.replace('const RECENT=[];', 'const RECENT=' + rec.replace('</', '<\\/') + ';')
open(out, 'w', encoding='utf-8').write(s2)
json.dump({'build': build}, open(os.path.join(os.path.dirname(out) or '.', 'version.json'), 'w'), ensure_ascii=False)
print(f'{build}: {len(s.encode()):,} -> {len(s2.encode()):,} bytes')
# 6.08: the Full history list (history.json) is rebuilt with every publish (7.72: above, before the page is written)
