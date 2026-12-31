from pathlib import Path
import csv,statistics as st
base=Path(__file__).parent
def load(name):
 with (base/name).open(encoding="utf8") as f:return list(csv.DictReader(f))
rows=load("complex-runs.csv")
events=load("complex-events.csv")
files=load("complex-files.csv")
assert len(rows)==len({(r["round"],r["id"]) for r in rows})==24
for row in rows:
 def same(item):return (item["round"],item["id"])==(row["round"],row["id"])
 subset=list(filter(same,events))
 assert len(subset)==int(row["calls"])
 assert len(list(filter(same,files)))==int(row["files"])
 for key in ["commands","results"]:
  assert sum(int(r[key]) for r in subset)==int(row[key])
 assert int(row["opening"])==int(subset[0]["results"])
 assert int(row["total"])==int(row["commands"])+int(row["results"])==int(row["opening"])+int(row["after_opening"])
for arm in "ASCH":
 q=[r for r in rows if r["id"][0]==arm]
 ok=[int(r["total"]) for r in q if r["judge"]=="pass"]
 print(arm,len(ok),st.median(ok) if ok else None, "total",sum(int(r["total"]) for r in q),"F B R",*[st.median(int(r["total"]) for r in q if r["id"][1]==t) for t in "FBR"],"after opening",sum(int(r["after_opening"]) for r in q),"first/second",*[sum(int(r["total"]) for r in q if r["round"]==j) for j in "12"])
