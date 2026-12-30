"""Build studio/queue.json: every unpublished Short, 3 per channel per day, times in Europe/Istanbul (15-min grid)."""
import json, datetime as dt
I=json.load(open('/tmp/inv.json')); SKIP={('nba','2026-12-29-02')}   # duplicate of 2026-12-17-01
SLOTS={'packet':[(0,'20:30'),(0,'23:00'),(1,'01:30')],'jotf':[(0,'16:00'),(0,'20:15'),(1,'01:15')],'nba':[(0,'13:00'),(0,'18:30'),(0,'22:30')]}
FIRST={'packet':['2026-12-29-01','2026-12-31-01'],'jotf':['2026-12-30-01'],'nba':['2027-01-03-01']}
PIN={('jotf','2026-12-31-01'):('2026-12-31','16:00'),('jotf','2027-01-01-01'):('2027-01-01','16:00'),('jotf','2027-01-02-01'):('2027-01-01','20:15')}
LAST={('jotf','2026-12-25-03')}
TAKEN={('jotf','2026-12-30','16:00')}
# A post counts as posted only if it was sent or uploaded in Studio. Buffer posts with status error/draft/failed
# (e.g. refused by the daily limit) do NOT count: the Short is still unpublished (fix 2026-12-30, night studio).
POSTED={'sent','studio'}; NOT_POSTED={'error','failed','draft'}
def posted(e): return any(p[0] in POSTED and p[0] not in NOT_POSTED for p in e['posts'])
out=[]
for c,sl in SLOTS.items():
    L=[e['id'] for e in I if e['ch']==c and (c,e['id']) not in SKIP and not posted(e)]
    new=[i for i in L if i>='2026-12-19']; old=[i for i in L if i<'2026-12-19']
    order=[i for i in FIRST[c] if i in L]+[i for i in new+old if i not in FIRST[c] and (c,i) not in PIN and (c,i) not in LAST]+[i for (k,i) in LAST if k==c]
    pins={v:k[1] for k,v in PIN.items() if k[0]==c}
    d=dt.date(2026,12,30); q=[]
    while order or pins:
        for off,t in sl:
            day=str(d+dt.timedelta(off))
            if (c,str(d),t) in TAKEN: continue
            i=pins.pop((day,t),None) or (order.pop(0) if order else None)
            if i: q.append(dict(ch=c,id=i,date=day,time=t,done=''))
        d+=dt.timedelta(1)
    out+=q; print(c,len(q),q[0]['date'],'->',q[-1]['date'],q[-1]['time'])
json.dump(out,open('studio/queue.json','w'),indent=0); print(len(out))
