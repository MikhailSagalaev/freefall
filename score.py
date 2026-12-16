import json,re,statistics,collections
def norm(s):return re.findall(r"\w+",s.casefold().replace("ё","е"))
def dist(a,b):
 d=list(range(len(b)+1))
 for i,x in enumerate(a,1):
  r=[i]
  for j,y in enumerate(b,1):r.append(min(r[-1]+1,d[j]+1,d[j-1]+(x!=y)))
  d=r
 return d[-1]
rows=[json.loads(line) for line in open("results.jsonl",encoding="utf8")]
assert len(rows)==48
for key in {r["id"] for r in rows}:
 pair=[r for r in rows if r["id"]==key]
 assert len(pair)==2 and len({r["sha256"] for r in pair})==1 and len({r["backend"] for r in pair})==2
for lang in ["ru","en"]:
 for backend in ["parakeet:v3","gigaam:v4"]:
  group=[r for r in rows if r["lang"]==lang and r["backend"]==backend]
  errors=words=exact=slots=0
  for r in group:
   a,b=norm(r["reference"]),norm(r["text"] or "")
   errors+=dist(a,b);words+=len(a);exact+=a==b
   target=norm(next(iter(r["slots"].values())))
   slots+=any(b[i:i+len(target)]==target for i in range(len(b)))
   if a!=b:print(r["id"],r["text"])
  print(lang,backend,errors,words,exact,slots,statistics.median(r["latency_ms"] for r in group),sum(bool(r["error"]) for r in group))
