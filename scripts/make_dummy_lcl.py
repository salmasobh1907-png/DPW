"""Add DUMMY LCL rates to the tool's data file.

Usage:
  python3 make_dummy_lcl.py demo_data.json

LCL rates come the same way as FCL rates: as offers from the lines. Only some NVOCCs do LCL,
so the list of LCL providers is short and each one covers only some lanes.

What it writes: the key "lcl" inside demo_data.json:
  "lcl": {"providers": ["<NVOCC>", ...],
          "rows": [{"car", "pol", "pod", "wm", "min", "cur", "valid", "tt", "cmt"}]}
  wm  = rate per W/M (per cbm or per 1,000 kg, whichever is larger)
  min = minimum charge per shipment
It also adds a dummy contact for each LCL provider to "contacts".

All names and numbers are invented from the dummy FCL rates with a fixed rule (same input, same
output). In production the LCL offers are read like FCL offers (Rate Bank rows or carrier emails).
Needs: Python 3. No network.
"""
import sys, json, hashlib, datetime, calendar

OUT = sys.argv[1]
D = json.load(open(OUT, encoding='utf-8'))
PROVIDERS = ['Delta Consol', 'MedLink Groupage', 'Canal Consolidators']


def pick(key, n):
    return int(hashlib.sha256(key.encode('utf-8')).hexdigest()[:8], 16) % n


def as_date(s):
    for f in ('%Y-%m-%d', '%d %b %Y', '%d %B %Y'):
        try:
            return datetime.datetime.strptime(s, f).date()
        except (ValueError, TypeError):
            pass
    return datetime.date.today()


today = as_date(D.get('asof'))
nxt = (today.replace(day=1) + datetime.timedelta(days=32)).replace(day=1)
month_end = nxt.replace(day=calendar.monthrange(nxt.year, nxt.month)[1]).isoformat()

# lowest standard 40' per lane, as the level to build an LCL rate from
low = {}
for r in D.get('rates', []):
    if r.get('type') or r.get('r40') is None:
        continue
    k = (r['pol'], r['pod'])
    if k not in low or r['r40'] < low[k][0]:
        low[k] = (r['r40'], r.get('tt'))

rows = []
for (pol, pod), (r40, tt) in sorted(low.items()):
    for i, car in enumerate(PROVIDERS):
        key = car + '|' + pol + '|' + pod
        if pick('serves' + key, 10) >= (5, 4, 3)[i]:      # each NVOCC covers only some lanes
            continue
        wm = max(20, int(round((r40 / 28.0 + pick('lvl' + key, 5) * 5) / 5.0)) * 5)
        rows.append({'car': car, 'pol': pol, 'pod': pod, 'wm': wm, 'min': wm, 'cur': 'USD',
                     'valid': month_end, 'tt': (tt or 10) + 3 + pick('tt' + key, 4),
                     'cmt': 'Demo LCL rate (dummy) · per W/M · CFS charges at cost'})

D['lcl'] = {'providers': PROVIDERS, 'rows': rows}
C = D.setdefault('contacts', {})
for car in PROVIDERS:
    slug = car.lower().replace(' ', '')
    C[car] = ['pricing@' + slug + '.example', 'sales@' + slug + '.example']
json.dump(D, open(OUT, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
lanes = len({(r['pol'], r['pod']) for r in rows})
print('LCL providers', len(PROVIDERS), '· rows', len(rows), '· lanes with LCL', lanes, 'of', len(low))
