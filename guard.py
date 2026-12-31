import os,re,sys
root=sys.argv[1] if len(sys.argv)>1 else '.'
date=re.compile(r'\b(20\d{2}[-/]\d{1,2}[-/]\d{1,2}|\d{1,2}[-/]\d{1,2}[-/]20\d{2})\b')
money=re.compile(r'(AED|درهم|\$|USD)\s*[\d,]+(?:\.\d+)?|[\d,]+(?:\.\d+)?\s*(AED|درهم|USD)',re.I)
hits=0
for dp,_,fs in os.walk(root):
 for f in fs:
  if f.lower().endswith(('.md','.txt')):
   p=os.path.join(dp,f); t=open(p,encoding='utf-8',errors='ignore').read()
   for d in date.findall(t): print(f"::notice file={p}::Deadline {d}"); hits+=1
   for m in money.finditer(t): print(f"::notice file={p}::Money {m.group(0)}"); hits+=1
print(f"Arabic Deadline Guard: {hits} deadline/money signals")
