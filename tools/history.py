#!/usr/bin/env python3
"""Write history.json — every published build, newest first, grouped by day — for the clock's Full history view.
Sources: the git log (one commit per build, subject 'X.XX: what changed'), the friendlier notes in
changes.json (used instead of the commit subject wherever a build has one, and for the build being published,
which isn't committed yet), and a one-line summary per day in tools/day_summaries.json. Run by strip.py."""
import json, re, subprocess, os
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
src = open(os.path.join(ROOT, 'skyclock-src.html'), encoding='utf-8').read()
build = re.search(r"const BUILD = '([\d.]+) · (\d{4}-\d\d-\d\d)'", src)
# 7.70: the friendly notes live in changes.json (newest first), no longer in the page
friendly = {e['build']: e['items'] for e in json.load(open(os.path.join(ROOT, 'changes.json'), encoding='utf-8'))}
log = subprocess.run(['git', '-C', ROOT, 'log', '--format=%ad\t%s', '--date=format-local:%Y-%m-%d'],
                     capture_output=True, text=True, env={**os.environ, 'TZ': 'America/Los_Angeles'}).stdout.splitlines()
entries, seen = [], set()
def add(day, b, items):
    if b in seen: return
    seen.add(b); entries.append((day, b, items))
if build and build.group(1) in friendly: add(build.group(2), build.group(1), friendly[build.group(1)])
for line in log:
    day, subj = line.split('\t', 1)
    m = re.match(r'(?:Step |Publish Sky Clock build step)?(\d+\.\d+)(?:[–-]\d+\.\d+)?:?\s*(.*)', subj)
    if not m: continue
    b, text = m.group(1), m.group(2).strip()
    if b in friendly: add(day, b, friendly[b])
    else: add(day, b, [text[0].upper() + text[1:]] if text else ['Published.'])
# builds before 3.49 (before the repo): summaries of the saved snapshots, oldest last
for e in json.load(open(os.path.join(ROOT, 'tools', 'early_history.json'), encoding='utf-8')):
    add(e['date'], e['build'], e['items'])
days = json.load(open(os.path.join(ROOT, 'tools', 'day_summaries.json'), encoding='utf-8'))
out, cur = [], None
for day, b, items in entries:
    if not cur or cur['date'] != day:
        cur = {'date': day, 'summary': days.get(day, ''), 'builds': []}; out.append(cur)
    cur['builds'].append({'build': b, 'items': items})
# 7.80: the About text rides in the same file (both are loaded only when asked for)
about = open(os.path.join(ROOT, 'about.html'), encoding='utf-8').read()
about = re.sub(r'<!--.*?-->\s*', '', about, flags=re.S).strip()
json.dump({'about': about, 'days': out}, open(os.path.join(ROOT, 'history.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
# 7.72: the newest builds' notes — strip.py writes them into the page for What's new (no fetch)
recent = [{'build': b, 'items': items} for _, b, items in entries[:40]]
json.dump(recent, open(os.path.join(ROOT, 'tools', 'recent.json'), 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
# the same list as a readable document
md = ['# Skylight Clock — change log', '', 'Every published build, newest first. Rebuilt with each publish by `tools/history.py`; shown in the app under Settings → History.', '']
for d in out:
    md += [f"## {d['date']}", ''] + ([f"*{d['summary']}*", ''] if d['summary'] else [])
    for b in d['builds']:
        md += [f"**{b['build']}**"] + [f"- {t}" for t in b['items']] + ['']
open(os.path.join(ROOT, 'CHANGELOG.md'), 'w', encoding='utf-8').write('\n'.join(md))
print('history.json:', sum(len(d['builds']) for d in out), 'builds over', len(out), 'days')
