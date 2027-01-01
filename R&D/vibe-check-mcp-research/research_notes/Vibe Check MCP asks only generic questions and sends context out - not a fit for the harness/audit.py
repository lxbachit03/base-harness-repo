from pathlib import Path
from collections import Counter
import csv,statistics
z=Path(__file__).parent
def rows(name):
 with (z/(name+'.csv')).open(encoding='utf8') as h:return list(csv.DictReader(h))
runs=rows('runs')
events=rows('events')
paths=rows('paths')
assert Counter(r['id'] for r in runs)==Counter(a+t+i for a in 'ABCD' for t in 'FBR' for i in '12')
for r in runs:
 i=r['id']
 ev=[e for e in events if e['id']==i]
 change=[p for p in paths if p['id']==i]
 assert len(ev)==int(r['calls']) and ev[0]['type']=='StartTrial'
 assert len(change)==int(r['files'])
 for k in ['added','removed']:assert sum(int(p[k]) for p in change)==int(r[k])
 for k in ['coder_in','coder_out']:assert sum(int(e[k]) for e in ev)==int(r[k])
 assert sum(int(r[k]) for k in ['coder_in','coder_out','advisor_in','advisor_out'])==int(r['total'])
 assert sum(e['type']=='ConsultTrial' for e in ev)==int(i[0] in 'BD')
 assert (min(int(r['advisor_in']),int(r['advisor_out']))>0)==(i[0] in 'BD')
 assert any(e['type']=='BuildTrial' for e in ev),i
 assert r['judge'] in ('pass','check')
for a in 'ABCD':
 q=[r for r in runs if r['id'][0]==a and r['judge']=='pass']
 print(a,len(q),sum(int(r['total']) for r in q),statistics.median(int(r['total']) for r in q) if q else None)
