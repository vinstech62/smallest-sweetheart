import json,os,re
W=re.compile(r'[^\W_]+').findall
N=lambda s:[w for w in W(s)if w!='I'and w[0].isupper()]
M={'happy':'yay','sad':'sorry','tired':'rest','anxious':'breathe','angry':'vent','excited':'thrilling','lonely':'company','bored':'game'}
I=os.environ.get('MAKEFUN_INPUT_DIR','/input')
O=os.environ.get('MAKEFUN_OUTPUT_DIR','/output')
for f in sorted(os.listdir(I)):
 if f.endswith('.in'):
  c=json.load(open(I+'/'+f))
  m={w.lower()for w in W(c['message'])if len(w)>2}
  r=[]
  for h in c['history']:
   if h[:6]=='user: ':
    t=h[6:]
    if any(w.lower()in m for w in W(t)if len(w)>2):r+=N(t)
  r=list(dict.fromkeys(r))
  n=list(dict.fromkeys(N(c['message'])))
  p=c['name']+', '+M[c['mood']]+' i am here for you always'
  if r:p+=' and i remember '+' '.join(r)
  open(O+'/'+f[:-3]+'.out','w').write(json.dumps({'reply':p+'.','remember':[' '.join(n)]if n else[]})+'\n')
