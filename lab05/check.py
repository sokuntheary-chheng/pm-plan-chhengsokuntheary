# lab05/check.py  -  run: python lab05/check.py
import csv, sys
rows = list(csv.DictReader(open('lab05/activity-list.csv', encoding='utf-8')))
ids = {r['id'] for r in rows}
pred = {r['id']: [p.strip() for p in r['predecessors'].split(',') if p.strip()]
        for r in rows}
bad = [(a, p) for a in pred for p in pred[a] if p not in ids and p != 'VPS']
starts = [a for a in pred if not pred[a]]
used = {p for ps in pred.values() for p in ps}
ends = [a for a in ids if a not in used]
def cyclic(a, seen=()):
    return a in seen or any(cyclic(p, seen + (a,)) for p in pred.get(a, []))
cycles = [a for a in ids if cyclic(a)]
print('activities:', len(rows), 'starts:', starts, 'ends:', ends)
print('unknown predecessors:', bad, 'cycles:', cycles)
ok = not bad and not cycles and len(starts) == 1 and len(ends) == 1
print('OK' if ok and 18 <= len(rows) <= 25 else 'FIX THE LIST')
sys.exit(0 if ok else 1)
