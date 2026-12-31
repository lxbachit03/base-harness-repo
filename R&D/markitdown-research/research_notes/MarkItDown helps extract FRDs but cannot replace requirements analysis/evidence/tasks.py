"""Run in a private directory after extract.py. Inputs and images stay local."""
from pathlib import Path as P
import csv,re,hashlib,subprocess as sp,tiktoken
enc=tiktoken.get_encoding('o200k_base')
def tokens(s):return len(enc.encode_ordinary(s))
tasks=[
(6,'Trading capital cần bật cờ nào để hiện tiền tệ?', 'Display on Trading capital','Display on Trading capital','Bật Display on Trading capital trong Currency List.'),
(6,'Avg Reward lấy dữ liệu gói nào?', 'Avg Reward','USD – Package only','Chỉ lấy dữ liệu gói USD.'),
(16,'Có triển khai nút +More theo đoạn này không?', '+More','+More','Không theo đoạn này. Quy tắc hai dòng và +More đã bị gạch.'),
(47,'Ví dụ Profit Share sau quy đổi là bao nhiêu USD?', '1,358.70','1,358.70','(800 + 450) / 0,92 ≈ 1.358,70 USD.'),
(92,'Gói EUR thanh toán VND ở dòng 4 trả bao nhiêu và số dư dùng tiền gì?', '975,000','975,000','975.000 VND, số dư EUR.')]
with open('tasks.csv','w',encoding='utf8',newline='') as f:
 w=csv.writer(f)
 w.writerow('run,task,page,arm,request,search_command,search_output,matched_lines,verify_command,page_text,answer,check,total,image_count,status'.split(','))
 for i in range(3):
  helper=P(f'helper{i}.txt').read_text('utf8')
  pages=re.split(r'(?m)^--- Page \d+ ---\n',helper)[1:]
  assert len(pages)==97
  for arm in ['direct','helper','native','plugin']:
   if arm!='direct':
    path=P(f'{arm}{i}.txt')
    data=path.read_bytes()
    print(i,arm,tokens(data.decode()),tokens(path.read_text('utf8')),hashlib.sha256(data).hexdigest()[:12])
   for j,(p,q,key,proof,reply) in enumerate(tasks,1):
    req=f'Trang {p}. {q} Kiểm tra PDF và dẫn trang.'
    cmd=out=''
    hits=0
    if arm!='direct':
     cmd=f'rg -i -F -C 2 "{key}" {arm}.txt'
     res=sp.run(['rg','-i','-F','-C','2',key,str(path)],capture_output=True)
     assert res.returncode in (0,1)
     out=res.stdout.decode().replace('\r\n','\n') or 'No matches'
     hits=sum(key.casefold() in line.casefold() for line in out.splitlines())
    check=f'Read cached Page {p} and inspect p{p}.png'
    page=pages[p-1].strip()
    assert P(f'p{p}.png').is_file()
    assert p==47 or proof in ' '.join(page.split()),(j,page)
    counts=list(map(tokens,[req,cmd,out,check,page,f'{reply} (tr. {p})','Verified against PDF']))
    w.writerow([i+1,j,p,arm,*counts[:3],hits,*counts[3:],sum(counts),1,'verified replay'])
def locate(arm,i,key):
 text=P(f'{arm}{i}.txt').read_text('utf8')
 parts=re.split(r'(?m)^(?:--- Page (?:\d+) ---|## Page (?:\d+))$',text)
 if len(parts)==1:
  return 'No page markers'
 assert len(parts)==98
 return ','.join(str(n) for n,x in enumerate(parts) if n and key.lower() in x.lower())
with open('locate.csv','w',newline='') as f:
 w=csv.writer(f)
 w.writerow('run,arm,key,expected,initial,request,call,result,retry,answer,verify,total'.split(','))
 for i in range(3):
  for a in ['helper','native','plugin']:
   for key,truth in [('Avg Reward','6,10'),('+More','16,21'),('975,000','92'),('Display on Trading capital','6,9,13,55,56,57,59')]:
    result=locate(a,i,key)
    retry=''
    if result!=truth:
     retry=f'locate(helper, "{key}")\n'+locate('helper',i,key)
    assert result==truth or retry.endswith(truth)
    vals=[f'Tìm tất cả trang có chuỗi "{key}" không phân biệt hoa thường.',f'locate({a}, "{key}")',result,retry,truth,'Page list matches helper']
    c=list(map(tokens,vals))
    w.writerow([i+1,a,key,truth,result,*c,sum(c)])
for path in ['original.md','ac.txt','pair0.txt']:
 data=P(path).read_bytes()
 print(path,len(data),tokens(data.decode()),tokens(data.decode().replace('\r\n','\n')))
