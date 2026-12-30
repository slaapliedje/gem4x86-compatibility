#!/usr/bin/env python3
"""Is reports.tsv in order? Prints what isn't."""
import re, sys
C = 'game year system edition tested result machine hardware version date note'.split()
OK = {'system': 'DOS|Windows|Atari ST|GEM', 'tested': 'minimal|played', 'result': 'plays|starts|text only|black screen|ends|crashes', 'machine': 'real|emulated', 'year': r'\d{4}|', 'date': r'20\d\d-[01]\d-[0-3]\d', 'game': '.+', 'hardware': '.+', 'version': '.+'}
bad = []; seen = {}
for n, l in enumerate(open('reports.tsv', encoding='utf-8').read().split('\n')[:-1], 1):
    v = l.split('\t')
    if len(v) != len(C): bad.append(f'line {n}: {len(v)} columns, not {len(C)}'); continue
    if n == 1:
        if v != C: bad.append('line 1: the names of the columns')
        continue
    r = dict(zip(C, v)); bad += [f'line {n}: {c} "{r[c]}"' for c, p in OK.items() if not re.fullmatch(p, r[c])]
    if r['result'] == 'plays' and r['tested'] != 'played': bad.append(f'line {n}: "plays", but only a minimal test')
    k = tuple(r[c] for c in ('game', 'edition', 'machine', 'hardware', 'version')); 
    if k in seen: bad.append(f'line {n}: the same as line {seen[k]}')
    seen[k] = n
print('\n'.join(bad) or 'reports.tsv is in order'); sys.exit(bool(bad))
