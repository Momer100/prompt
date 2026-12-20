"""Summarize comparable snapshots within one hour of the requested age."""
import csv, sys
from collections import defaultdict
from statistics import median
from pathlib import Path

def report(folder, age):
    def rows(name):
        with (folder / (name + '.csv')).open(encoding='utf-8-sig', newline='') as f:
            return list(csv.DictReader(f))
    cuts = {r['cut_id']: r for r in rows('cuts')}
    latest = {}
    for r in rows('metrics'):
        if not r['age_hours']:
            continue
        distance = abs(float(r['age_hours']) - age)
        key = (r['content_id'], r['platform'], r['published_utc'])
        if distance <= 1 and distance <= latest.get(key, (2,))[0]:
            latest[key] = distance, r
    groups = defaultdict(list)
    for (cid, platform, stamp), (_, r) in latest.items():
        c = cuts[cid]
        key = (platform, c['format'], c['length_band'], c['experiment'], c['arm'])
        duration = float(c['seconds'] or 0)
        reach = float(r['reach'] or 0)
        watch = float(r['avg_watch_seconds'])/duration if duration and r['avg_watch_seconds'] else None
        rate = 1000*(float(r['saves'])+float(r['shares']))/reach if reach and r['saves'] and r['shares'] else None
        groups[key].append((float(r['views']) if r['views'] else None, watch, rate))
    for key, items in sorted(groups.items()):
        fields = []
        for column in zip(*items):
            vals = [x for x in column if x is not None]
            fields.append(f'{median(vals):.3f} (n={len(vals)})' if vals else 'missing')
        yield ' | '.join((*key, *fields))

if __name__ == '__main__':
    age = float(sys.argv[1]) if len(sys.argv)>1 else 72
    print(f'{age:g}h ±1h | platform | format | band | test | arm | median views | median watch ratio | median saves+shares per 1k reach')
    print('\n'.join(report(Path(__file__).parent/'planning', age)) or 'No matching snapshots yet.')
