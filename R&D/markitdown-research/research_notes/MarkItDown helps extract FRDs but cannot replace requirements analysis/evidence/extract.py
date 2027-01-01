import subprocess as sp,time,sys,pathlib,hashlib,os
P=pathlib.Path
pdf=next(P('repo/docs-harness/tickets/active/01-sample-ticket').glob('*.pdf'))
helper='repo/.agents/skills/prd-research/scripts/prd_evidence.py'
report=next(pdf.parent.glob('docs/prd-research/*-research.md'))
for i in range(3):
 for name,args in [('helper',[helper,pdf,'--pages','all']),('native',['-m','markitdown',pdf]),('plugin',['-m','markitdown','--use-plugins',pdf]),('pair',[helper,pdf,'--report',report])]:
  if i and name=='pair':continue
  t=time.monotonic()
  r=sp.run([sys.executable,'-I','-B','-X','utf8',*args],capture_output=True)
  P(f'{name}{i}.txt').write_bytes(r.stdout)
  P(f'{name}{i}.err').write_bytes(r.stderr)
  print(name,i,r.returncode,round(time.monotonic()-t,2),len(r.stdout),hashlib.sha256(r.stdout).hexdigest(),flush=True)
