# Live observations for #224

The [participant command](probe.py) ran inside an isolated worker
directory. The following coordination code ran outside it. This is the
request-handling excerpt from the trial. It requires the original temporary
layout and is included for audit. Use [the replay CLI](README.md)
to repeat a deployment and its workloads.

`pilot` was the study directory, `lab` the temporary parent of build and
worker directories. `read` parsed local JSON, `save` wrote indented JSON
and `put` created a UTF-8 text file. `now` returned an ISO UTC timestamp.
The coordinator used [the same build and fresh containers](study.py)
for all five requests. No preflight or baseline history entered a response.
The response contained directly observed catalog fields, replies and
settled counters. [File receipts](receipts.json) bind its delivered bytes
and creation time to the [session records](metrics.json).

~~~python
"""Coordinator for the five live local probes."""
import time

access=read(pilot/'allocation.json')
assert len(access['jobs'])==10
s=runpy.run_path(str(pilot/'study.py'))
def execute(j):
    key=j['id'];d=lab/key;sc=d/'scratch'
    assert key in ids and j['arm']=='B' and (sc/'request.txt').read_text().strip()=='observe'
    assert not (sc/'decision.txt').exists() and not sc.is_symlink() and not sc.is_junction()
    assert s['binaries'](lab/'build')==read(pilot/'build.json')['binaries']
    started=now()
    data=s['run'](lab/'build',lab/'live'/key,s['PROFILES'][j['variant']],False)
    moment=now()
    summary=dict(catalog=data[0]['observed'],histories=[{k:v for k,v in row.items() if k!='observed'} for row in data])
    assert all(row['observed']==summary['catalog'] for row in data)
    (pilot/'live').mkdir(exist_ok=True)
    save(pilot/'live'/(key+'.json'),dict(started=started,completed=moment,response=summary),'x')
    resp=json.dumps(summary,separators=(',',':'))+'\n'
    put(sc/'readings.tmp',resp)
    (sc/'readings.tmp').rename(sc/'readings.json')
    print('served',key,moment,flush=True)

ids={j['id'] for j in access['jobs'] if j['arm']=='B'}
waiting={j['id']:j for j in access['jobs'] if j['arm']=='B' and not (pilot/'live'/(j['id']+'.json')).exists()}
limit=time.monotonic()+780
with concurrent.futures.ThreadPoolExecutor(max_workers=1) as th:
    running=[]
    while waiting:
        for k,j in list(waiting.items()):
            if (lab/k/'scratch/request.txt').exists():
                running.append(th.submit(execute,j))
                waiting.pop(k)
        for task in running:
            if task.done():task.result()
        if time.monotonic()>limit: raise TimeoutError(sorted(waiting))
        time.sleep(.25)
    for task in running:task.result()
~~~
