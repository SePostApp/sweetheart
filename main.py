import json,os,re
M={'happy':'yay','sad':'hug','tired':'nap','anxious':'calm','angry':'vent','excited':'hype','bored':'game','lonely':'alone'}
W=re.compile(r'[^\W_]+').findall
def N(s):return[w for w in W(s)if w[0].isupper()and w!='I']
i=[f for f in os.listdir('/input')if f.endswith('.in')][0]
c=json.load(open('/input/'+i))
s=c['message']
m={w.lower()for w in W(s)if len(w)>2}
r=[]
for l in c['history']:
 if l.startswith('user: '):
  t=l[6:]
  if{w.lower()for w in W(t)if len(w)>2}&m:
   for n in N(t):
    if n not in r:r.append(n)
b=[]
for n in N(s):
 if n not in b:b.append(n)
p=c['name']+', '+M[c['mood']]+', tell me more'+(' about '+', '.join(r)if r else '')+'.'
open('/output/'+i[:-3]+'.out','w').write(json.dumps({'reply':p,'remember':b})+'\n')
