"""Build studio/queue.json: every unpublished Short, 3 per channel per day, times in Europe/Istanbul (15-min grid).

Usage:
  python3 studio/plan.py --buffer <buffer_sent.json> [--inv /tmp/inv.json] [--dry]
  python3 studio/plan.py --buffer <buffer_sent.json> --check      # only check the current queue.json

--buffer: Buffer posts (list_posts output saved to a file, or a list of {ch|channelId, status, via, text}). Posts with
  status `sent` and via `network` were uploaded in YouTube Studio, not by Buffer; an episode counts as posted when the
  first 60 characters of its description (whitespace collapsed) match such a post (fix 2026-12-31, night studio, after
  three already-published Shorts were re-queued on 12-30).
--dry: print what would be written, write nothing. --check: exit 1 if a queue entry without `done` matches a network post.
Never clears a non-empty `done`: entries that are done in the current queue.json are kept as they are, on their slots.
"""
import json, os, re, sys, argparse, datetime as dt

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
QUEUE = os.path.join(ROOT, 'studio', 'queue.json')
CHID = {'6b174d0b5ead0a865d4f7436': 'packet', '6b1807665ead0a865d592b2e': 'jotf', '6b1807805ead0a865d592c44': 'nba'}
EPDIR = {'packet': 'episodes', 'jotf': 'office/episodes', 'nba': 'nba/episodes'}
SKIP = {('nba', '2026-12-29-02')}   # duplicate of 2026-12-17-01
SLOTS = {'packet': [(0, '20:30'), (0, '23:00'), (1, '01:30')], 'jotf': [(0, '16:00'), (0, '20:15'), (1, '01:15')],
         'nba': [(0, '13:00'), (0, '18:30'), (0, '22:30')]}
FIRST = {'packet': ['2026-12-29-01', '2026-12-31-01'], 'jotf': ['2026-12-30-01'], 'nba': ['2027-01-03-01']}
PIN = {('jotf', '2026-12-31-01'): ('2026-12-31', '16:00'), ('jotf', '2027-01-01-01'): ('2027-01-01', '16:00'),
       ('jotf', '2027-01-02-01'): ('2027-01-01', '20:15')}
LAST = {('jotf', '2026-12-25-03')}
TAKEN = {('jotf', '2026-12-30', '16:00')}
# A post counts as posted only if it was sent or uploaded in Studio. Buffer posts with status error/draft/failed
# (e.g. refused by the daily limit) do NOT count: the Short is still unpublished (fix 2026-12-30, night studio).
POSTED = {'sent', 'studio'}; NOT_POSTED = {'error', 'failed', 'draft'}


def key(text):
    return re.sub(r'\s+', ' ', text or '').strip()[:60].lower()


def load_buffer(path):
    d = json.load(open(path))
    if isinstance(d, dict): d = [d]
    posts = []
    for x in d:
        if isinstance(x, dict) and 'edges' in x:
            posts += [e['node'] for e in x['edges']]
        elif isinstance(x, dict):
            posts.append(x)
    net = {}
    for p in posts:
        ch = p.get('ch') or CHID.get(p.get('channelId'))
        if ch and p.get('status') == 'sent' and p.get('via') == 'network' and key(p.get('text')):
            net[(ch, key(p['text']))] = p.get('sentAt') or ''
    return net


def spec_desc(ch, i):
    try:
        return json.load(open(os.path.join(ROOT, EPDIR[ch], i, 'spec.json')))['youtube'].get('description', '')
    except Exception:
        return ''


def on_network(net, ch, desc):
    k = key(desc)
    return bool(k) and (ch, k) in net


def check(queue, net):
    bad = [e for e in queue if not e.get('done') and on_network(net, e['ch'], e.get('desc') or spec_desc(e['ch'], e['id']))]
    for e in bad:
        print('ALREADY ON YOUTUBE (network post) but queued:', e['ch'], e['id'], e['date'], e['time'], e.get('title', ''))
    print('check:', len(queue), 'entries,', len(net), 'network posts,', len(bad), 'problems')
    return bad


def plan(inv, net, old):
    keep = [e for e in old if e.get('done')]                     # never clear or move a done entry
    kept = {(e['ch'], e['id']) for e in keep}
    taken = TAKEN | {(e['ch'], e['date'], e['time']) for e in keep}
    byid = {(e['ch'], e['id']): e for e in old}

    def posted(e):
        if any(p[0] in POSTED and p[0] not in NOT_POSTED for p in e.get('posts', [])): return True
        return on_network(net, e['ch'], e.get('desc') or spec_desc(e['ch'], e['id']))

    out = list(keep)
    for c, sl in SLOTS.items():
        L = [e['id'] for e in inv if e['ch'] == c and (c, e['id']) not in SKIP and (c, e['id']) not in kept and not posted(e)]
        new = [i for i in L if i >= '2026-12-19']; old_ = [i for i in L if i < '2026-12-19']
        order = [i for i in FIRST[c] if i in L] + [i for i in new + old_ if i not in FIRST[c] and (c, i) not in PIN and (c, i) not in LAST] \
            + [i for (k, i) in LAST if k == c and i in L]
        pins = {v: k[1] for k, v in PIN.items() if k[0] == c and k[1] in L}
        d = dt.date(2026, 12, 30); q = []
        while order or pins:
            for off, t in sl:
                day = str(d + dt.timedelta(off))
                if (c, day, t) in taken or (c, str(d), t) in taken: continue
                i = pins.pop((day, t), None) or (order.pop(0) if order else None)
                if i:
                    e = dict(byid.get((c, i), {}), ch=c, id=i, date=day, time=t, done='')
                    if 'file' not in e: e['file'] = EPDIR[c] + '/' + i + '/video.mp4'
                    if 'desc' not in e:
                        s = json.load(open(os.path.join(ROOT, EPDIR[c], i, 'spec.json')))['youtube']
                        e.update(title=s['title'], desc=s.get('description', ''), src='spec')
                    q.append(e)
            d += dt.timedelta(1)
        out += q
        if q: print(c, len(q), q[0]['date'], '->', q[-1]['date'], q[-1]['time'])
    return out


if __name__ == '__main__':
    a = argparse.ArgumentParser()
    a.add_argument('--buffer', required=True); a.add_argument('--inv', default='/tmp/inv.json')
    a.add_argument('--dry', action='store_true'); a.add_argument('--check', action='store_true')
    o = a.parse_args()
    net = load_buffer(o.buffer)
    old = json.load(open(QUEUE)) if os.path.exists(QUEUE) else []
    if o.check:
        sys.exit(1 if check(old, net) else 0)
    out = plan(json.load(open(o.inv)), net, old)
    lost = [e for e in old if e.get('done') and not any(n is e for n in out)]
    assert not lost, 'would drop done entries'
    print(len(out), 'entries')
    if check(out, net): sys.exit('refusing to write: a queued entry is already on YouTube')
    if not o.dry:
        json.dump(out, open(QUEUE, 'w'), indent=0, ensure_ascii=False)
