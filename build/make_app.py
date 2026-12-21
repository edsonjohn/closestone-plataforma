#!/usr/bin/env python3
"""Transforma o protótipo (index.html) na versão real ligada ao Supabase (app/index.html)."""
import re, sys, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
h = (ROOT / 'index.html').read_text()
MISS = []

def R(old, new, count=1):
    global h
    n = h.count(old)
    if n == 0:
        MISS.append(old[:90]); return
    if count == 1 and n > 1:
        MISS.append('AMBIGUOUS x%d: %s' % (n, old[:80])); return
    h = h.replace(old, new) if count == 0 else h.replace(old, new, 1)

def RF(start, end, new):
    """Substitui o texto de `start` (incluído) até `end` (excluído)."""
    global h
    i = h.find(start)
    if i < 0: MISS.append('RF start: ' + start[:60]); return
    j = h.find(end, i + len(start))
    if j < 0: MISS.append('RF end: ' + end[:60]); return
    h = h[:i] + new + h[j:]

parts = sorted((ROOT / 'build' / 'parts').glob('*.py'))
for p in parts:
    exec(compile(p.read_text(), str(p), 'exec'))

if MISS:
    print('MISSING:'); [print('  -', m) for m in MISS]; sys.exit(1)
(ROOT / 'app').mkdir(exist_ok=True)
(ROOT / 'app' / 'index.html').write_text(h)
print('ok', len(h))
